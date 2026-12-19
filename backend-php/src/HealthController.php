<?php

declare(strict_types=1);

namespace App;

use App\Http\Request;
use App\Http\Response;

/** GET /health — reports PHP API status and reachability of the ML microservice. */
final class HealthController
{
    public function __construct(private readonly MlClientInterface $ml)
    {
    }

    public function show(Request $request): Response
    {
        try {
            $ml = $this->ml->health();
            $healthy = ($ml['status'] ?? '') === 'ok';
        } catch (\Throwable $exception) {
            $ml = ['error' => $exception->getMessage()];
            $healthy = false;
        }

        return new Response($healthy ? 200 : 503, [
            'status' => $healthy ? 'ok' : 'degraded',
            'service' => 'php-api',
            'ml_service' => $ml,
            'timestamp' => date(DATE_ATOM),
        ]);
    }
}
