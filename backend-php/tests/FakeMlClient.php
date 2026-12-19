<?php

declare(strict_types=1);

namespace Tests;

use App\MlClientInterface;

/** Test double so PHPUnit never needs the live ML container. */
final class FakeMlClient implements MlClientInterface
{
    /** @var array<string, mixed> */
    public array $response = [
        'prediction' => 'Normal',
        'blocked' => false,
        'action' => 'Traffic Allowed',
        'confidence' => 0.9123,
    ];

    public function health(): array
    {
        return ['status' => 'ok', 'model_loaded' => true];
    }

    public function predict(array $payload): array
    {
        return $this->response;
    }
}
