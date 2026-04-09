"use client";

import React from "react";
import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";

import { loginLocal } from "@/lib/mock-auth";

export function LoginForm() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [senha, setSenha] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    if (!email || !senha) {
      setError("Preencha email e senha.");
      return;
    }
    setLoading(true);
    try {
      await loginLocal(email, senha);
      router.push("/dashboard");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Falha ao autenticar.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <form className="card" onSubmit={handleSubmit} data-testid="login-form" style={{ width: 360, display: "grid", gap: 12 }}>
      <h1 style={{ margin: 0 }}>Entrar</h1>
      <label>
        Email
        <input
          data-testid="login-email"
          value={email}
          onChange={(event) => setEmail(event.target.value)}
          placeholder="operador@local"
        />
      </label>
      <label>
        Senha
        <input
          data-testid="login-password"
          value={senha}
          onChange={(event) => setSenha(event.target.value)}
          type="password"
          placeholder="operador123"
        />
      </label>
      {error ? (
        <div data-testid="login-error" style={{ color: "#b91c1c" }}>
          {error}
        </div>
      ) : null}
      <button data-testid="login-submit" type="submit" disabled={loading}>
        {loading ? "Entrando..." : "Entrar"}
      </button>
    </form>
  );
}
