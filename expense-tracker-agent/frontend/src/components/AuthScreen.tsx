import { useState } from "react";

import { login, signup } from "../api/queries";
import { Button } from "./ui/Button";
import { Card } from "./ui/Card";

const TOKEN_KEY = "expense-tracker-token";

export function AuthScreen({ onAuthenticated }: { onAuthenticated: () => void }) {
  const [mode, setMode] = useState<"login" | "signup">("login");
  const [form, setForm] = useState({ full_name: "", email: "", password: "", currency: "USD" });

  const submit = async () => {
    const response =
      mode === "login"
        ? await login({ email: form.email, password: form.password })
        : await signup(form);
    localStorage.setItem(TOKEN_KEY, response.access_token);
    onAuthenticated();
  };

  return (
    <div className="grid min-h-screen place-items-center px-4">
      <Card className="w-full max-w-md">
        <p className="text-sm uppercase tracking-[0.25em] text-slate-500">AI Expense SaaS</p>
        <h1 className="mt-3 font-display text-4xl">Welcome back</h1>
        <p className="mt-3 text-sm text-slate-500">Create an account first, then the app will persist your JWT locally for subsequent API calls.</p>
        <div className="mt-6 grid gap-3">
          {mode === "signup" && <input className="rounded-2xl border border-slate-200 px-4 py-3 dark:border-slate-700 dark:bg-slate-900" placeholder="Full name" value={form.full_name} onChange={(event) => setForm({ ...form, full_name: event.target.value })} />}
          <input className="rounded-2xl border border-slate-200 px-4 py-3 dark:border-slate-700 dark:bg-slate-900" placeholder="Email" value={form.email} onChange={(event) => setForm({ ...form, email: event.target.value })} />
          <input className="rounded-2xl border border-slate-200 px-4 py-3 dark:border-slate-700 dark:bg-slate-900" type="password" placeholder="Password" value={form.password} onChange={(event) => setForm({ ...form, password: event.target.value })} />
          {mode === "signup" && <input className="rounded-2xl border border-slate-200 px-4 py-3 dark:border-slate-700 dark:bg-slate-900" placeholder="Currency" value={form.currency} onChange={(event) => setForm({ ...form, currency: event.target.value })} />}
          <Button onClick={submit}>{mode === "login" ? "Sign In" : "Create Account"}</Button>
          <Button variant="secondary" onClick={() => setMode(mode === "login" ? "signup" : "login")}>
            {mode === "login" ? "Need an account?" : "Already have an account?"}
          </Button>
        </div>
      </Card>
    </div>
  );
}
