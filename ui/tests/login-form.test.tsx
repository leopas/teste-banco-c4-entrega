import React from "react";
import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { LoginForm } from "@/components/login-form";

const loginLocalMock = vi.fn();
const pushMock = vi.fn();

vi.mock("@/lib/mock-auth", () => ({
  loginLocal: (...args: unknown[]) => loginLocalMock(...args),
}));

vi.mock("next/navigation", () => ({
  useRouter: () => ({
    push: pushMock,
    replace: vi.fn(),
  }),
}));

describe("LoginForm", () => {
  beforeEach(() => {
    window.localStorage.clear();
    vi.restoreAllMocks();
    loginLocalMock.mockReset();
    pushMock.mockReset();
  });

  it("renderiza o formulario com data-testids essenciais", () => {
    render(<LoginForm />);

    expect(screen.getByTestId("login-form")).toBeInTheDocument();
    expect(screen.getByTestId("login-email")).toBeInTheDocument();
    expect(screen.getByTestId("login-password")).toBeInTheDocument();
    expect(screen.getByTestId("login-submit")).toBeInTheDocument();
  });

  it("valida campos obrigatorios", async () => {
    render(<LoginForm />);

    fireEvent.click(screen.getByTestId("login-submit"));

    expect(await screen.findByTestId("login-error")).toHaveTextContent("Preencha email e senha.");
  });

  it("faz login local e navega para a area autenticada", async () => {
    loginLocalMock.mockImplementation(async () => {
      window.localStorage.setItem(
        "teste-banco-c4.session",
        JSON.stringify({ email: "operador@local" }),
      );
      return { email: "operador@local" };
    });

    render(<LoginForm />);

    fireEvent.change(screen.getByTestId("login-email"), { target: { value: "operador@local" } });
    fireEvent.change(screen.getByTestId("login-password"), { target: { value: "operador123" } });
    fireEvent.click(screen.getByTestId("login-submit"));

    await waitFor(() => {
      expect(pushMock).toHaveBeenCalledWith("/dashboard");
    });
    expect(window.localStorage.getItem("teste-banco-c4.session")).toContain("operador@local");
  });
});
