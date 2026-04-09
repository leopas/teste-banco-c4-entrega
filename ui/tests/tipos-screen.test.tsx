import React from "react";
import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { TiposScreen } from "@/components/tipos-screen";

const createTipoMock = vi.fn();
const inativarTipoMock = vi.fn();
const listTiposMock = vi.fn();

vi.mock("@/lib/backend", () => ({
  createTipo: (...args: unknown[]) => createTipoMock(...args),
  inativarTipo: (...args: unknown[]) => inativarTipoMock(...args),
  listTipos: (...args: unknown[]) => listTiposMock(...args),
}));

describe("TiposScreen", () => {
  beforeEach(() => {
    window.localStorage.clear();
    createTipoMock.mockReset();
    inativarTipoMock.mockReset();
    listTiposMock.mockReset();
    listTiposMock.mockResolvedValue([
      { id: "tipo-credito-venda", nome: "Venda", natureza: "CREDITO", ativo: true },
      { id: "tipo-debito-fornecedor", nome: "Fornecedor", natureza: "DEBITO", ativo: true },
    ]);
  });

  it("cadastra um tipo valido", async () => {
    createTipoMock.mockResolvedValue({
      id: "tipo-frete",
      nome: "Frete",
      natureza: "DEBITO",
      ativo: true,
    });
    render(<TiposScreen />);

    await screen.findByTestId("tipo-form");
    fireEvent.change(screen.getByTestId("tipo-nome"), { target: { value: "Frete" } });
    fireEvent.change(screen.getByTestId("tipo-natureza"), { target: { value: "DEBITO" } });
    fireEvent.click(screen.getByTestId("tipo-submit"));

    expect(await screen.findByTestId("tipo-success")).toHaveTextContent(
      "Tipo cadastrado com sucesso.",
    );
  });

  it("inativa um tipo existente", async () => {
    inativarTipoMock.mockResolvedValue(undefined);
    listTiposMock
      .mockResolvedValueOnce([
        { id: "tipo-credito-venda", nome: "Venda", natureza: "CREDITO", ativo: true },
      ])
      .mockResolvedValueOnce([
        { id: "tipo-credito-venda", nome: "Venda", natureza: "CREDITO", ativo: false },
      ]);
    render(<TiposScreen />);

    const button = await screen.findByTestId("tipo-inativar-tipo-credito-venda");
    fireEvent.click(button);

    await waitFor(() => {
      expect(screen.getByTestId("tipos-table")).toHaveTextContent("Inativo");
    });
  });
});
