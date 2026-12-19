FROM php:8.3-cli-alpine

LABEL org.opencontainers.image.title="nids-php-api" \
      org.opencontainers.image.version="v1.0.0"

WORKDIR /app

# The runtime API has no third-party dependencies: src/ is plain PHP 8.3 and
# autoload.php provides PSR-4. Composer is still used in CI for PHPUnit/PHPStan
# (see composer.json and .github/workflows/backend-ci.yml).
COPY . .

ENV STORAGE_PATH=/app/storage \
    ML_SERVICE_URL=http://ml-service:5000 \
    DATASET_PATH=/app/dataset/sample_inputs.csv \
    CORS_ALLOWED_ORIGIN=*

EXPOSE 8080

CMD ["php", "-S", "0.0.0.0:8080", "-t", "/app/public", "/app/public/index.php"]
