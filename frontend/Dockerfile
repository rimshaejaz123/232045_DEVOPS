FROM node:22-alpine AS build

WORKDIR /app
COPY . .

# On slow-network machines, dist/ (built locally with `npm run build`) is sent
# in the build context and npm install is skipped. In GitHub Actions / EC2 the
# gitignored dist/ is absent, so the normal reproducible npm ci + build runs.
RUN if [ -f dist/frontend/browser/index.html ]; then \
      echo "Using pre-built Angular bundle from local dist/"; \
    else \
      npm ci --fetch-retries=10 --fetch-retry-maxtimeout=120000 && \
      npm run build -- --configuration production; \
    fi

FROM nginx:1.27-alpine

LABEL org.opencontainers.image.title="nids-frontend" \
      org.opencontainers.image.version="v1.0.0"

COPY --from=build /app/dist/frontend/browser /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

HEALTHCHECK --interval=15s --timeout=5s --retries=10 \
  CMD wget -q -O - http://127.0.0.1/ >/dev/null || exit 1
