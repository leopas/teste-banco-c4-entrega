import { Suspense } from "react";

import { LoginForm } from "@/components/login-form";

export const dynamic = "force-dynamic";

export default function LoginPage() {
  return (
    <main
      className="page"
      data-testid="login-page"
      style={{ display: "grid", placeItems: "center", padding: 24 }}
    >
      <Suspense fallback={<p style={{ padding: 16 }}>Carregando...</p>}>
        <LoginForm />
      </Suspense>
    </main>
  );
}
