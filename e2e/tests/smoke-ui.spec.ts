import { expect, test } from "@playwright/test";

import { createFullStackHarness } from "./support/fullstack";

/** Data isolada para o smoke nao acumular com outros E2E no consolidado in-memory. */
const SMOKE_BUSINESS_DATE = "2030-01-15";

test.describe("smoke ui ponta a ponta", () => {
  const harness = createFullStackHarness();
  test.setTimeout(180_000);

  test.beforeAll(async () => {
    await harness.start();
  }, { timeout: 300_000 });

  test.afterAll(async () => {
    await harness.stop();
  });

  test("dono cria tipo, operador registra credito e dono visualiza dashboard", async ({
    page,
    request,
  }) => {
    await page.goto(`${harness.uiUrl}/login`);
    await page.getByTestId("login-email").fill("dono@local");
    await page.getByTestId("login-password").fill("dono123");
    await page.getByTestId("login-submit").click();
    await page.waitForURL("**/dashboard");

    await page.getByTestId("nav-tipos").click();
    await page.getByTestId("tipo-nome").fill("Credito E2E");
    await page.getByTestId("tipo-natureza").selectOption("CREDITO");
    await page.getByTestId("tipo-submit").click();
    await expect(page.getByTestId("tipos-table")).toContainText("Credito E2E");

    await page.getByTestId("nav-logout").click();
    await page.waitForURL("**/login");

    await page.getByTestId("login-email").fill("operador@local");
    await page.getByTestId("login-password").fill("operador123");
    await page.getByTestId("login-submit").click();
    await page.waitForURL("**/dashboard");

    await page.getByTestId("nav-lancamentos").click();
    await page.getByTestId("lancamento-data").fill(SMOKE_BUSINESS_DATE);
    await page.getByTestId("lancamento-tipo").selectOption({ label: "Credito E2E" });
    await page.getByTestId("lancamento-valor").fill("123.45");
    await page.getByTestId("lancamento-descricao").fill("Credito smoke ui");

    const lancamentoResponsePromise = page.waitForResponse(
      (response) =>
        response.url().includes("/api/lancamentos") &&
        response.request().method() === "POST" &&
        response.status() === 201,
    );
    await page.getByTestId("lancamento-submit").click();
    const lancamentoResponse = await lancamentoResponsePromise;
    const lancamento = await lancamentoResponse.json();

    await expect(page.getByTestId("lancamentos-table")).toContainText("Credito smoke ui");

    const processResponse = await request.post(
      `${harness.consolidadoUrl}/api/internal/eventos/lancamentos`,
      {
        data: {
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
        },
      },
    );
    expect(processResponse.ok()).toBeTruthy();

    await page.getByTestId("nav-logout").click();
    await page.waitForURL("**/login");

    await page.getByTestId("login-email").fill("dono@local");
    await page.getByTestId("login-password").fill("dono123");
    await page.getByTestId("login-submit").click();
    await page.waitForURL("**/dashboard");

    await page.getByTestId("dashboard-date").fill(SMOKE_BUSINESS_DATE);
    await page.getByTestId("dashboard-refresh").click();
    await expect(page.getByTestId("dashboard-card-saldo")).toContainText("123.45");
    await expect(page.getByTestId("dashboard-table")).toContainText("filial-centro");
    await page.getByTestId("dashboard-row-filial-centro").click();
    await expect(page.getByTestId("dashboard-drilldown")).toContainText("filial-centro");
    await expect(page.getByTestId("dashboard-drilldown")).toContainText("123.45");
  });
});
