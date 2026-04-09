import React from "react";
import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { LancamentosScreen } from "@/components/lancamentos-screen";

const createLancamentoMock = vi.fn();
const listLancamentosMock = vi.fn();
const listTiposMock = vi.fn();

vi.mock("@/lib/backend", () => ({
  createLancamento: (...args: unknown[]) => createLancamentoMock(...args),
  listLancamentos: (...args: unknown[]) => listLancamentosMock(...args),
  listTipos: (...args: unknown[]) => listTiposMock(...args),
}));

describe("LancamentosScreen", () => {
  beforeEach(() => {
    window.localStorage.clear();
    window.localStorage.setItem(
      "teste-banco-c4.session",
      JSON.stringify({
        id: "operador-seed",
        nome: "Operador Seed",
        email: "operador@local",
        perfil: "OPERADOR",
      }),
    );
    createLancamentoMock.mockReset();
    listLancamentosMock.mockReset();
    listTiposMock.mockReset();
    listTiposMock.mockResolvedValue([
      { id: "tipo-credito-venda", nome: "Venda", natureza: "CREDITO", ativo: true },
    ]);
    listLancamentosMock.mockResolvedValue([]);
  });

  it("submete um lancamento valido", async () => {
    createLancamentoMock.mockResolvedValue({
      id: "lanc-1",
      business_date: "2026-04-09",
      tipo_lancamento_id: "tipo-credito-venda",
      valor: "50.00",
      descricao: "Venda teste",
      filial_id: "filial-centro",
      usuario_id: "operador-seed",
    });

    render(<LancamentosScreen />);

    await screen.findByTestId("lancamento-form");
    fireEvent.change(screen.getByTestId("lancamento-valor"), { target: { value: "50.00" } });
    fireEvent.change(screen.getByTestId("lancamento-descricao"), { target: { value: "Venda teste" } });
    fireEvent.click(screen.getByTestId("lancamento-submit"));

    expect(await screen.findByTestId("lancamento-success")).toHaveTextContent(
      "Lancamento salvo com sucesso.",
    );
  });

  it("mostra erro para payload invalido", async () => {
    createLancamentoMock.mockRejectedValue(new Error("Preencha data, tipo e valor."));
    render(<LancamentosScreen />);

    await screen.findByTestId("lancamento-form");
    fireEvent.click(screen.getByTestId("lancamento-submit"));

    expect(await screen.findByTestId("lancamento-error")).toHaveTextContent(
      "Preencha data, tipo e valor.",
    );
  });

  it("renderiza a listagem basica", async () => {
    createLancamentoMock.mockResolvedValue({
      id: "lanc-2",
      business_date: "2026-04-09",
      tipo_lancamento_id: "tipo-credito-venda",
      valor: "70.00",
      descricao: "Venda listada",
      filial_id: "filial-centro",
      usuario_id: "operador-seed",
    });
    listLancamentosMock
      .mockResolvedValueOnce([])
      .mockResolvedValueOnce([
        {
          id: "lanc-2",
          business_date: "2026-04-09",
          tipo_lancamento_id: "tipo-credito-venda",
          valor: "70.00",
          descricao: "Venda listada",
          filial_id: "filial-centro",
          usuario_id: "operador-seed",
        },
      ]);

    render(<LancamentosScreen />);

    await screen.findByTestId("lancamento-form");
    fireEvent.change(screen.getByTestId("lancamento-valor"), { target: { value: "70.00" } });
    fireEvent.change(screen.getByTestId("lancamento-descricao"), { target: { value: "Venda listada" } });
    fireEvent.click(screen.getByTestId("lancamento-submit"));

    await waitFor(() => {
      expect(screen.getByTestId("lancamentos-table")).toHaveTextContent("Venda listada");
    });
  });
});
