FROM node:20-alpine AS web-builder

ARG NPM_REGISTRY=https://registry.npmmirror.com
WORKDIR /build/web

COPY web/package.json web/package-lock.json ./
RUN npm ci --registry=${NPM_REGISTRY}

COPY web/ ./
RUN NODE_OPTIONS=--max-old-space-size=384 npm run build


FROM python:3.12-slim

ARG PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple
WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    ORT_THREADS=2 \
    HOST=0.0.0.0 \
    PORT=1030

COPY deploy/requirements-onnx.txt /app/deploy/requirements-onnx.txt
RUN pip install --no-cache-dir -i ${PIP_INDEX_URL} -r /app/deploy/requirements-onnx.txt

COPY configs/model.json /app/configs/model.json
COPY scripts/api_server_onnx.py /app/scripts/api_server_onnx.py
COPY web/public/models/final_resnet18.onnx /app/web/public/models/final_resnet18.onnx
COPY --from=web-builder /build/web/dist /app/web/dist

EXPOSE 1030

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:1030/api/health', timeout=3)"

CMD ["uvicorn", "api_server_onnx:app", "--app-dir", "/app/scripts", "--host", "0.0.0.0", "--port", "1030", "--workers", "1"]
