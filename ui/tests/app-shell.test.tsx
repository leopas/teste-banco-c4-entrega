import React from "react";
import { render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { AppShell } from "@/components/app-shell";

vi.mock("next/link", () => ({
  default: ({ children, href, ...rest }: React.AnchorHTMLAttributes<HTMLAnchorElement>) => (
    <a href={href} {...rest}>
      {children}
    </a>
  ),
}));

describe("AppShell", () => {
  beforeEach(() => {
    window.localStorage.setItem(
      "teste-banco-c4.session",
      JSON.stringify({
        id: "operador-seed",
        nome: "Operador Seed",
        email: "operador@local",
        perfil: "OPERADOR",
      }),
    );
  });

  it("renderiza layout base com header, menu e conteudo", () => {
    render(
      <AppShell>
        <div data-testid="inner-content">Conteudo</div>
      </AppShell>,
    );

    expect(screen.getByTestId("app-shell")).toBeInTheDocument();
    expect(screen.getByTestId("app-shell-header")).toBeInTheDocument();
    expect(screen.getByTestId("app-shell-nav")).toBeInTheDocument();
    expect(screen.getByTestId("app-shell-content")).toBeInTheDocument();
    expect(screen.getByTestId("nav-dashboard")).toBeInTheDocument();
    expect(screen.getByTestId("nav-lancamentos")).toBeInTheDocument();
    expect(screen.getByTestId("nav-tipos")).toBeInTheDocument();
    expect(screen.getByTestId("inner-content")).toBeInTheDocument();
  });
});
