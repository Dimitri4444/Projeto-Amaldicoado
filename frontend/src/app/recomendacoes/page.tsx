"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { SiteHeader } from "@/components/site-header";
import { StatePanel } from "@/components/state-panel";
import {
  generateMyAIRecommendations,
  getAccessToken,
  getMyRecommendations,
  type RecommendationList,
} from "@/lib/api";

type PageState = "loading" | "ready" | "error" | "unauthenticated";

export default function RecommendationsPage() {
  const [result, setResult] = useState<RecommendationList | null>(null);
  const [state, setState] = useState<PageState>("loading");
  const [error, setError] = useState("");

  async function loadBaseline() {
    setState("loading");
    setError("");
    try {
      const recommendations = await getMyRecommendations();
      setResult(recommendations);
      setState("ready");
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Não foi possível carregar as recomendações.");
      setState("error");
    }
  }

  async function generateWithAI() {
    setState("loading");
    setError("");
    try {
      const recommendations = await generateMyAIRecommendations();
      setResult(recommendations);
      setState("ready");
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Não foi possível gerar recomendações.");
      setState("error");
    }
  }

  useEffect(() => {
    if (!getAccessToken()) {
      setState("unauthenticated");
      return;
    }
    void loadBaseline();
  }, []);

  return <div className="site-shell min-h-screen"><SiteHeader /><main className="content-page">
    <div className="page-heading">
      <div className="section-label">Para seu próximo passo</div>
      <h1>Recomendações.</h1>
      <p>O ranking local usa perfil e interações. Você também pode pedir ao Gemini para reordenar os cursos candidatos.</p>
    </div>
    {state !== "unauthenticated" && <div className="ai-action-row">
      <button className="primary-button" type="button" onClick={() => void generateWithAI()} disabled={state === "loading"}>
        {state === "loading" ? "Preparando recomendações…" : "Gerar recomendações com IA"}
      </button>
      <span>Seu nome, e-mail e histórico completo não são enviados ao Gemini.</span>
    </div>}
    {state === "loading" && <StatePanel kind="loading" title="Preparando sugestões" detail="Analisando perfil, catálogo e histórico disponível." />}
    {state === "unauthenticated" && <StatePanel kind="empty" title="Entre para receber sugestões" detail="As recomendações são geradas para o perfil autenticado." action={{ label: "Fazer login", href: "/login" }} />}
    {state === "error" && <section><StatePanel kind="error" title="Não foi possível carregar recomendações" detail={error} /><button className="retry-button" type="button" onClick={() => void loadBaseline()}>Tentar novamente</button></section>}
    {state === "ready" && result && <>
      {result.aviso && <p className="ai-fallback-note">{result.aviso}</p>}
      {result.items.length === 0 && <StatePanel kind="empty" title="Sem cursos disponíveis para sugerir" detail="O catálogo está vazio ou todos os cursos já foram concluídos." action={{ label: "Explorar catálogo", href: "/courses" }} />}
      {result.items.length > 0 && <>
        <div className="recommendation-heading">
          <h2>{result.origem === "gemini" ? "Recomendadas pelo Gemini" : result.personalizada ? "Sugestões para seu perfil" : "Cursos para explorar"}</h2>
          {result.origem === "baseline" && !result.personalizada && <p>Estas sugestões usam o ranking local e ainda não representam personalização por histórico.</p>}
        </div>
        <div className="recommendation-list">{result.items.map((item) => <article className="recommendation-card" key={item.curso._id}>
          <div className="catalog-card-top"><span className="course-category-label">{item.curso.categoria}</span>{item.curso.demonstracao && <span className="demo-label">Demonstração</span>}</div>
          <h2><Link href={`/courses/${item.curso._id}`}>{item.curso.titulo}</Link></h2>
          <p className="recommendation-reason">{item.justificativa}</p>
          <div className="recommendation-footer"><span>{item.curso.nivel} · {item.curso.carga_horaria_horas} h</span>
            {result.personalizada && item.pontuacao_relativa !== null && <span className="relative-score">Similaridade relativa: {Math.round(item.pontuacao_relativa * 100)}%</span>}
          </div>
          {item.curso.recursos.some((resource) => resource.tipo === "artigo") && <section className="course-article-section" aria-label={`Artigos para ${item.curso.titulo}`}>
            <h3>Artigos para continuar aprendendo</h3>
            <ul>{item.curso.recursos.filter((resource) => resource.tipo === "artigo").map((resource) => <li key={resource.url}>
              <a href={resource.url} target="_blank" rel="noopener noreferrer">
                <span><strong>{resource.titulo}</strong><small>Artigo recomendado · abrir em nova aba</small></span>
              </a>
            </li>)}</ul>
          </section>}
        </article>)}</div>
        <p className="score-note">A pontuação local é uma similaridade relativa; não representa precisão nem garantia de qualidade.</p>
      </>}
    </>}
  </main></div>;
}
