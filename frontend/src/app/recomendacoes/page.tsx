"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import { SiteHeader } from "@/components/site-header";
import { StatePanel } from "@/components/state-panel";
import { getAccessToken, getMyRecommendations, type RecommendationItem } from "@/lib/api";

export default function RecommendationsPage() {
  const [items, setItems] = useState<RecommendationItem[]>([]);
  const [personalized, setPersonalized] = useState(false);
  const [state, setState] = useState<"loading" | "ready" | "error" | "unauthenticated">("loading");
  const [error, setError] = useState("");

  async function load() {
    setState("loading"); setError("");
    try {
      const result = await getMyRecommendations();
      setItems(result.items); setPersonalized(result.personalizada); setState("ready");
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Não foi possível carregar recomendações."); setState("error");
    }
  }

  useEffect(() => {
    if (!getAccessToken()) { setState("unauthenticated"); return; }
    void load();
  }, []);

  return <div className="site-shell min-h-screen"><SiteHeader /><main className="content-page">
    <div className="page-heading"><div className="section-label">Para seu próximo passo</div><h1>Recomendações.</h1>
      <p>As sugestões usam os termos do seu perfil e, quando disponíveis, as interações recentes com cursos.</p></div>
    {state === "loading" && <StatePanel kind="loading" title="Preparando sugestões" detail="Analisando perfil, catálogo e histórico disponível." />}
    {state === "unauthenticated" && <StatePanel kind="empty" title="Entre para receber sugestões" detail="As recomendações são geradas para o perfil autenticado." action={{ label: "Fazer login", href: "/login" }} />}
    {state === "error" && <section><StatePanel kind="error" title="Não foi possível carregar recomendações" detail={error} /><button className="retry-button" type="button" onClick={() => void load()}>Tentar novamente</button></section>}
    {state === "ready" && items.length === 0 && <StatePanel kind="empty" title="Sem cursos disponíveis para sugerir" detail="O catálogo está vazio ou todos os cursos já foram concluídos." action={{ label: "Explorar catálogo", href: "/courses" }} />}
    {state === "ready" && items.length > 0 && <>
      <div className="recommendation-heading"><h2>{personalized ? "Sugestões para seu perfil" : "Cursos para explorar"}</h2>
        {!personalized && <p>Seu perfil ainda não tem sinais suficientes para personalização; exibimos opções iniciais do catálogo.</p>}</div>
      <div className="recommendation-list">{items.map((item) => <article className="recommendation-card" key={item.curso._id}>
        <div className="catalog-card-top"><span className="course-category-label">{item.curso.categoria}</span>{item.curso.demonstracao && <span className="demo-label">Demonstração</span>}</div>
        <h2><Link href={`/courses/${item.curso._id}`}>{item.curso.titulo}</Link></h2>
        <p className="recommendation-reason">{item.justificativa}</p>
        <div className="recommendation-footer"><span>{item.curso.nivel} · {item.curso.carga_horaria_horas} h</span>
          {personalized && item.pontuacao_relativa !== null && <span className="relative-score">Similaridade relativa: {Math.round(item.pontuacao_relativa * 100)}%</span>}
        </div>
      </article>)}</div>
      <p className="score-note">Pontuação relativa do protótipo baseada em similaridade de conteúdo; não representa precisão nem garantia de qualidade.</p>
    </>}
  </main></div>;
}
