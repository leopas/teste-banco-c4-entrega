from fastapi.testclient import TestClient

from app.main import create_app


def build_client() -> TestClient:
    return TestClient(create_app())


def login_headers(
    client: TestClient,
    *,
    email: str,
    senha: str,
) -> dict[str, str]:
    response = client.post("/api/auth/login", json={"email": email, "senha": senha})
    assert response.status_code == 200
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def registrar_lancamento(
    client: TestClient,
    headers: dict[str, str],
    *,
    descricao: str,
    filial_id: str | None = None,
) -> None:
    payload = {
        "business_date": "2026-04-09",
        "tipo_lancamento_id": "tipo-credito-venda",
        "valor": "125.90",
        "descricao": descricao,
    }
    if filial_id is not None:
        payload["filial_id"] = filial_id
    response = client.post("/api/lancamentos", headers=headers, json=payload)
    assert response.status_code == 201


def test_healthcheck() -> None:
    client = build_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "svc-lancamentos"}


def test_login_emite_token_valido() -> None:
    client = build_client()

    response = client.post(
        "/api/auth/login",
        json={"email": "operador@local", "senha": "operador123"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["token_type"] == "bearer"
    assert payload["user"]["perfil"] == "OPERADOR"
    assert payload["access_token"]


def test_login_rejeita_credenciais_invalidas() -> None:
    client = build_client()

    response = client.post(
        "/api/auth/login",
        json={"email": "operador@local", "senha": "senha-errada"},
    )

    assert response.status_code == 401


def test_registro_de_lancamento_com_jwt() -> None:
    client = build_client()
    headers = login_headers(client, email="operador@local", senha="operador123")

    response = client.post(
        "/api/lancamentos",
        headers=headers,
        json={
            "business_date": "2026-04-09",
            "tipo_lancamento_id": "tipo-credito-venda",
            "valor": "125.90",
            "descricao": "Venda no caixa",
        },
    )

    assert response.status_code == 201
    payload = response.json()
    assert payload["usuario_id"] == "operador-seed"
    assert payload["filial_id"] == "filial-centro"
    assert payload["event_name"] == "LancamentoRegistrado"
    assert payload["event_published"] is True


def test_owner_consegue_criar_e_inativar_tipo() -> None:
    client = build_client()
    headers = login_headers(client, email="dono@local", senha="dono123")

    create_response = client.post(
        "/api/tipos-lancamento",
        headers=headers,
        json={"nome": "Frete", "natureza": "DEBITO", "ativo": True},
    )

    assert create_response.status_code == 201
    tipo_id = create_response.json()["id"]

    update_response = client.patch(
        f"/api/tipos-lancamento/{tipo_id}",
        headers=headers,
        json={"ativo": False},
    )

    assert update_response.status_code == 200
    assert update_response.json()["ativo"] is False


def test_nao_dono_nao_gerencia_catalogo() -> None:
    client = build_client()
    headers = login_headers(client, email="supervisor@local", senha="supervisor123")

    response = client.post(
        "/api/tipos-lancamento",
        headers=headers,
        json={"nome": "Frete", "natureza": "DEBITO", "ativo": True},
    )

    assert response.status_code == 403


def test_operador_ve_apenas_os_proprios_lancamentos() -> None:
    client = build_client()
    operador_headers = login_headers(client, email="operador@local", senha="operador123")
    supervisor_headers = login_headers(client, email="supervisor@local", senha="supervisor123")

    registrar_lancamento(client, operador_headers, descricao="Venda operador")
    registrar_lancamento(client, supervisor_headers, descricao="Venda supervisor")

    response = client.get("/api/lancamentos", headers=operador_headers)

    assert response.status_code == 200
    payload = response.json()
    assert len(payload) == 1
    assert payload[0]["usuario_id"] == "operador-seed"


def test_supervisor_ve_lancamentos_da_sua_filial() -> None:
    client = build_client()
    supervisor_headers = login_headers(client, email="supervisor@local", senha="supervisor123")
    dono_headers = login_headers(client, email="dono@local", senha="dono123")

    registrar_lancamento(client, supervisor_headers, descricao="Venda filial centro")
    registrar_lancamento(client, dono_headers, descricao="Venda matriz", filial_id="filial-matriz")

    response = client.get("/api/lancamentos", headers=supervisor_headers)

    assert response.status_code == 200
    payload = response.json()
    assert len(payload) == 1
    assert payload[0]["filial_id"] == "filial-centro"


def test_dono_ve_visao_total_e_pode_filtrar_filial() -> None:
    client = build_client()
    supervisor_headers = login_headers(client, email="supervisor@local", senha="supervisor123")
    dono_headers = login_headers(client, email="dono@local", senha="dono123")

    registrar_lancamento(client, supervisor_headers, descricao="Venda filial centro")
    registrar_lancamento(client, dono_headers, descricao="Venda matriz", filial_id="filial-matriz")

    all_response = client.get("/api/lancamentos", headers=dono_headers)
    branch_response = client.get("/api/lancamentos?filial_id=filial-centro", headers=dono_headers)

    assert all_response.status_code == 200
    assert len(all_response.json()) == 2
    assert branch_response.status_code == 200
    assert len(branch_response.json()) == 1
    assert branch_response.json()[0]["filial_id"] == "filial-centro"


def test_retorna_422_para_tipo_invalido() -> None:
    client = build_client()
    headers = login_headers(client, email="operador@local", senha="operador123")

    response = client.post(
        "/api/lancamentos",
        headers=headers,
        json={
            "business_date": "2026-04-09",
            "tipo_lancamento_id": "tipo-ausente",
            "valor": "125.90",
            "descricao": "Venda no caixa",
        },
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Tipo de lancamento inexistente ou inativo."
