"use client";

import React from "react";
import { ReactNode, useEffect, useState } from "react";
import { useRouter } from "next/navigation";

import { getSession, SessionUser } from "@/lib/mock-auth";

export function AuthGuard({ children }: { children: ReactNode }) {
  const router = useRouter();
  const [session, setSession] = useState<SessionUser | null | undefined>(undefined);

  useEffect(() => {
    const current = getSession();
    setSession(current);
    if (!current) {
      router.replace("/login");
    }
  }, [router]);

  if (session === undefined) {
    return <div data-testid="auth-guard-loading">Carregando sessao...</div>;
  }

  if (!session) {
    return <div data-testid="auth-guard-redirecting">Redirecionando...</div>;
  }

  return <>{children}</>;
}
