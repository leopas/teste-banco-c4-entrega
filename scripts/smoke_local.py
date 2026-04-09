from __future__ import annotations

import json
import time
import urllib.request


def post_json(url: str, payload: dict, headers: dict[str, str] | None = None) -> dict:
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", **(headers or {})},
        method="POST",
    )
    with urllib.request.urlopen(request) as response:
        return json.loads(response.read().decode("utf-8"))


def get_json(url: str, headers: dict[str, str] | None = None) -> dict | list:
    request = urllib.request.Request(url, headers=headers or {}, method="GET")
    with urllib.request.urlopen(request) as response:
        return json.loads(response.read().decode("utf-8"))


def main() -> None:
    login = post_json(
        "http://localhost:8000/api/auth/login",
        {"email": "operador@local", "senha": "operador123"},
    )
    headers = {"Authorization": f"Bearer {login['access_token']}"}

    lancamento = post_json(
        "http://localhost:8000/api/lancamentos",
        {
            "business_date": "2026-04-09",
            "tipo_lancamento_id": "tipo-credito-venda",
            "valor": "150.00",
            "descricao": "Smoke local compose",
            "correlation_id": "smoke-local-001",
            "idempotency_key": "smoke-local-001",
        },
        headers=headers,
    )

    saldo = None
    for _ in range(15):
        consolidado = get_json("http://localhost:8001/api/consolidado?business_date=2026-04-09")
        saldo = consolidado["saldo"]
        if saldo == "150.00":
            break
        time.sleep(1)

    print(
        json.dumps(
            {
                "status": "ok" if saldo == "150.00" else "failed",
                "correlation_id": lancamento["correlation_id"],
                "saldo": saldo,
            }
        )
    )
    if saldo != "150.00":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
