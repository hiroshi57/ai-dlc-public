# IaC 生成物（agnostic・apply は人間が実行）
# link-api を packaging する最小 Dockerfile。API 公開 Bolt でエントリポイントを差し替える。
FROM python:3.13-slim
WORKDIR /app
COPY src/ /app/src/
ENV PYTHONPATH=/app/src
# 実際のサーバ起動は API 公開 Bolt で定義（例: uvicorn/flask）。
# 本デモはドメイン＋サービスまでのため、起動コマンドはプレースホルダ。
CMD ["python", "-c", "import shortlink; print('link-api image ok')"]
