<?php

declare(strict_types=1);

namespace Tests;

use App\AuthController;
use App\Http\Request;
use App\JsonFileStore;
use App\PredictionController;
use PHPUnit\Framework\TestCase;

final class PredictionControllerTest extends TestCase
{
    private string $directory;

    protected function setUp(): void
    {
        $this->directory = sys_get_temp_dir() . '/nids-php-' . bin2hex(random_bytes(5));
        mkdir($this->directory, 0775, true);
    }

    protected function tearDown(): void
    {
        foreach (glob($this->directory . '/*') ?: [] as $file) {
            unlink($file);
        }
        rmdir($this->directory);
    }

    public function testPredictReturnsPreventionDecisionAndPersistsResult(): void
    {
        $store = new JsonFileStore($this->directory);
        $controller = new PredictionController(new FakeMlClient(), $store, new AuthController($store));

        $response = $controller->predict(new Request('POST', '/api/predict', [], self::payload(), []));

        self::assertSame(200, $response->status);
        self::assertSame('Normal', $response->body['prediction']);
        self::assertFalse($response->body['blocked']);
        self::assertSame('Traffic Allowed', $response->body['action']);
        self::assertArrayHasKey('result_id', $response->body);
        self::assertCount(1, $store->all('results'));
    }

    public function testAttackPayloadIsMarkedBlocked(): void
    {
        $store = new JsonFileStore($this->directory);
        $client = new FakeMlClient();
        $client->response = [
            'prediction' => 'Exploits',
            'blocked' => true,
            'action' => 'Traffic Blocked (Prevention Triggered: Exploits)',
            'confidence' => 0.8312,
        ];
        $controller = new PredictionController($client, $store, new AuthController($store));

        $response = $controller->predict(new Request('POST', '/api/predict', [], self::payload(), []));

        self::assertSame(200, $response->status);
        self::assertTrue($response->body['blocked']);
        self::assertStringContainsString('Blocked', $response->body['action']);
    }

    public function testMissingFeaturesAreRejected(): void
    {
        $store = new JsonFileStore($this->directory);
        $controller = new PredictionController(new FakeMlClient(), $store, new AuthController($store));

        $response = $controller->predict(new Request('POST', '/api/predict', [], ['dur' => 0.1], []));

        self::assertSame(422, $response->status);
        self::assertArrayHasKey('missing', $response->body);
    }

    public function testEmptyBodyIsRejected(): void
    {
        $store = new JsonFileStore($this->directory);
        $controller = new PredictionController(new FakeMlClient(), $store, new AuthController($store));

        $response = $controller->predict(new Request('POST', '/api/predict'));

        self::assertSame(400, $response->status);
    }

    /** @return array<string, mixed> */
    private static function payload(): array
    {
        return [
            'dur' => 0.000011,
            'rate' => 90909.0902,
            'sbytes' => 496,
            'dbytes' => 0,
            'sttl' => 254,
            'sload' => 180363632,
            'dload' => 0,
            'dloss' => 0,
            'smeansz' => 248,
            'dmeansz' => 0,
            'Sintpkt' => 0.011,
            'Dintpkt' => 0,
            'Sjit' => 0,
            'djit' => 0,
            'tcprtt' => 0,
            'synack' => 0,
            'ackdat' => 0,
            'ct_state_ttl' => 2,
            'ct_srv_src' => 2,
            'ct_srv_dst' => 2,
            'ct_dst_sport_ltm' => 1,
            'ct_dst_src_ltm' => 2,
            'ct_src_dport_ltm' => 1,
            'proto' => 'udp',
            'service' => '-',
            'state' => 'INT',
        ];
    }
}
