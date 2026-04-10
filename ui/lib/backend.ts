import { apiGet, apiPatch, apiPost } from "./http";
import { getAccessToken } from "./mock-auth";

export type TipoLancamentoUi = {
  id: string;
  nome: string;
  natureza: "DEBITO" | "CREDITO";
  ativo: boolean;
  created_at?: string;
};

export type LancamentoUi = {
  id: string;
  business_date: string;
  tipo_lancamento_id: string;
  natureza?: "DEBITO" | "CREDITO";
  valor: string;
  descricao: string;
  filial_id: string;
  usuario_id: string;
  created_at?: string;
};

export type DashboardFilialRow = {
  filial_id: string;
  total_creditos: number;
  total_debitos: number;
  saldo: number;
  quantidade_lancamentos: number;
};

export type DashboardResumo = {
  total_creditos: number;
  total_debitos: number;
  saldo: number;
  por_filial: DashboardFilialRow[];
};

function requireToken(): string {
  const token = getAccessToken();
  if (!token) {
    throw new Error("Sessao invalida.");
  }
  return token;
}

export async function listTipos(): Promise<TipoLancamentoUi[]> {
  return apiGet<TipoLancamentoUi[]>("/api/tipos-lancamento", { token: requireToken() });
}

export async function createTipo(input: Omit<TipoLancamentoUi, "id">): Promise<TipoLancamentoUi> {
  return apiPost<TipoLancamentoUi>("/api/tipos-lancamento", input, { token: requireToken() });
}

export async function inativarTipo(id: string): Promise<void> {
  await apiPatch(`/api/tipos-lancamento/${id}`, { ativo: false }, { token: requireToken() });
}

export async function listLancamentos(): Promise<LancamentoUi[]> {
  return apiGet<LancamentoUi[]>("/api/lancamentos", { token: requireToken() });
}

export async function createLancamento(
  input: Omit<LancamentoUi, "id" | "usuario_id">,
): Promise<LancamentoUi> {
  return apiPost<LancamentoUi>("/api/lancamentos", input, { token: requireToken() });
}

export async function getDashboardResumo(businessDate: string): Promise<DashboardResumo> {
  const geral = await apiGet<{
    total_creditos: string;
    total_debitos: string;
    saldo: string;
  }>(`/api/consolidado?business_date=${businessDate}`);

  const porFilial = await apiGet<
    Array<{
      filial_id: string;
      total_creditos: string;
      total_debitos: string;
      saldo: string;
      quantidade_lancamentos: number;
    }>
  >(`/api/consolidado/filiais?business_date=${businessDate}`);

  return {
    total_creditos: Number(geral.total_creditos),
    total_debitos: Number(geral.total_debitos),
    saldo: Number(geral.saldo),
    por_filial: porFilial.map((item) => ({
      filial_id: item.filial_id,
      total_creditos: Number(item.total_creditos),
      total_debitos: Number(item.total_debitos),
      saldo: Number(item.saldo),
      quantidade_lancamentos: item.quantidade_lancamentos,
    })),
  };
}

/** Visao do consolidado restrita a uma filial (OPERADOR / SUPERVISOR). */
export async function getDashboardResumoPorFilial(
  businessDate: string,
  filialId: string,
): Promise<DashboardResumo> {
  const item = await apiGet<{
    filial_id: string | null;
    total_creditos: string;
    total_debitos: string;
    saldo: string;
    quantidade_lancamentos: number;
  }>(`/api/consolidado/filiais/${encodeURIComponent(filialId)}?business_date=${businessDate}`);

  const fid = item.filial_id ?? filialId;
  const row: DashboardFilialRow = {
    filial_id: fid,
    total_creditos: Number(item.total_creditos),
    total_debitos: Number(item.total_debitos),
    saldo: Number(item.saldo),
    quantidade_lancamentos: item.quantidade_lancamentos,
  };

  return {
    total_creditos: row.total_creditos,
    total_debitos: row.total_debitos,
    saldo: row.saldo,
    por_filial: [row],
  };
}
