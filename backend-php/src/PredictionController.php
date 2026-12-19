<?php

declare(strict_types=1);

namespace App;

use App\Http\Request;
use App\Http\Response;

/** POST /api/predict — validates features, calls the ML model, persists the prevention decision. */
final class PredictionController
{
    public function __construct(
        private readonly MlClientInterface $ml,
        private readonly JsonFileStore $store,
        private readonly AuthController $auth,
    ) {
    }

    public function predict(Request $request): Response
    {
        $payload = $request->json;
        if ($payload === null || $payload === []) {
            return Response::error(400, 'A JSON object with feature values is required');
        }

        $required = ['dur', 'rate', 'sbytes', 'dbytes', 'proto', 'service', 'state'];
        $missing = array_values(array_filter(
            $required,
            static fn (string $key): bool => !array_key_exists($key, $payload),
        ));
        if ($missing !== []) {
            return Response::error(422, 'Missing required features', ['missing' => $missing]);
        }

        try {
            $result = $this->ml->predict($payload);
        } catch (\Throwable $exception) {
            return Response::error(502, 'ML inference service unavailable', ['detail' => $exception->getMessage()]);
        }

        if (!isset($result['prediction']) || !array_key_exists('blocked', $result)) {
            return Response::error(502, 'Invalid response from ML service');
        }

        $saved = $this->store->append('results', [
            'prediction' => (string) $result['prediction'],
            'blocked' => (bool) $result['blocked'],
            'action' => (string) ($result['action'] ?? ''),
            'confidence' => (float) ($result['confidence'] ?? 0),
            'user' => $this->auth->currentEmail($request),
            'created_at' => date(DATE_ATOM),
        ]);

        return Response::ok(array_merge($result, ['result_id' => $saved['id']]));
    }
}
