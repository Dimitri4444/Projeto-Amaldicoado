"use client";
import { FormEvent, useEffect, useState } from "react";
import Link from "next/link";
import { CourseCard } from "@/components/course-card";
import { SiteHeader } from "@/components/site-header";
import { StatePanel } from "@/components/state-panel";
import { getCourses, type Course } from "@/lib/api";
type LoadState = "loading" | "ready" | "error";
export default function CoursesPage() {
  const [courses, setCourses] = useState<Course[]>([]); const [state, setState] = useState<LoadState>("loading");
  const [error, setError] = useState(""); const [category, setCategory] = useState(""); const [level, setLevel] = useState(""); const [tag, setTag] = useState("");
  async function load(filters: { categoria?: string; nivel?: string; tag?: string } = {}) {
    setState("loading"); setError("");
    try { const result = await getCourses(filters); setCourses(result.items); setState("ready"); }
    catch (cause) { setError(cause instanceof Error ? cause.message : "Não foi possível carregar o catálogo."); setState("error"); }
  }
  useEffect(() => { void load(); }, []);
  function submitFilters(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); void load({ categoria: category.trim() || undefined, nivel: level || undefined, tag: tag.trim() || undefined });
  }
  return <div className="site-shell min-h-screen"><SiteHeader /><main className="content-page">
    <div className="page-heading"><div className="section-label">Catálogo de cursos</div><h1>Explore novos caminhos.</h1><p>Cursos fictícios são identificados como demonstração e não representam ofertas reais.</p></div>
    <form className="filter-bar" onSubmit={submitFilters}>
      <label>Categoria<input value={category} onChange={(event) => setCategory(event.target.value)} placeholder="Ex.: Dados" /></label>
      <label>Nível<select value={level} onChange={(event) => setLevel(event.target.value)}><option value="">Todos os níveis</option><option value="iniciante">Iniciante</option><option value="intermediario">Intermediário</option><option value="avancado">Avançado</option></select></label>
      <label>Tag<input value={tag} onChange={(event) => setTag(event.target.value)} placeholder="Ex.: python" /></label>
      <button className="primary-button filter-submit" type="submit">Filtrar cursos</button>
    </form>
    {state === "loading" && <StatePanel kind="loading" title="Carregando catálogo" detail="Buscando cursos na API." />}
    {state === "error" && <section><StatePanel kind="error" title="Não foi possível carregar os cursos" detail={error} /><button className="retry-button" type="button" onClick={() => void load({ categoria: category.trim() || undefined, nivel: level || undefined, tag: tag.trim() || undefined })}>Tentar novamente</button></section>}
    {state === "ready" && courses.length === 0 && <StatePanel kind="empty" title="Nenhum curso encontrado" detail="Tente remover filtros ou confira novamente quando houver cursos disponíveis." />}
    {state === "ready" && courses.length > 0 && <div className="catalog-grid">{courses.map((course) => <CourseCard key={course._id} course={course} />)}</div>}
    <Link className="back-link" href="/">← Voltar ao início</Link>
  </main></div>;
}
