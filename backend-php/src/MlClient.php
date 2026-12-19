<?php

declare(strict_types=1);

namespace App;

/** HTTP client that orchestrates requests to the Flask inference service. */
final class MlClient implements MlClientInterface
{
    private readonly string $baseUrl;
    private readonly int $timeout;

    public function __construct(?string $baseUrl = null, int $timeout = 20)
    {
        $this->baseUrl = rtrim($baseUrl ?: (getenv('ML_SERVICE_URL') ?: 'http://ml-service:5000'), '/');
        $this->timeout = $timeout;
    }

    /** @param array<string, mixed>|null $payload @return array<string, mixed> */
    private function request(string $method, string $path, ?array $payload = null): array
    {
        $url = $this->baseUrl . $path;
        $context = stream_context_create(['http' => [
            'method' => $method,
            'header' => "Content-Type: application/json\r\nAccept: application/json\r\n",
            'content' => $payload === null ? '' : json_encode($payload, JSON_THROW_ON_ERROR),
            'timeout' => $this->timeout,
            'ignore_errors' => true,
        ]]);

        $body = @file_get_contents($url, false, $context);
        if ($body === false) {
            throw new \RuntimeException('ML service unreachable at ' . $url);
        }

        $decoded = json_decode($body, true);
        if (!is_array($decoded)) {
            throw new \RuntimeException('Invalid JSON returned by ML service');
        }

        return $decoded;
    }

    public function health(): array
    {
        return $this->request('GET', '/health');
    }

    public function predict(array $payload): array
    {
        return $this->request('POST', '/predict', $payload);
    }
}
