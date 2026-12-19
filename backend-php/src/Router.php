<?php

declare(strict_types=1);

namespace App;

use App\Http\Request;
use App\Http\Response;

/** Minimal route matcher with {parameter} support. */
final class Router
{
    /** @var list<array{0: string, 1: string, 2: callable}> */
    private array $routes = [];

    public function add(string $method, string $pattern, callable $handler): void
    {
        $this->routes[] = [strtoupper($method), $pattern, $handler];
    }

    /**
     * @return array{handler: callable, params: array<string, string>}|null
     */
    public function match(string $method, string $path): ?array
    {
        foreach ($this->routes as [$routeMethod, $pattern, $handler]) {
            if ($routeMethod !== strtoupper($method)) {
                continue;
            }

            $regex = '#^' . preg_replace_callback(
                '/\{([a-zA-Z_]+)\}/',
                static fn (array $m): string => '(?P<' . $m[1] . '>[^/]+)',
                $pattern,
            ) . '$#';

            if (preg_match($regex, $path, $matches) === 1) {
                $params = [];
                foreach ($matches as $key => $value) {
                    if (is_string($key)) {
                        $params[$key] = $value;
                    }
                }

                return ['handler' => $handler, 'params' => $params];
            }
        }

        return null;
    }

    public function dispatch(Request $request): void
    {
        $route = $this->match($request->method, $request->path);

        if ($route === null) {
            (new Response(404, ['error' => 'Route not found', 'path' => $request->path]))->send();

            return;
        }

        try {
            $response = ($route['handler'])($request, $route['params']);
            if (!$response instanceof Response) {
                throw new \RuntimeException('Route handler must return an App\\Http\\Response');
            }
            $response->send();
        } catch (\Throwable $exception) {
            (new Response(500, ['error' => 'Internal server error', 'detail' => $exception->getMessage()]))->send();
        }
    }
}
