"use client";

import React from "react";
import { useEffect, useState } from "react";

import { DashboardFilialRow, getDashboardResumo, getDashboardResumoPorFilial } from "@/lib/backend";
import { getSession } from "@/lib/mock-auth";

export function DashboardScreen() {
  const [businessDate, setBusinessDate] = useState("2026-04-09");
  const [rows, setRows] = useState<DashboardFilialRow[]>([]);
  const [selected, setSelected] = useState<DashboardFilialRow | null>(null);
  const [totals, setTotals] = useState({ total_creditos: 0, total_debitos: 0, saldo: 0 });
  const [error, setError] = useState("");

  async function refresh() {
    try {
      setError("");
      const session = getSession();
      const isDono = session?.perfil === "DONO";
      const filialId = session?.filial_id;
      if (!isDono && !filialId) {
        setError("Filial nao definida na sessao.");
        return;
      }
      const resumo = isDono
        ? await getDashboardResumo(businessDate)
        : await getDashboardResumoPorFilial(businessDate, filialId);
      setRows(resumo.por_filial);
      setTotals({
        total_creditos: resumo.total_creditos,
        total_debitos: resumo.total_debitos,
        saldo: resumo.saldo,
      });
      setSelected(resumo.por_filial[0] ?? null);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Falha ao carregar dashboard.");
    }
  }

  useEffect(() => {
    void refresh();
  }, []);

  return (
    <section style={{ display: "grid", gap: 16 }}>
      <div style={{ display: "flex", gap: 12, alignItems: "center" }}>
        <input data-testid="dashboard-date" value={businessDate} onChange={(e) => setBusinessDate(e.target.value)} />
        <button data-testid="dashboard-refresh" type="button" onClick={() => void refresh()}>
          Refresh
        </button>
      </div>
      {error ? <div data-testid="dashboard-error">{error}</div> : null}
      <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 12 }}>
        <div className="card" data-testid="dashboard-card-creditos">
          Creditos: {totals.total_creditos.toFixed(2)}
        </div>
        <div className="card" data-testid="dashboard-card-debitos">
          Debitos: {totals.total_debitos.toFixed(2)}
        </div>
        <div className="card" data-testid="dashboard-card-saldo">
          Saldo: {totals.saldo.toFixed(2)}
        </div>
      </div>
      <section className="card">
        <table data-testid="dashboard-table">
          <thead>
            <tr>
              <th>Filial</th>
              <th>Saldo</th>
              <th>Qtd</th>
            </tr>
          </thead>
          <tbody>
            {rows.length === 0 ? (
              <tr>
                <td colSpan={3} data-testid="dashboard-empty">
                  Sem dados para a data selecionada.
                </td>
              </tr>
            ) : (
              rows.map((row) => (
                <tr key={row.filial_id}>
                  <td>
                    <button
                      type="button"
                      data-testid={`dashboard-row-${row.filial_id}`}
                      onClick={() => setSelected(row)}
                    >
                      {row.filial_id}
                    </button>
                  </td>
                  <td>{row.saldo.toFixed(2)}</td>
                  <td>{row.quantidade_lancamentos}</td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </section>
      <section className="card" data-testid="dashboard-drilldown">
        {selected ? (
          <>
            <h2>{selected.filial_id}</h2>
            <p>Creditos: {selected.total_creditos.toFixed(2)}</p>
            <p>Debitos: {selected.total_debitos.toFixed(2)}</p>
            <p>Saldo: {selected.saldo.toFixed(2)}</p>
          </>
        ) : (
          <p>Selecione uma filial para o drilldown.</p>
        )}
      </section>
    </section>
  );
}
