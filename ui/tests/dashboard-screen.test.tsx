import React from "react";
import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { DashboardScreen } from "@/components/dashboard-screen";

const getDashboardResumoMock = vi.fn();
const getDashboardResumoPorFilialMock = vi.fn();

vi.mock("@/lib/backend", () => ({
  getDashboardResumo: (...args: unknown[]) => getDashboardResumoMock(...args),
  getDashboardResumoPorFilial: (...args: unknown[]) => getDashboardResumoPorFilialMock(...args),
}));

describe("DashboardScreen", () => {
  beforeEach(() => {
    window.localStorage.clear();
    window.localStorage.setItem(
      "teste-banco-c4.session",
      JSON.stringify({
        id: "dono-seed",
        nome: "Dono Seed",
        email: "dono@local",
        perfil: "DONO",
      }),
    );
    getDashboardResumoMock.mockReset();
    getDashboardResumoPorFilialMock.mockReset();
    getDashboardResumoMock.mockResolvedValue({
      total_creditos: 100,
      total_debitos: 40,
      saldo: 60,
      por_filial: [
        {
          filial_id: "filial-centro",
          total_creditos: 0,
          total_debitos: 40,
          saldo: -40,
          quantidade_lancamentos: 1,
        },
        {
          filial_id: "filial-matriz",
          total_creditos: 100,
          total_debitos: 0,
          saldo: 100,
          quantidade_lancamentos: 1,
        },
      ],
    });
  });

  it("renderiza cards de totais", async () => {
    render(<DashboardScreen />);

    expect(await screen.findByTestId("dashboard-card-creditos")).toHaveTextContent("100.00");
    expect(screen.getByTestId("dashboard-card-debitos")).toHaveTextContent("40.00");
    expect(screen.getByTestId("dashboard-card-saldo")).toHaveTextContent("60.00");
  });

  it("renderiza tabela por filial", async () => {
    render(<DashboardScreen />);

    expect(await screen.findByTestId("dashboard-table")).toHaveTextContent("filial-matriz");
    expect(screen.getByTestId("dashboard-table")).toHaveTextContent("filial-centro");
  });

  it("troca o drilldown ao selecionar filial", async () => {
    render(<DashboardScreen />);

    await screen.findByTestId("dashboard-row-filial-centro");
    fireEvent.click(screen.getByTestId("dashboard-row-filial-centro"));

    expect(screen.getByTestId("dashboard-drilldown")).toHaveTextContent("filial-centro");
    expect(screen.getByTestId("dashboard-drilldown")).toHaveTextContent("-40.00");
  });

  it("mostra estado sem dados", async () => {
    getDashboardResumoMock.mockResolvedValueOnce({
      total_creditos: 100,
      total_debitos: 40,
      saldo: 60,
      por_filial: [
        {
          filial_id: "filial-centro",
          total_creditos: 0,
          total_debitos: 40,
          saldo: -40,
          quantidade_lancamentos: 1,
        },
      ],
    });
    getDashboardResumoMock.mockResolvedValueOnce({
      total_creditos: 0,
      total_debitos: 0,
      saldo: 0,
      por_filial: [],
    });
    render(<DashboardScreen />);

    fireEvent.change(screen.getByTestId("dashboard-date"), { target: { value: "2026-04-10" } });
    fireEvent.click(screen.getByTestId("dashboard-refresh"));

    expect(await screen.findByTestId("dashboard-empty")).toBeInTheDocument();
  });

  it("permite refresh manual", async () => {
    render(<DashboardScreen />);

    fireEvent.click(await screen.findByTestId("dashboard-refresh"));

    await waitFor(() => {
      expect(screen.getByTestId("dashboard-table")).toHaveTextContent("filial-matriz");
    });
  });

  it("supervisor usa consolidado apenas da propria filial", async () => {
    window.localStorage.setItem(
      "teste-banco-c4.session",
      JSON.stringify({
        id: "supervisor-seed",
        nome: "Supervisor Seed",
        email: "supervisor@local",
        perfil: "SUPERVISOR",
        filial_id: "filial-centro",
      }),
    );
    getDashboardResumoPorFilialMock.mockResolvedValue({
      total_creditos: 10,
      total_debitos: 5,
      saldo: 5,
      por_filial: [
        {
          filial_id: "filial-centro",
          total_creditos: 10,
          total_debitos: 5,
          saldo: 5,
          quantidade_lancamentos: 2,
        },
      ],
    });

    render(<DashboardScreen />);

    await waitFor(() => {
      expect(getDashboardResumoPorFilialMock).toHaveBeenCalledWith("2026-04-09", "filial-centro");
    });
    expect(getDashboardResumoMock).not.toHaveBeenCalled();
    expect(await screen.findByTestId("dashboard-card-saldo")).toHaveTextContent("5.00");
    expect(screen.getByTestId("dashboard-table")).toHaveTextContent("filial-centro");
    expect(screen.getByTestId("dashboard-table")).not.toHaveTextContent("filial-norte");
  });
});
