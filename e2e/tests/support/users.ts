/** Credenciais alinhadas ao seed de `svc-lancamentos` (in_memory). */
export const USERS = {
  operadorCentro: { email: "operador@local", password: "operador123" },
  operadorNorte: { email: "operadornorte@local", password: "operador123" },
  supervisorCentro: { email: "supervisor@local", password: "supervisor123" },
  supervisorNorte: { email: "supervisornorte@local", password: "supervisor123" },
  dono: { email: "dono@local", password: "dono123" },
} as const;

export const BUSINESS_DATE = "2026-04-09";

/** Labels dos tipos seed (nome exibido no select). */
export const TIPO_CREDITO_LABEL = "Venda";
export const TIPO_DEBITO_LABEL = "Fornecedor";
