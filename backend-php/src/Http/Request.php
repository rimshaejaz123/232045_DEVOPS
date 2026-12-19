<?php

declare(strict_types=1);

namespace App\Http;

/** Lightweight PSR-7-style request abstraction used by the PHP API tier. */
final class Request
{
    /**
     * @param array<string, mixed> $query
     * @param array<string, mixed>|null $json
     * @param array<string, mixed> $headers
     */
    public function __construct(
        public readonly string $method,
        public readonly string $path,
        public readonly array $query = [],
        public readonly ?array $json = null,
        public readonly array $headers = [],
    ) {
    }

    public function header(string $name, string $default = ''): string
    {
        foreach ($this->headers as $key => $value) {
            if (strcasecmp((string) $key, $name) === 0) {
                return (string) $value;
            }
        }

        return $default;
    }

    public function input(string $key, mixed $default = null): mixed
    {
        if ($this->json !== null && array_key_exists($key, $this->json)) {
            return $this->json[$key];
        }

        return $this->query[$key] ?? $default;
    }
}
