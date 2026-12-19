<?php

declare(strict_types=1);

namespace App\Http;

/** JSON response returned by every PHP API route. */
final class Response
{
    /** @param array<string, mixed> $body */
    public function __construct(public readonly int $status = 200, public readonly array $body = [])
    {
    }

    /** @param array<string, mixed> $body */
    public static function ok(array $body): self
    {
        return new self(200, $body);
    }

    /** @param array<string, mixed> $extra */
    public static function error(int $status, string $message, array $extra = []): self
    {
        return new self($status, array_merge(['error' => $message], $extra));
    }

    public function send(): void
    {
        http_response_code($this->status);
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode($this->body, JSON_UNESCAPED_SLASHES | JSON_INVALID_UTF8_SUBSTITUTE);
    }
}
