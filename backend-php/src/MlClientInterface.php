<?php

declare(strict_types=1);

namespace App;

/** Contract for calling the Python ML inference microservice over the Docker network. */
interface MlClientInterface
{
    /** @return array<string, mixed> */
    public function health(): array;

    /** @param array<string, mixed> $payload @return array<string, mixed> */
    public function predict(array $payload): array;
}
