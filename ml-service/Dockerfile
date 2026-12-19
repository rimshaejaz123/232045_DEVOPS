FROM python:3.11-slim

LABEL org.opencontainers.image.title="nids-ml-service" \
      org.opencontainers.image.version="v1.0.0"

ENV PYTHONUNBUFFERED=1 \
    ML_HOST=0.0.0.0 \
    ML_PORT=5000 \
    MODEL_PATH=/app/models/model_bundle.joblib

WORKDIR /app
COPY requirements.txt ./
COPY wheels/ /wheels/
# If local Linux wheels are present (slow-network laptops), install offline.
# Otherwise use PyPI (normal path in GitHub Actions and on EC2).
RUN if ls /wheels/*.whl >/dev/null 2>&1; then \
      pip install --no-index --find-links=/wheels -r requirements.txt; \
    else \
      pip install --no-cache-dir --timeout 120 --retries 10 -r requirements.txt; \
    fi
COPY . .

EXPOSE 5000

HEALTHCHECK --interval=15s --timeout=5s --retries=10 \
  CMD python -c "import urllib.request;urllib.request.urlopen('http://127.0.0.1:5000/health',timeout=3)" || exit 1

CMD ["python", "app.py"]
