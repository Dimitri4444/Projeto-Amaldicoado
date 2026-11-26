"use client";
import { FormEvent, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { SiteHeader } from "@/components/site-header";
import { registerUser } from "@/lib/api";
const splitList = (value: string) => value.split(",").map((item) => item.trim()).filter(Boolean);
export default function RegisterPage() {
  const router = useRouter(); const [name, setName] = useState(""); const [email, setEmail] = useState("");
  const [password, setPassword] = useState(""); const [interests, setInterests] = useState(""); const [goals, setGoals] = useState("");
  const [error, setError] = useState(""); const [submitting, setSubmitting] = useState(false);
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setSubmitting(true); setError("");
    try { await registerUser({ nome: name, email, senha: password, interesses: splitList(interests), objetivos_aprendizagem: splitList(goals) }); router.push("/login?cadastro=sucesso"); }
    catch (cause) { setError(cause instanceof Error ? cause.message : "Não foi possível criar a conta."); }
    finally { setSubmitting(false); }
  }
  return <div className="site-shell min-h-screen"><SiteHeader /><main className="content-page auth-page"><section className="form-card">
    <div className="section-label">Seu perfil começa aqui</div><h1>Crie sua conta.</h1><p>Conte um pouco sobre o que você quer aprender.</p>
    <form className="stacked-form" onSubmit={submit}>
      <label>Nome<input autoComplete="name" required minLength={2} maxLength={100} value={name} onChange={(event) => setName(event.target.value)} /></label>
      <label>E-mail<input type="email" autoComplete="email" required value={email} onChange={(event) => setEmail(event.target.value)} /></label>
      <label>Senha<input type="password" autoComplete="new-password" required minLength={8} maxLength={128} value={password} onChange={(event) => setPassword(event.target.value)} /></label>
      <label>Interesses <span className="field-hint">Separe por vírgulas</span><input value={interests} onChange={(event) => setInterests(event.target.value)} placeholder="Ex.: Python, análise de dados" /></label>
      <label>Objetivos de aprendizagem <span className="field-hint">Separe por vírgulas</span><textarea rows={3} value={goals} onChange={(event) => setGoals(event.target.value)} placeholder="Ex.: criar uma API" /></label>
      {error && <p className="form-error" role="alert">{error}</p>}<button className="primary-button" type="submit" disabled={submitting}>{submitting ? "Criando conta…" : "Criar conta"}</button>
    </form><p className="form-switch">Já tem conta? <Link href="/login">Entrar</Link></p>
  </section></main></div>;
}
