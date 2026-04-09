"use client";

import React from "react";
import Link from "next/link";
import { ReactNode } from "react";

import { clearSession, getSession } from "@/lib/mock-auth";

export function AppShell({ children }: { children: ReactNode }) {
  const session = getSession();

  return (
    <div className="page" data-testid="app-shell">
      <header
        data-testid="app-shell-header"
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          padding: "16px 24px",
          background: "#111827",
          color: "#ffffff",
        }}
      >
        <strong>teste-banco-c4</strong>
        <div data-testid="app-shell-user">{session?.nome ?? "Sessao local"}</div>
      </header>
      <div style={{ display: "grid", gridTemplateColumns: "220px 1fr", minHeight: "calc(100vh - 64px)" }}>
        <nav
          data-testid="app-shell-nav"
          style={{ background: "#ffffff", borderRight: "1px solid #d1d5db", padding: 16 }}
        >
          <ul style={{ listStyle: "none", padding: 0, margin: 0, display: "grid", gap: 12 }}>
            <li>
              <Link href="/dashboard" data-testid="nav-dashboard">
                Dashboard
              </Link>
            </li>
            <li>
              <Link href="/lancamentos" data-testid="nav-lancamentos">
                Lancamentos
              </Link>
            </li>
            <li>
              <Link href="/tipos" data-testid="nav-tipos">
                Tipos
              </Link>
            </li>
            <li>
              <button
                type="button"
                data-testid="nav-logout"
                onClick={() => {
                  clearSession();
                  window.location.assign("/login");
                }}
              >
                Sair
              </button>
            </li>
          </ul>
        </nav>
        <main data-testid="app-shell-content" style={{ padding: 24 }}>
          {children}
        </main>
      </div>
    </div>
  );
}
