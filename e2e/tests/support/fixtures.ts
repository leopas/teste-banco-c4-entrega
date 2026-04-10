import { request as playwrightRequest } from "@playwright/test";
import type { Page } from "@playwright/test";
import type { TestInfo } from "@playwright/test";

import { BUSINESS_DATE } from "./users";

type LancamentoJson = {
  id: string;
  business_date: string;
  tipo_lancamento_id: string;
  natureza: string;
  valor: string;
  descricao: string;
  filial_id: string;
  usuario_id: string;
  status: string;
  idempotency_key: string;
  correlation_id: string;
  created_at: string;
};

export type LoginHarnessUrls = {
  uiUrl: string;
  lancamentosUrl: string;
};

/**
 * Login via API real do svc-lancamentos (POST /api/auth/login), grava sessao no localStorage e abre o dashboard na UI.
 * Usa o servico de lancamentos diretamente para evitar variacao do proxy Next entre chamadas; a UI continua consumindo o mesmo backend via JWT.
 */
export async function loginAs(
  page: Page,
  urls: LoginHarnessUrls,
  email: string,
  password: string,
): Promise<void> {
  const ctx = await playwrightRequest.newContext();
  let body: {
    access_token: string;
    user: { id: string; nome: string; email: string; perfil: string; filial_id: string };
  };
  try {
    const res = await ctx.post(`${urls.lancamentosUrl}/api/auth/login`, {
      headers: { "Content-Type": "application/json" },
      data: JSON.stringify({ email, senha: password }),
    });
    if (!res.ok()) {
      throw new Error(`Login API HTTP ${res.status()}: ${await res.text()}`);
    }
    body = (await res.json()) as typeof body;
  } finally {
    await ctx.dispose();
  }
  const sessionUser = {
    id: body.user.id,
    nome: body.user.nome,
    email: body.user.email,
    perfil: body.user.perfil,
    filial_id: body.user.filial_id,
    access_token: body.access_token,
  };
  await page.goto(`${urls.uiUrl}/login`, { waitUntil: "domcontentloaded" });
  await page.evaluate(
    ([key, json]) => {
      window.localStorage.setItem(key, json);
    },
    ["teste-banco-c4.session", JSON.stringify(sessionUser)] as [string, string],
  );
  await page.goto(`${urls.uiUrl}/dashboard`, { waitUntil: "domcontentloaded" });
  await page.getByTestId("app-shell").waitFor({ state: "visible", timeout: 120_000 });
}

export async function evidenceScreenshot(page: Page, testInfo: TestInfo, name: string): Promise<void> {
  await page.screenshot({ path: testInfo.outputPath(`${name}.png`), fullPage: true });
}

/** Saldo exibido na coluna da tabela do dashboard para a filial (segunda celula da linha). */
export async function saldoTextoNaTabelaPorFilial(page: Page, filialId: string): Promise<string> {
  const row = page.locator("tr").filter({ has: page.getByTestId(`dashboard-row-${filialId}`) });
  const text = await row.locator("td").nth(1).innerText();
  return text.trim();
}

/** Replica o fluxo do smoke-ui: entrega o evento ao consolidado via API interna (processos separados, broker in-memory isolado). */
export async function forwardLancamentoToConsolidado(
  request: import("@playwright/test").APIRequestContext,
  consolidadoBaseUrl: string,
  lancamento: LancamentoJson,
): Promise<void> {
  const processResponse = await request.post(`${consolidadoBaseUrl}/api/internal/eventos/lancamentos`, {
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
  });
  if (!processResponse.ok()) {
    throw new Error(`Falha ao encaminhar evento ao consolidado: HTTP ${processResponse.status()}`);
  }
}

export async function registrarLancamentoViaUi(
  page: Page,
  request: import("@playwright/test").APIRequestContext,
  consolidadoBaseUrl: string,
  input: { tipoLabel: string; valor: string; descricao: string },
  options?: { filialId?: string },
): Promise<LancamentoJson> {
  await page.getByTestId("nav-lancamentos").click();
  await page.getByTestId("lancamento-data").fill(BUSINESS_DATE);
  if (options?.filialId) {
    await page.getByTestId("lancamento-filial").fill(options.filialId);
  }
  await page.getByTestId("lancamento-tipo").selectOption({ label: input.tipoLabel });
  await page.getByTestId("lancamento-valor").fill(input.valor);
  await page.getByTestId("lancamento-descricao").fill(input.descricao);

  const lancamentoResponsePromise = page.waitForResponse(
    (response) =>
      response.url().includes("/api/lancamentos") &&
      response.request().method() === "POST" &&
      response.status() === 201,
  );
  await page.getByTestId("lancamento-submit").click();
  const lancamentoResponse = await lancamentoResponsePromise;
  const lancamento = (await lancamentoResponse.json()) as LancamentoJson;
  await forwardLancamentoToConsolidado(request, consolidadoBaseUrl, lancamento);
  return lancamento;
}
