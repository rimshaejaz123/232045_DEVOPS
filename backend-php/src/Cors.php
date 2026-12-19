<?php

declare(strict_types=1);

namespace App;

/** Cross-Origin Resource Sharing handler for the Angular frontend. */
final class Cors
{
    public static function handle(): void
    {
        $origin = getenv('CORS_ALLOWED_ORIGIN') ?: '*';

        header('Access-Control-Allow-Origin: ' . $origin);
        header('Access-Control-Allow-Methods: GET, POST, PUT, PATCH, DELETE, OPTIONS');
        header('Access-Control-Allow-Headers: Content-Type, Authorization, X-Requested-With');
        header('Access-Control-Max-Age: 86400');

        if ($origin !== '*') {
            header('Access-Control-Allow-Credentials: true');
            header('Vary: Origin');
        }

        if (strtoupper($_SERVER['REQUEST_METHOD'] ?? 'GET') === 'OPTIONS') {
            http_response_code(204);
            exit;
        }
    }
}
