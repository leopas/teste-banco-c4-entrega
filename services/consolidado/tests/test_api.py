from fastapi.testclient import TestClient

from app.main import create_app


def build_client() -> TestClient:
    return TestClient(create_app())


def payload(
    *,
    event_id: str = "evento-1",
    natureza: str = "CREDITO",
    valor: str = "100.00",
    filial_id: str = "filial-centro",
) -> dict:
    return {
        "id": event_id,
        "business_date": "2026-04-09",
        "tipo_lancamento_id": "tipo-1",
        "natureza": natureza,
        "valor": valor,
        "descricao": "Lancamento de teste",
        "filial_id": filial_id,
        "usuario_id": "operador-seed",
        "status": "REGISTRADO",
        "idempotency_key": f"idem-{event_id}",
        "correlation_id": f"corr-{event_id}",
        "created_at": "2026-04-09T12:00:00Z",
    }


def test_healthcheck() -> None:
    client = build_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "svc-consolidado"}


def test_processa_evento_e_consulta_consolidado() -> None:
    client = build_client()

    process_response = client.post("/api/internal/eventos/lancamentos", json=payload())
    geral_response = client.get("/api/consolidado?business_date=2026-04-09")
    filial_response = client.get("/api/consolidado/filiais/filial-centro?business_date=2026-04-09")

    assert process_response.status_code == 202
    assert process_response.json()["processed"] is True
    assert geral_response.status_code == 200
    assert geral_response.json()["saldo"] == "100.00"
    assert filial_response.status_code == 200
    assert filial_response.json()["saldo"] == "100.00"


def test_metrics_reflete_processamento_e_duplicidade() -> None:
    client = build_client()

    client.post("/api/internal/eventos/lancamentos", json=payload(event_id="evento-duplicado"))
    client.post("/api/internal/eventos/lancamentos", json=payload(event_id="evento-duplicado"))
    response = client.get("/api/metrics")

    assert response.status_code == 200
    assert "consolidado_events_processed_total" in response.text
    assert "consolidado_events_duplicate_total" in response.text
