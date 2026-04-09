from __future__ import annotations

import json
import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LANCAMENTOS_DIR = ROOT / "services" / "lancamentos"
CONSOLIDADO_DIR = ROOT / "services" / "consolidado"


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def wait_for(url: str, *, timeout: float = 20.0) -> None:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url):
                return
        except Exception:
            time.sleep(0.5)
    raise RuntimeError(f"Servico nao ficou pronto: {url}")


def start_service(service_dir: Path, port: int) -> subprocess.Popen:
    env = os.environ.copy()
    env["APP_STORAGE_MODE"] = "memory"
    env["APP_BROKER_MODE"] = "memory"
    return subprocess.Popen(
        [
            sys.executable,
            "-c",
            (
                "import sys, uvicorn; "
                f"sys.path.insert(0, r'{service_dir / 'src'}'); "
                "from app.main import app; "
                f"uvicorn.run(app, host='127.0.0.1', port={port})"
            ),
        ],
        cwd=service_dir,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def post_json(url: str, payload: dict, *, headers: dict[str, str] | None = None) -> tuple[int, dict]:
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", **(headers or {})},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read().decode("utf-8"))


def get_json(url: str, *, headers: dict[str, str] | None = None) -> tuple[int, dict | list]:
    request = urllib.request.Request(url, headers=headers or {}, method="GET")
    with urllib.request.urlopen(request) as response:
        return response.status, json.loads(response.read().decode("utf-8"))


def derive_event_payload(lancamento_response: dict) -> dict:
    return {
        "id": lancamento_response["id"],
        "business_date": lancamento_response["business_date"],
        "tipo_lancamento_id": lancamento_response["tipo_lancamento_id"],
        "natureza": lancamento_response["natureza"],
        "valor": lancamento_response["valor"],
        "descricao": lancamento_response["descricao"],
        "filial_id": lancamento_response["filial_id"],
        "usuario_id": lancamento_response["usuario_id"],
        "status": lancamento_response["status"],
        "idempotency_key": lancamento_response["idempotency_key"],
        "correlation_id": lancamento_response["correlation_id"],
        "created_at": lancamento_response["created_at"],
    }


def test_queda_do_consolidado_nao_impede_lancamento_e_retomada_reprocessa() -> None:
    lancamentos_port = free_port()
    consolidado_port = free_port()
    lancamentos = start_service(LANCAMENTOS_DIR, lancamentos_port)
    consolidado = start_service(CONSOLIDADO_DIR, consolidado_port)

    try:
        wait_for(f"http://127.0.0.1:{lancamentos_port}/health")
        wait_for(f"http://127.0.0.1:{consolidado_port}/health")

        status, login = post_json(
            f"http://127.0.0.1:{lancamentos_port}/api/auth/login",
            {"email": "operador@local", "senha": "operador123"},
        )
        assert status == 200
        headers = {"Authorization": f"Bearer {login['access_token']}"}

        consolidado.terminate()
        consolidado.wait(timeout=10)

        status, lancamento = post_json(
            f"http://127.0.0.1:{lancamentos_port}/api/lancamentos",
            {
                "business_date": "2026-04-09",
                "tipo_lancamento_id": "tipo-credito-venda",
                "valor": "99.50",
                "descricao": "Integrado sem consolidado",
            },
            headers=headers,
        )
        assert status == 201
        assert {"id", "business_date", "tipo_lancamento_id", "natureza", "filial_id", "usuario_id"} <= set(
            lancamento.keys()
        )

        consolidado = start_service(CONSOLIDADO_DIR, consolidado_port)
        wait_for(f"http://127.0.0.1:{consolidado_port}/health")

        event_payload = derive_event_payload(lancamento)
        status, processed = post_json(
            f"http://127.0.0.1:{consolidado_port}/api/internal/eventos/lancamentos",
            event_payload,
        )
        assert status == 202
        assert processed["processed"] is True

        status, consolidado_geral = get_json(
            f"http://127.0.0.1:{consolidado_port}/api/consolidado?business_date=2026-04-09"
        )
        assert status == 200
        assert consolidado_geral["saldo"] == "99.50"

        status, duplicado = post_json(
            f"http://127.0.0.1:{consolidado_port}/api/internal/eventos/lancamentos",
            event_payload,
        )
        assert status == 202
        assert duplicado["processed"] is False

        status, por_filial = get_json(
            f"http://127.0.0.1:{consolidado_port}/api/consolidado/filiais/filial-centro?business_date=2026-04-09"
        )
        assert status == 200
        assert por_filial["saldo"] == "99.50"
    finally:
        lancamentos.terminate()
        if lancamentos.poll() is None:
            lancamentos.wait(timeout=10)
        consolidado.terminate()
        if consolidado.poll() is None:
            consolidado.wait(timeout=10)
