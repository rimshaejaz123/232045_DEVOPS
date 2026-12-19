<?php

declare(strict_types=1);

namespace App;

use App\Http\Request;
use App\Http\Response;

/** Record/catalog management backed by the documented UNSW-NB15 sample subset. */
final class RecordController
{
    public function __construct(private readonly string $datasetPath)
    {
    }

    /** @return list<array<string, string|null>> */
    private function records(): array
    {
        if (!is_file($this->datasetPath)) {
            return [];
        }

        $handle = fopen($this->datasetPath, 'rb');
        if ($handle === false) {
            return [];
        }

        $header = fgetcsv($handle);
        $rows = [];
        while (($row = fgetcsv($handle)) !== false) {
            if (!is_array($header) || count($row) !== count($header)) {
                continue;
            }
            // Counts were checked above, so array_combine() always succeeds.
            $rows[] = array_combine($header, $row);
        }
        fclose($handle);

        return $rows;
    }

    public function index(Request $request): Response
    {
        $rows = $this->records();
        $limit = min(100, max(1, (int) $request->input('limit', 20)));

        return Response::ok(['count' => count($rows), 'records' => array_slice($rows, 0, $limit)]);
    }

    /** @param array<string, string> $params */
    public function show(Request $request, array $params): Response
    {
        $id = (int) ($params['id'] ?? -1);
        $rows = $this->records();

        if (!isset($rows[$id])) {
            return Response::error(404, 'Record not found');
        }

        return Response::ok(['id' => $id, 'record' => $rows[$id]]);
    }
}
