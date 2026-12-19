<?php

declare(strict_types=1);

/**
 * PHP API front controller.
 * Run locally: php -S 127.0.0.1:8080 -t public public/index.php
 */
$composerAutoload = dirname(__DIR__) . '/vendor/autoload.php';
require is_file($composerAutoload) ? $composerAutoload : dirname(__DIR__) . '/autoload.php';

use App\AuthController;
use App\Cors;
use App\HealthController;
use App\Http\Request;
use App\Http\Response;
use App\JsonFileStore;
use App\MlClient;
use App\PredictionController;
use App\RecordController;
use App\ResultController;
use App\Router;

Cors::handle();

$path = parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH) ?: '/';
$staticFile = __DIR__ . $path;
if ($path !== '/' && is_file($staticFile)) {
    return false;
}

$store = new JsonFileStore();
$auth = new AuthController($store);
$ml = new MlClient();

$recordController = new RecordController(
    getenv('DATASET_PATH') ?: dirname(__DIR__, 2) . '/dataset/sample_inputs.csv',
);
$predictionController = new PredictionController($ml, $store, $auth);
$resultController = new ResultController($store, $auth);

$router = new Router();
$router->add('GET', '/health', static fn (Request $request, array $params): Response => (new HealthController($ml))->show($request));
$router->add('POST', '/api/auth/register', static fn (Request $request, array $params): Response => $auth->register($request));
$router->add('POST', '/api/auth/login', static fn (Request $request, array $params): Response => $auth->login($request));
$router->add('GET', '/api/me', static fn (Request $request, array $params): Response => $auth->me($request));
$router->add('GET', '/api/records', static fn (Request $request, array $params): Response => $recordController->index($request));
$router->add('GET', '/api/records/{id}', static fn (Request $request, array $params): Response => $recordController->show($request, $params));
$router->add('POST', '/api/predict', static fn (Request $request, array $params): Response => $predictionController->predict($request));
$router->add('GET', '/api/results', static fn (Request $request, array $params): Response => $resultController->index($request));
$router->add('POST', '/api/results', static fn (Request $request, array $params): Response => $resultController->store($request));

$rawBody = file_get_contents('php://input');
$decoded = json_decode($rawBody === false ? '' : $rawBody, true);
$headers = function_exists('getallheaders') ? (array) getallheaders() : [];

$request = new Request(
    strtoupper($_SERVER['REQUEST_METHOD'] ?? 'GET'),
    $path,
    $_GET,
    is_array($decoded) ? $decoded : null,
    $headers,
);

$router->dispatch($request);
