# IaC 生成物（agnostic・apply は人間が実行）
# link-api を packaging する最小 Dockerfile。
FROM python:3.13-slim
WORKDIR /app
COPY src/ /app/src/
ENV PYTHONPATH=/app/src
ENV PORT=8080
EXPOSE 8080
# Bolt-2 で標準ライブラリの HTTP API を起動する。
CMD ["python", "/app/src/api.py"]
