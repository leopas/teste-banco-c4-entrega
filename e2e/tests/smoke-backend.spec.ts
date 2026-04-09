import { test, expect } from "@playwright/test";
import { createServicesHarness } from "./support/services";

test.describe("smoke backend-first", () => {
  const harness = createServicesHarness();

  test.beforeAll(async () => {
    await harness.start();
  });

  test.afterAll(async () => {
    await harness.stop();
  });

  test("login, cadastra tipo, registra credito e consulta consolidado", async ({ request }) => {
    const loginResponse = await request.post(`${harness.lancamentosUrl}/api/auth/login`, {
      data: {
        email: "dono@local",
        senha: "dono123",
      },
    });
    expect(loginResponse.ok()).toBeTruthy();
    const loginPayload = await loginResponse.json();
    const headers = {
      Authorization: `Bearer ${loginPayload.access_token}`,
    };

    const tipoResponse = await request.post(`${harness.lancamentosUrl}/api/tipos-lancamento`, {
      headers,
      data: {
        nome: "Receita Smoke",
        natureza: "CREDITO",
        ativo: true,
      },
    });
    expect(tipoResponse.ok()).toBeTruthy();
    const tipo = await tipoResponse.json();

    const lancamentoResponse = await request.post(`${harness.lancamentosUrl}/api/lancamentos`, {
      headers,
      data: {
        business_date: "2026-04-09",
        tipo_lancamento_id: tipo.id,
        valor: "123.45",
        descricao: "Credito smoke e2e",
        filial_id: "filial-matriz",
        correlation_id: "playwright-smoke-001",
        idempotency_key: "playwright-smoke-001",
      },
    });
    expect(lancamentoResponse.ok()).toBeTruthy();
    const lancamento = await lancamentoResponse.json();

    const eventPayload = {
      id: lancamento.id,
      business_date: lancamento.business_date,
      tipo_lancamento_id: lancamento.tipo_lancamento_id,
      natureza: lancamento.natureza,
      valor: lancamento.valor,
      descricao: lancamento.descricao,
      filial_id: lancamento.filial_id,
      usuario_id: lancamento.usuario_id,
      status: lancamento.status,
      idempotency_key: lancamento.idempotency_key,
      correlation_id: lancamento.correlation_id,
      created_at: lancamento.created_at,
    };

    const processResponse = await request.post(
      `${harness.consolidadoUrl}/api/internal/eventos/lancamentos`,
      { data: eventPayload },
    );
    expect(processResponse.ok()).toBeTruthy();

    const consolidadoResponse = await request.get(
      `${harness.consolidadoUrl}/api/consolidado/filiais/filial-matriz?business_date=2026-04-09`,
    );
    expect(consolidadoResponse.ok()).toBeTruthy();
    const consolidado = await consolidadoResponse.json();
    expect(consolidado.saldo).toBe("123.45");
  });
});
