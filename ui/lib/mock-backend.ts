import { getSession } from "./mock-auth";

export type TipoLancamentoUi = {
  id: string;
  nome: string;
  natureza: "DEBITO" | "CREDITO";
  ativo: boolean;
};

export type LancamentoUi = {
  id: string;
  business_date: string;
  tipo_lancamento_id: string;
  valor: string;
  descricao: string;
  filial_id: string;
  usuario_id: string;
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

const TIPOS_KEY = "teste-banco-c4.tipos";
const LANCAMENTOS_KEY = "teste-banco-c4.lancamentos";

const defaultTipos: TipoLancamentoUi[] = [
  { id: "tipo-credito-venda", nome: "Venda", natureza: "CREDITO", ativo: true },
  { id: "tipo-debito-fornecedor", nome: "Fornecedor", natureza: "DEBITO", ativo: true },
];

function generateId(prefix: string): string {
  if (typeof crypto !== "undefined" && typeof crypto.randomUUID === "function") {
    return `${prefix}-${crypto.randomUUID()}`;
  }
  return `${prefix}-${Math.random().toString(16).slice(2)}`;
}

function readStorage<T>(key: string, fallback: T): T {
  const raw = window.localStorage.getItem(key);
  if (!raw) {
    window.localStorage.setItem(key, JSON.stringify(fallback));
    return fallback;
  }
  return JSON.parse(raw) as T;
}

function writeStorage<T>(key: string, value: T): void {
  window.localStorage.setItem(key, JSON.stringify(value));
}

export async function listTipos(): Promise<TipoLancamentoUi[]> {
  return readStorage(TIPOS_KEY, defaultTipos);
}

export async function createTipo(input: Omit<TipoLancamentoUi, "id">): Promise<TipoLancamentoUi> {
  if (!input.nome) {
    throw new Error("Nome do tipo e obrigatorio.");
  }
  const current = readStorage(TIPOS_KEY, defaultTipos);
  const next = {
    id: generateId("tipo"),
    ...input,
  };
  writeStorage(TIPOS_KEY, [next, ...current]);
  return next;
}

export async function inativarTipo(id: string): Promise<void> {
  const current = readStorage(TIPOS_KEY, defaultTipos);
  writeStorage(
    TIPOS_KEY,
    current.map((item) => (item.id === id ? { ...item, ativo: false } : item)),
  );
}

export async function listLancamentos(): Promise<LancamentoUi[]> {
  return readStorage(LANCAMENTOS_KEY, []);
}

export async function createLancamento(input: Omit<LancamentoUi, "id" | "usuario_id">): Promise<LancamentoUi> {
  if (!input.business_date || !input.tipo_lancamento_id || !input.valor) {
    throw new Error("Preencha data, tipo e valor.");
  }
  const session = getSession();
  if (!session) {
    throw new Error("Sessao invalida.");
  }
  const current = readStorage<LancamentoUi[]>(LANCAMENTOS_KEY, []);
  const next: LancamentoUi = {
    id: generateId("lanc"),
    usuario_id: session.id,
    ...input,
  };
  writeStorage(LANCAMENTOS_KEY, [next, ...current]);
  return next;
}

export function resetMockBackend(): void {
  window.localStorage.removeItem(TIPOS_KEY);
  window.localStorage.removeItem(LANCAMENTOS_KEY);
}

export async function getDashboardResumo(businessDate: string): Promise<DashboardResumo> {
  const [tipos, lancamentos] = await Promise.all([listTipos(), listLancamentos()]);
  const tipoNatureza = new Map(tipos.map((item) => [item.id, item.natureza]));
  const rows = new Map<string, DashboardFilialRow>();
  let totalCreditos = 0;
  let totalDebitos = 0;

  for (const item of lancamentos.filter((entry) => entry.business_date === businessDate)) {
    const natureza = tipoNatureza.get(item.tipo_lancamento_id) ?? "CREDITO";
    const valor = Number(item.valor);
    const current = rows.get(item.filial_id) ?? {
      filial_id: item.filial_id,
      total_creditos: 0,
      total_debitos: 0,
      saldo: 0,
      quantidade_lancamentos: 0,
    };

    if (natureza === "CREDITO") {
      current.total_creditos += valor;
      current.saldo += valor;
      totalCreditos += valor;
    } else {
      current.total_debitos += valor;
      current.saldo -= valor;
      totalDebitos += valor;
    }
    current.quantidade_lancamentos += 1;
    rows.set(item.filial_id, current);
  }

  return {
    total_creditos: totalCreditos,
    total_debitos: totalDebitos,
    saldo: totalCreditos - totalDebitos,
    por_filial: Array.from(rows.values()).sort((a, b) => a.filial_id.localeCompare(b.filial_id)),
  };
}
