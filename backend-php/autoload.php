<?php

declare(strict_types=1);

/**
 * Lightweight PSR-4 autoloader used when Composer's vendor/autoload.php is
 * absent (e.g. the runtime container, which needs no third-party packages).
 * CI and PHPUnit use the real Composer autoloader from vendor/.
 */
spl_autoload_register(static function (string $class): void {
    $prefix = 'App\\';
    if (!str_starts_with($class, $prefix)) {
        return;
    }

    $relative = substr($class, strlen($prefix));
    $file = __DIR__ . '/src/' . str_replace('\\', '/', $relative) . '.php';
    if (is_file($file)) {
        require $file;
    }
});
