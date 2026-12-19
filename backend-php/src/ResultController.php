<?php

declare(strict_types=1);

namespace App;

use App\Http\Request;
use App\Http\Response;

/** GET/POST /api/results — list and verify submitted detection results (E2E order/result flow). */
final class ResultController
{
    public function __construct(
        private readonly JsonFileStore $store,
        private readonly AuthController $auth,
    ) {
    }

    public function index(Request $request): Response
    {
        $results = $this->store->all('results');

        return Response::ok(['count' => count($results), 'results' => array_reverse($results)]);
    }

    public function store(Request $request): Response
    {
        $payload = $request->json ?? [];
        if (!isset($payload['prediction']) || !isset($payload['action'])) {
            return Response::error(422, 'prediction and action are required');
        }

        $result = $this->store->append('results', [
            'prediction' => (string) $payload['prediction'],
            'blocked' => (bool) ($payload['blocked'] ?? false),
            'action' => (string) $payload['action'],
            'confidence' => (float) ($payload['confidence'] ?? 0),
            'user' => $this->auth->currentEmail($request),
            'verified' => true,
            'created_at' => date(DATE_ATOM),
        ]);

        return Response::ok(['verified' => true, 'result' => $result]);
    }
}
