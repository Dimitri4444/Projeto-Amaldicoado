"use client";
import { FormEvent, useEffect, useState } from "react";
import Link from "next/link";
import { SiteHeader } from "@/components/site-header";
import { StatePanel } from "@/components/state-panel";
import { getMyProfile, updateMyProfile, type UserProfile } from "@/lib/api";
const splitList = (value: string) => value.split(",").map((item) => item.trim()).filter(Boolean);
export default function ProfilePage() {
  const [profile, setProfile] = useState<UserProfile | null>(null); const [interests, setInterests] = useState(""); const [goals, setGoals] = useState("");
  const [state, setState] = useState<"loading" | "ready" | "unauthenticated" | "error">("loading");
  const [error, setError] = useState(""); const [saved, setSaved] = useState(false); const [submitting, setSubmitting] = useState(false);
  useEffect(() => {
    const token = window.sessionStorage.getItem("trilhas_access_token");
    if (!token) { setState("unauthenticated"); return; }
    getMyProfile(token).then((user) => { setProfile(user); setInterests(user.interesses.join(", ")); setGoals(user.objetivos_aprendizagem.join(", ")); setState("ready"); })
      .catch((cause: unknown) => { setError(cause instanceof Error ? cause.message : "Não foi possível carregar o perfil."); setState("error"); });
  }, []);
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setSaved(false); setSubmitting(true); setError("");
    const token = window.sessionStorage.getItem("trilhas_access_token");
    if (!token) { setState("unauthenticated"); setSubmitting(false); return; }
    try { const user = await updateMyProfile(token, { interesses: splitList(interests), objetivos_aprendizagem: splitList(goals) }); setProfile(user); setSaved(true); }
    catch (cause) { setError(cause instanceof Error ? cause.message : "Não foi possível salvar o perfil."); }
    finally { setSubmitting(false); }
  }
  return <div className="site-shell min-h-screen"><SiteHeader /><main className="content-page">
    <div className="page-heading"><div className="section-label">Seu espaço</div><h1>Perfil de aprendizagem.</h1><p>Atualize seus interesses e objetivos quando quiser.</p></div>
    {state === "loading" && <StatePanel kind="loading" title="Carregando perfil" detail="Consultando sua conta." />}
    {state === "unauthenticated" && <StatePanel kind="empty" title="Entre para ver seu perfil" detail="O perfil é privado e exige uma sessão autenticada." action={{ label: "Fazer login", href: "/login" }} />}
    {state === "error" && <section><StatePanel kind="error" title="Não foi possível abrir o perfil" detail={error} action={{ label: "Fazer login novamente", href: "/login" }} /></section>}
    {state === "ready" && profile && <section className="profile-card"><div className="profile-summary"><div className="profile-avatar" aria-hidden="true">{profile.nome.slice(0, 1).toUpperCase()}</div><div><h2>{profile.nome}</h2><p>{profile.email}</p></div></div>
      <form className="stacked-form" onSubmit={submit}><label>Interesses <span className="field-hint">Separe por vírgulas</span><input value={interests} onChange={(event) => setInterests(event.target.value)} /></label>
        <label>Objetivos de aprendizagem <span className="field-hint">Separe por vírgulas</span><textarea rows={4} value={goals} onChange={(event) => setGoals(event.target.value)} /></label>
        {error && <p className="form-error" role="alert">{error}</p>}{saved && <p className="form-success" role="status">Perfil atualizado.</p>}
        <button className="primary-button" type="submit" disabled={submitting}>{submitting ? "Salvando…" : "Salvar alterações"}</button>
      </form>
    </section>}
    <Link className="back-link" href="/courses">Explorar cursos →</Link>
  </main></div>;
}
