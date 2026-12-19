<?php

declare(strict_types=1);

namespace App;

/** Small idempotent JSON-file store used for users, sessions, results and the catalog cache. */
final class JsonFileStore
{
    private readonly string $directory;

    public function __construct(?string $directory = null)
    {
        $this->directory = rtrim($directory ?: (getenv('STORAGE_PATH') ?: dirname(__DIR__) . '/storage'), '/\\');
    }

    /** @return list<array<string, mixed>> */
    public function all(string $name): array
    {
        $file = $this->file($name);
        if (!is_file($file)) {
            return [];
        }

        $decoded = json_decode((string) file_get_contents($file), true);

        return is_array($decoded) ? array_values($decoded) : [];
    }

    /** @param array<string, mixed> $record @return array<string, mixed> */
    public function append(string $name, array $record): array
    {
        $records = $this->all($name);
        $record['id'] = $record['id'] ?? count($records);
        $records[] = $record;

        file_put_contents(
            $this->file($name),
            json_encode($records, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES),
            LOCK_EX,
        );

        return $record;
    }

    /** @return array<string, mixed>|null */
    public function find(string $name, int $id): ?array
    {
        foreach ($this->all($name) as $record) {
            if ((int) ($record['id'] ?? -1) === $id) {
                return $record;
            }
        }

        return null;
    }

    private function file(string $name): string
    {
        if (preg_match('/^[a-zA-Z0-9_-]+$/', $name) !== 1) {
            throw new \InvalidArgumentException('Invalid store name');
        }

        if (!is_dir($this->directory)) {
            mkdir($this->directory, 0775, true);
        }

        return $this->directory . DIRECTORY_SEPARATOR . $name . '.json';
    }
}
