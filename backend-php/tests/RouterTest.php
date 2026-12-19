<?php

declare(strict_types=1);

namespace Tests;

use App\Http\Response;
use App\Router;
use PHPUnit\Framework\TestCase;

final class RouterTest extends TestCase
{
    public function testParameterisedRouteMatchesAndExtractsId(): void
    {
        $router = new Router();
        $router->add('GET', '/api/records/{id}', static fn (): Response => new Response());

        $match = $router->match('GET', '/api/records/7');

        self::assertNotNull($match);
        self::assertSame('7', $match['params']['id']);
    }

    public function testWrongMethodDoesNotMatch(): void
    {
        $router = new Router();
        $router->add('GET', '/api/records/{id}', static fn (): Response => new Response());

        self::assertNull($router->match('POST', '/api/records/7'));
    }

    public function testUnknownRouteDoesNotMatch(): void
    {
        $router = new Router();
        $router->add('GET', '/health', static fn (): Response => new Response());

        self::assertNull($router->match('GET', '/does-not-exist'));
    }
}
