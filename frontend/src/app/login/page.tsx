"use client";
import { FormEvent, useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { SiteHeader } from "@/components/site-header";
import { loginUser, saveAccessToken } from "@/lib/api";
export default function LoginPage() {
  const router = useRouter(); const [email, setEmail] = useState(""); const [password, setPassword] = useState("");
  const [error, setError] = useState(""); const [submitting, setSubmitting] = useState(false); const [registered, setRegistered] = useState(false);
  useEffect(() => { setRegistered(new URLSearchParams(window.location.search).get("cadastro") === "sucesso"); }, []);
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setSubmitting(true); setError("");
    try { const result = await loginUser(email, password); saveAccessToken(result.access_token); router.push("/perfil"); }
    catch (cause) { setError(cause instanceof Error ? cause.message : "Não foi possível entrar."); }
    finally { setSubmitting(false); }
  }
  return <div className="site-shell min-h-screen"><SiteHeader /><main className="content-page auth-page"><section className="form-card">
    <div className="section-label">Bem-vindo de volta</div><h1>Entre na sua conta.</h1><p>Acesse seu perfil de aprendizagem.</p>
    {registered && <p className="form-success" role="status">Conta criada. Entre com seu e-mail e senha.</p>}<form className="stacked-form" onSubmit={submit}><label>E-mail<input type="email" autoComplete="email" required value={email} onChange={(event) => setEmail(event.target.value)} /></label>
      <label>Senha<input type="password" autoComplete="current-password" required minLength={8} value={password} onChange={(event) => setPassword(event.target.value)} /></label>
      {error && <p className="form-error" role="alert">{error}</p>}<button className="primary-button" type="submit" disabled={submitting}>{submitting ? "Entrando…" : "Entrar"}</button>
    </form><p className="form-switch">Ainda não tem conta? <Link href="/cadastro">Criar conta</Link></p>
  </section></main></div>;
}
