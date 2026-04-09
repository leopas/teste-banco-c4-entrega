import React from "react";
import { render, screen, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { AuthGuard } from "@/components/auth-guard";

const replaceMock = vi.fn();
const routerMock = {
  push: vi.fn(),
  replace: replaceMock,
};

vi.mock("next/navigation", () => ({
  useRouter: () => routerMock,
}));

describe("AuthGuard", () => {
  beforeEach(() => {
    window.localStorage.clear();
    vi.restoreAllMocks();
    replaceMock.mockReset();
  });

  it("redireciona usuario nao autenticado", async () => {
    render(
      <AuthGuard>
        <div>Conteudo protegido</div>
      </AuthGuard>,
    );

    await waitFor(() => {
      expect(replaceMock).toHaveBeenCalledWith("/login");
    });
    expect(screen.getByTestId("auth-guard-redirecting")).toBeInTheDocument();
  });

  it("renderiza conteudo quando ha sessao", async () => {
    window.localStorage.setItem(
      "teste-banco-c4.session",
      JSON.stringify({
        id: "dono-seed",
        nome: "Dono Seed",
        email: "dono@local",
        perfil: "DONO",
      }),
    );

    render(
      <AuthGuard>
        <div data-testid="protected-content">Conteudo protegido</div>
      </AuthGuard>,
    );

    expect(await screen.findByTestId("protected-content")).toBeInTheDocument();
  });
});
