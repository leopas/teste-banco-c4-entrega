import { LoginForm } from "@/components/login-form";

export default function LoginPage() {
  return (
    <main
      className="page"
      data-testid="login-page"
      style={{ display: "grid", placeItems: "center", padding: 24 }}
    >
      <LoginForm />
    </main>
  );
}
