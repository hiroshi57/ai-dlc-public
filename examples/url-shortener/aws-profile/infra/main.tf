# IaC 生成物（cloud profile = aws / Terraform スケッチ）
# apply は人間が実行する。AI は生成のみ・実行しない。
# 変数・バックエンド・パッケージングは環境に合わせて補完する。

terraform {
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.0" }
  }
}

provider "aws" {
  region = var.region
}

variable "region" { default = "ap-northeast-1" }

# --- データ: DynamoDB（LinkRepository の実体 / ADR-2） ---
resource "aws_dynamodb_table" "shortlinks" {
  name         = "shortlinks"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "code"
  attribute {
    name = "code"
    type = "S"
  }
}

# --- 実行: Lambda（link-api / 同じ LinkService を薄く包む） ---
resource "aws_lambda_function" "link_api" {
  function_name = "link-api"
  runtime       = "python3.13"
  handler       = "handler.lambda_handler"
  filename      = var.package_zip # 人間がビルドして指定
  role          = aws_iam_role.link_api.arn
  timeout       = 5
  memory_size   = 256
  environment {
    variables = { TABLE_NAME = aws_dynamodb_table.shortlinks.name }
  }
}

variable "package_zip" { default = "build/link-api.zip" }

# --- IAM（最小権限） ---
resource "aws_iam_role" "link_api" {
  name               = "link-api-role"
  assume_role_policy = jsonencode({
    Version = "2012-10-17",
    Statement = [{ Action = "sts:AssumeRole", Effect = "Allow", Principal = { Service = "lambda.amazonaws.com" } }]
  })
}

resource "aws_iam_role_policy" "link_api" {
  name   = "link-api-ddb"
  role   = aws_iam_role.link_api.id
  policy = jsonencode({
    Version = "2012-10-17",
    Statement = [{
      Effect   = "Allow",
      Action   = ["dynamodb:GetItem", "dynamodb:PutItem", "dynamodb:UpdateItem"],
      Resource = aws_dynamodb_table.shortlinks.arn
    }]
  })
}

# --- API: API Gateway HTTP API ---
resource "aws_apigatewayv2_api" "link_api" {
  name          = "link-api"
  protocol_type = "HTTP"
}

resource "aws_apigatewayv2_integration" "link_api" {
  api_id                 = aws_apigatewayv2_api.link_api.id
  integration_type       = "AWS_PROXY"
  integration_uri        = aws_lambda_function.link_api.invoke_arn
  payload_format_version = "2.0"
}

resource "aws_apigatewayv2_route" "default" {
  api_id    = aws_apigatewayv2_api.link_api.id
  route_key = "$default"
  target    = "integrations/${aws_apigatewayv2_integration.link_api.id}"
}

resource "aws_apigatewayv2_stage" "default" {
  api_id      = aws_apigatewayv2_api.link_api.id
  name        = "$default"
  auto_deploy = true
}

output "api_endpoint" { value = aws_apigatewayv2_api.link_api.api_endpoint }
