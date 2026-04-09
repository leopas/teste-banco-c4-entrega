import { apiPost } from "./http";

export type SessionUser = {
  id: string;
  nome: string;
  email: string;
  perfil: "OPERADOR" | "SUPERVISOR" | "DONO";
  filial_id?: string;
  access_token?: string;
};

const SESSION_KEY = "teste-banco-c4.session";

type LoginResponse = {
  access_token: string;
  token_type: string;
  expires_in: number;
  user: {
    id: string;
    nome: string;
    email: string;
    perfil: "OPERADOR" | "SUPERVISOR" | "DONO";
    filial_id: string;
  };
};

export async function loginLocal(email: string, senha: string): Promise<SessionUser> {
  const payload = await apiPost<LoginResponse>("/api/auth/login", { email, senha });
  const sessionUser: SessionUser = {
    id: payload.user.id,
    nome: payload.user.nome,
    email: payload.user.email,
    perfil: payload.user.perfil,
    filial_id: payload.user.filial_id,
    access_token: payload.access_token,
  };
  window.localStorage.setItem(SESSION_KEY, JSON.stringify(sessionUser));
  return sessionUser;
}

export function getSession(): SessionUser | null {
  if (typeof window === "undefined") {
    return null;
  }
  const raw = window.localStorage.getItem(SESSION_KEY);
  if (!raw) {
    return null;
  }
  return JSON.parse(raw) as SessionUser;
}

export function clearSession(): void {
  if (typeof window !== "undefined") {
    window.localStorage.removeItem(SESSION_KEY);
  }
}

export function getAccessToken(): string | null {
  return getSession()?.access_token ?? null;
}
