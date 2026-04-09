"use client";

import React from "react";
import { useEffect, useState } from "react";

import { createTipo, inativarTipo, listTipos, TipoLancamentoUi } from "@/lib/backend";

export function TiposScreen() {
  const [items, setItems] = useState<TipoLancamentoUi[]>([]);
  const [nome, setNome] = useState("");
  const [natureza, setNatureza] = useState<"DEBITO" | "CREDITO">("DEBITO");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  async function loadData() {
    setItems(await listTipos());
  }

  useEffect(() => {
    void loadData();
  }, []);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setMessage("");
    setError("");
    try {
      await createTipo({ nome, natureza, ativo: true });
      setNome("");
      setNatureza("DEBITO");
      setMessage("Tipo cadastrado com sucesso.");
      await loadData();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Falha ao cadastrar tipo.");
    }
  }

  return (
    <section style={{ display: "grid", gap: 16 }}>
      <form className="card" onSubmit={handleSubmit} data-testid="tipo-form" style={{ display: "grid", gap: 12 }}>
        <h1 style={{ margin: 0 }}>Catalogo de tipos</h1>
        <input data-testid="tipo-nome" value={nome} onChange={(e) => setNome(e.target.value)} placeholder="Nome do tipo" />
        <select data-testid="tipo-natureza" value={natureza} onChange={(e) => setNatureza(e.target.value as "DEBITO" | "CREDITO")}>
          <option value="DEBITO">DEBITO</option>
          <option value="CREDITO">CREDITO</option>
        </select>
        {message ? <div data-testid="tipo-success">{message}</div> : null}
        {error ? <div data-testid="tipo-error">{error}</div> : null}
        <button data-testid="tipo-submit" type="submit">
          Cadastrar tipo
        </button>
      </form>

      <section className="card">
        <h2>Tipos existentes</h2>
        <table data-testid="tipos-table">
          <thead>
            <tr>
              <th>Nome</th>
              <th>Natureza</th>
              <th>Status</th>
              <th>Acoes</th>
            </tr>
          </thead>
          <tbody>
            {items.map((item) => (
              <tr key={item.id}>
                <td>{item.nome}</td>
                <td>{item.natureza}</td>
                <td>{item.ativo ? "Ativo" : "Inativo"}</td>
                <td>
                  <button
                    type="button"
                    data-testid={`tipo-inativar-${item.id}`}
                    disabled={!item.ativo}
                    onClick={async () => {
                      await inativarTipo(item.id);
                      await loadData();
                    }}
                  >
                    Inativar
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </section>
  );
}
