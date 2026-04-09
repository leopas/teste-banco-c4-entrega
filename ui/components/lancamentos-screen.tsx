"use client";

import React from "react";
import { useEffect, useState } from "react";

import { createLancamento, LancamentoUi, listLancamentos, listTipos, TipoLancamentoUi } from "@/lib/backend";
import { getSession } from "@/lib/mock-auth";

export function LancamentosScreen() {
  const session = getSession();
  const [tipos, setTipos] = useState<TipoLancamentoUi[]>([]);
  const [items, setItems] = useState<LancamentoUi[]>([]);
  const [businessDate, setBusinessDate] = useState("2026-04-09");
  const [tipoId, setTipoId] = useState("");
  const [valor, setValor] = useState("");
  const [descricao, setDescricao] = useState("");
  const [filialId, setFilialId] = useState("filial-centro");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  async function loadData() {
    const [tiposData, lancamentosData] = await Promise.all([listTipos(), listLancamentos()]);
    setTipos(tiposData.filter((item) => item.ativo));
    setItems(lancamentosData);
    if (!tipoId && tiposData.filter((item) => item.ativo).length > 0) {
      setTipoId(tiposData.filter((item) => item.ativo)[0].id);
    }
  }

  useEffect(() => {
    void loadData();
  }, []);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setMessage("");
    setError("");
    try {
      await createLancamento({
        business_date: businessDate,
        tipo_lancamento_id: tipoId,
        valor,
        descricao,
        filial_id: filialId,
      });
      setMessage("Lancamento salvo com sucesso.");
      setValor("");
      setDescricao("");
      await loadData();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Falha ao salvar.");
    }
  }

  return (
    <section style={{ display: "grid", gap: 16 }}>
      <form className="card" onSubmit={handleSubmit} data-testid="lancamento-form" style={{ display: "grid", gap: 12 }}>
        <h1 style={{ margin: 0 }}>Lancamentos</h1>
        <input data-testid="lancamento-data" value={businessDate} onChange={(e) => setBusinessDate(e.target.value)} />
        <select data-testid="lancamento-tipo" value={tipoId} onChange={(e) => setTipoId(e.target.value)}>
          {tipos.map((item) => (
            <option key={item.id} value={item.id}>
              {item.nome}
            </option>
          ))}
        </select>
        <input data-testid="lancamento-valor" value={valor} onChange={(e) => setValor(e.target.value)} placeholder="150.00" />
        <input data-testid="lancamento-descricao" value={descricao} onChange={(e) => setDescricao(e.target.value)} placeholder="Descricao" />
        <input
          data-testid="lancamento-filial"
          value={filialId}
          onChange={(e) => setFilialId(e.target.value)}
          disabled={session?.perfil !== "DONO"}
        />
        {message ? <div data-testid="lancamento-success">{message}</div> : null}
        {error ? <div data-testid="lancamento-error">{error}</div> : null}
        <button data-testid="lancamento-submit" type="submit">
          Salvar
        </button>
      </form>

      <section className="card">
        <h2>Ultimos lancamentos</h2>
        <table data-testid="lancamentos-table">
          <thead>
            <tr>
              <th>Descricao</th>
              <th>Valor</th>
              <th>Filial</th>
            </tr>
          </thead>
          <tbody>
            {items.map((item) => (
              <tr key={item.id}>
                <td>{item.descricao}</td>
                <td>{item.valor}</td>
                <td>{item.filial_id}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </section>
  );
}
