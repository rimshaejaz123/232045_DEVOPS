#!/usr/bin/env python3
"""Combined end-to-end gate for the multi-service stack.

Checks: PHP health -> catalog list/detail -> register/login/session ->
feature submission to the ML service through PHP -> prevention decision ->
result verification -> Angular UI reachability.

Usage:
    python scripts/e2e_check.py --timeout 180
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CHECKS: list[bool] = []


def request(
    method: str,
    url: str,
    payload: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: int = 15,
) -> tuple[int, Any]:
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    merged = {"Content-Type": "application/json"}
    merged.update(headers or {})
    req = urllib.request.Request(url, data=body, headers=merged, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            raw = response.read().decode("utf-8", errors="replace")
            return response.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as error:
        raw = error.read().decode("utf-8", errors="replace")
        try:
            return error.code, json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            return error.code, {"raw": raw}


def wait_for_health(url: str, timeout: int) -> dict[str, Any]:
    deadline = time.monotonic() + timeout
    last_error: Exception | None = None
    while time.monotonic() < deadline:
        try:
            status, payload = request("GET", url, timeout=5)
            if status == 200:
                return payload
            last_error = RuntimeError(f"HTTP {status}: {payload}")
        except Exception as error:  # noqa: BLE001 - readiness polling
            last_error = error
        time.sleep(2)
    raise RuntimeError(
        f"PHP API did not become healthy within {timeout}s: {last_error}\n"
        "Start the stack first: docker compose up -d --build\n"
        "Then check: docker compose ps"
    )


def check(label: str, condition: bool, detail: str = "") -> None:
    if condition:
        print(f"[PASS] {label}")
    else:
        print(f"[FAIL] {label} {detail}", file=sys.stderr)
    CHECKS.append(condition)


def get_text(url: str, timeout: int = 15) -> str:
    with urllib.request.urlopen(url, timeout=timeout) as response:
        return response.read().decode("utf-8", errors="replace")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--php-url", default="http://localhost:8080")
    parser.add_argument("--frontend-url", default="http://localhost:4200")
    parser.add_argument("--timeout", type=int, default=180, help="readiness timeout in seconds")
    args = parser.parse_args()

    php = args.php_url.rstrip("/")
    frontend = args.frontend_url.rstrip("/")

    health = wait_for_health(f"{php}/health", args.timeout)
    check("PHP /health reports ok", health.get("status") == "ok", str(health))
    check("PHP API sees ML service", health.get("ml_service", {}).get("status") == "ok", str(health))

    status, catalog = request("GET", f"{php}/api/records?limit=1")
    check("GET /api/records returns catalog rows", status == 200 and catalog.get("count", 0) >= 1, str(catalog)[:200])

    status, record = request("GET", f"{php}/api/records/0")
    check("GET /api/records/0 returns detail", status == 200 and "record" in record, str(record)[:200])

    email = f"e2e-{int(time.time())}@example.com"
    status, registration = request("POST", f"{php}/api/auth/register", {"email": email, "password": "secret123"})
    token = str(registration.get("token", ""))
    check("POST /api/auth/register creates session", status == 200 and bool(token), str(registration)[:200])

    status, identity = request("GET", f"{php}/api/me", headers={"Authorization": f"Bearer {token}"})
    check("GET /api/me authenticates bearer token", status == 200 and identity.get("authenticated") is True, str(identity)[:200])

    sample = json.loads((ROOT / "ml-service" / "test_payload.json").read_text(encoding="utf-8"))
    status, prediction = request("POST", f"{php}/api/predict", sample)
    check("POST /api/predict returns 200", status == 200, str(prediction)[:200])
    check("Prediction includes class and confidence", "prediction" in prediction and 0 <= float(prediction.get("confidence", -1)) <= 1, str(prediction)[:200])
    check("Prevention gate returns blocked + action", isinstance(prediction.get("blocked"), bool) and bool(prediction.get("action")), str(prediction)[:200])

    status, submitted = request(
        "POST",
        f"{php}/api/results",
        dict(prediction, note="combined-e2e-gate"),
        headers={"Authorization": f"Bearer {token}"},
    )
    check("POST /api/results verifies submission", status == 200 and submitted.get("verified") is True, str(submitted)[:200])

    status, results = request("GET", f"{php}/api/results")
    check("GET /api/results lists persisted results", status == 200 and results.get("count", 0) >= 1, str(results)[:200])

    try:
        page = get_text(f"{frontend}/")
        check("Angular UI is publicly reachable", "Network Attack Classifier" in page, page[:120])
    except Exception as error:  # noqa: BLE001
        check("Angular UI is publicly reachable", False, str(error))

    passed = sum(CHECKS)
    print(f"\nE2E summary: {passed}/{len(CHECKS)} checks passed")
    return 0 if all(CHECKS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
