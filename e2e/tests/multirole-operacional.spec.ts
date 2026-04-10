import { expect, test } from "@playwright/test";

import { evidenceScreenshot, loginAs, registrarLancamentoViaUi, saldoTextoNaTabelaPorFilial } from "./support/fixtures";
import { FILIAL_CENTRO, FILIAL_NORTE } from "./support/filiais";
import { createFullStackHarness } from "./support/fullstack";
import { BUSINESS_DATE, TIPO_CREDITO_LABEL, TIPO_DEBITO_LABEL, USERS } from "./support/users";

/**
 * Cenarios em serie: acumulam estado no mesmo ambiente (lancamentos + consolidado in-memory).
 * Filial norte recebe lancamentos via dono (campo de filial habilitado); filial centro via operador. Consolidado e supervisores refletem o RBAC por filial.
 * Isto demonstra consistencia funcional do MVP em uso operacional simulado — nao e benchmark nem teste de carga.
 */
test.describe("evidencias operacionais multi-perfil", () => {
  const harness = createFullStackHarness();
  test.describe.configure({ mode: "serial" });
  test.setTimeout(900_000);

  test.beforeAll(async () => {
    await harness.start();
  }, { timeout: 900_000 });

  test.afterAll(async () => {
    await harness.stop();
  });

  test("Cenario A — operador (filial-centro) registra creditos e debitos", async ({ page, request }, testInfo) => {
    await loginAs(page, { uiUrl: harness.uiUrl, lancamentosUrl: harness.lancamentosUrl }, USERS.operadorCentro.email, USERS.operadorCentro.password);
    await evidenceScreenshot(page, testInfo, "01-login-dashboard-operador-centro");

    await registrarLancamentoViaUi(page, request, harness.consolidadoUrl, {
      tipoLabel: TIPO_CREDITO_LABEL,
      valor: "100.00",
      descricao: "evid-A credito 1",
    });
    await expect(page.getByTestId("lancamento-success")).toContainText("sucesso");

    await registrarLancamentoViaUi(page, request, harness.consolidadoUrl, {
      tipoLabel: TIPO_CREDITO_LABEL,
      valor: "50.00",
      descricao: "evid-A credito 2",
    });

    await registrarLancamentoViaUi(page, request, harness.consolidadoUrl, {
      tipoLabel: TIPO_DEBITO_LABEL,
      valor: "30.00",
      descricao: "evid-A debito 1",
    });

    await registrarLancamentoViaUi(page, request, harness.consolidadoUrl, {
      tipoLabel: TIPO_DEBITO_LABEL,
      valor: "20.00",
      descricao: "evid-A debito 2",
    });

    await expect(page.getByTestId("lancamentos-table")).toContainText("evid-A credito 1");
    await expect(page.getByTestId("lancamentos-table")).toContainText("evid-A debito 2");
    await evidenceScreenshot(page, testInfo, "02-lancamentos-operador-centro");
  });

  test("Setup multi-filial — dono registra movimentacoes em filial-norte", async ({ page, request }) => {
    await loginAs(page, { uiUrl: harness.uiUrl, lancamentosUrl: harness.lancamentosUrl }, USERS.dono.email, USERS.dono.password);

    await registrarLancamentoViaUi(
      page,
      request,
      harness.consolidadoUrl,
      {
        tipoLabel: TIPO_CREDITO_LABEL,
        valor: "200.00",
        descricao: "evid-norte credito 1",
      },
      { filialId: FILIAL_NORTE },
    );
    await registrarLancamentoViaUi(
      page,
      request,
      harness.consolidadoUrl,
      {
        tipoLabel: TIPO_DEBITO_LABEL,
        valor: "40.00",
        descricao: "evid-norte debito 1",
      },
      { filialId: FILIAL_NORTE },
    );
    await expect(page.getByTestId("lancamentos-table")).toContainText(FILIAL_NORTE);
  });

  test("Cenario B — supervisor (filial-centro): lancamentos e consolidado sem visao da filial norte", async ({
    page,
  }, testInfo) => {
    const urls = { uiUrl: harness.uiUrl, lancamentosUrl: harness.lancamentosUrl };

    await loginAs(page, urls, USERS.supervisorCentro.email, USERS.supervisorCentro.password);
    await evidenceScreenshot(page, testInfo, "03-login-dashboard-supervisor-centro");

    await page.getByTestId("nav-lancamentos").click();
    await expect(page.getByTestId("lancamentos-table")).toContainText("evid-A credito 1");
    await expect(page.getByTestId("lancamentos-table")).toContainText(FILIAL_CENTRO);
    await expect(page.getByTestId("lancamentos-table")).not.toContainText("evid-norte credito 1");
    await evidenceScreenshot(page, testInfo, "04-supervisor-centro-lancamentos");

    await page.getByTestId("nav-dashboard").click();
    await page.getByTestId("dashboard-date").fill(BUSINESS_DATE);
    await page.getByTestId("dashboard-refresh").click();

    await expect(page.getByTestId("dashboard-table")).toContainText(FILIAL_CENTRO);
    await expect(page.getByTestId("dashboard-table")).not.toContainText(FILIAL_NORTE);
    const saldoCentroSup = await saldoTextoNaTabelaPorFilial(page, FILIAL_CENTRO);
    await expect(page.getByTestId("dashboard-card-saldo")).toContainText(saldoCentroSup);
    await evidenceScreenshot(page, testInfo, "05-supervisor-centro-consolidado-filial");

    await page.getByTestId(`dashboard-row-${FILIAL_CENTRO}`).click();
    await expect(page.getByTestId("dashboard-drilldown")).toContainText(FILIAL_CENTRO);
    await expect(page.getByTestId("dashboard-drilldown")).toContainText(saldoCentroSup);
  });

  test("Cenario C e D — dono ve consolidado geral, reflexo multi-filial e drilldown", async ({ page }, testInfo) => {
    await loginAs(page, { uiUrl: harness.uiUrl, lancamentosUrl: harness.lancamentosUrl }, USERS.dono.email, USERS.dono.password);
    await evidenceScreenshot(page, testInfo, "07-login-dashboard-dono");

    await page.getByTestId("dashboard-date").fill(BUSINESS_DATE);
    await page.getByTestId("dashboard-refresh").click();

    await expect(page.getByTestId("dashboard-table")).toContainText(FILIAL_CENTRO);
    await expect(page.getByTestId("dashboard-table")).toContainText(FILIAL_NORTE);
    const saldoCentroDono = await saldoTextoNaTabelaPorFilial(page, FILIAL_CENTRO);
    const saldoNorteDono = await saldoTextoNaTabelaPorFilial(page, FILIAL_NORTE);
    const somaSaldos = (Number(saldoCentroDono) + Number(saldoNorteDono)).toFixed(2);
    await expect(page.getByTestId("dashboard-card-saldo")).toContainText(somaSaldos);
    await evidenceScreenshot(page, testInfo, "08-dono-consolidado-geral");

    await page.getByTestId(`dashboard-row-${FILIAL_CENTRO}`).click();
    await expect(page.getByTestId("dashboard-drilldown")).toContainText(FILIAL_CENTRO);
    await expect(page.getByTestId("dashboard-drilldown")).toContainText(saldoCentroDono);
    await evidenceScreenshot(page, testInfo, "09-dono-drilldown-filial-centro");

    await page.getByTestId(`dashboard-row-${FILIAL_NORTE}`).click();
    await expect(page.getByTestId("dashboard-drilldown")).toContainText(FILIAL_NORTE);
    await expect(page.getByTestId("dashboard-drilldown")).toContainText(saldoNorteDono);
    await evidenceScreenshot(page, testInfo, "10-dono-drilldown-filial-norte");
  });
});
