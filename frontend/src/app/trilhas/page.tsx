"use client";

import { FormEvent, useEffect, useState } from "react";
import Link from "next/link";
import { SiteHeader } from "@/components/site-header";
import { StatePanel } from "@/components/state-panel";
import {
  createLearningPath,
  getAccessToken,
  getLearningPath,
  getLearningPaths,
  type LearningPath,
} from "@/lib/api";

type PageState = "loading" | "ready" | "error" | "unauthenticated";

export default function LearningPathsPage() {
  const [paths, setPaths] = useState<LearningPath[]>([]);
  const [selected, setSelected] = useState<LearningPath | null>(null);
  const [objective, setObjective] = useState("");
  const [limit, setLimit] = useState(4);
  const [state, setState] = useState<PageState>("loading");
  const [generating, setGenerating] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");

  async function loadPaths() {
    try {
      const result = await getLearningPaths();
      setPaths(result.items);
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Não foi possível carregar suas trilhas.");
      setState("error");
    }
  }

  useEffect(() => {
    if (!getAccessToken()) {
      setState("unauthenticated");
      return;
    }
    void loadPaths().then(() => setState((current) => current === "error" ? current : "ready"));
  }, []);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setGenerating(true);
    setError("");
    setNotice("");
    try {
      const path = await createLearningPath({ objetivo: objective.trim(), limite_cursos: limit });
      setSelected(path);
      setObjective("");
      setNotice(path.origem === "gemini"
        ? "Trilha gerada com Gemini e salva no seu perfil."
        : "Trilha gerada pelo recomendador local e salva no seu perfil.");
      await loadPaths();
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Não foi possível gerar a trilha.");
    } finally {
      setGenerating(false);
    }
  }

  async function selectPath(id: string) {
    setError("");
    try {
      setSelected(await getLearningPath(id));
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Não foi possível abrir esta trilha.");
    }
  }

  return <div className="site-shell min-h-screen"><SiteHeader /><main className="content-page learning-path-page">
    <div className="page-heading">
      <div className="section-label">Planejamento de aprendizagem</div>
      <h1>Monte sua trilha.</h1>
      <p>Informe o que quer aprender. A trilha organiza cursos disponíveis em uma sequência de etapas.</p>
    </div>
    {state === "loading" && <StatePanel kind="loading" title="Carregando suas trilhas" detail="Consultando o seu perfil." />}
    {state === "unauthenticated" && <StatePanel kind="empty" title="Entre para gerar trilhas" detail="As trilhas ficam salvas no perfil autenticado." action={{ label: "Fazer login", href: "/login" }} />}
    {state === "error" && <StatePanel kind="error" title="Não foi possível carregar as trilhas" detail={error} />}
    {state === "ready" && <>
      <form className="learning-path-form" onSubmit={submit}>
        <label htmlFor="learning-objective">O que você quer aprender?</label>
        <textarea id="learning-objective" value={objective} onChange={(event) => setObjective(event.target.value)} minLength={3} maxLength={500} required placeholder="Ex.: aprender Python para analisar dados" />
        <div className="learning-path-form-footer">
          <label htmlFor="course-limit">Cursos na trilha
            <select id="course-limit" value={limit} onChange={(event) => setLimit(Number(event.target.value))}>
              {[2, 3, 4, 5, 6, 7, 8].map((count) => <option key={count} value={count}>{count}</option>)}
            </select>
          </label>
          <button className="primary-button" type="submit" disabled={generating || state !== "ready"}>
            {generating ? "Gerando trilha…" : "Gerar trilha"}
          </button>
        </div>
        <p className="privacy-note">Ao gerar com Gemini, seu objetivo, interesses e dados resumidos dos cursos candidatos são enviados ao provedor. Nome, e-mail e histórico completo não são enviados.</p>
      </form>
      {notice && <p className="form-success">{notice}</p>}
      {error && <p className="form-error" role="alert">{error}</p>}
      <div className="learning-path-layout">
        <section className="saved-paths">
          <h2>Trilhas salvas</h2>
          {paths.length === 0 && <p className="muted-copy">Você ainda não gerou trilhas.</p>}
          {paths.map((path) => <button className={`saved-path-button${selected?._id === path._id ? " selected" : ""}`} type="button" key={path._id} onClick={() => void selectPath(path._id)}>
            <span>{path.titulo}</span><small>{path.origem === "gemini" ? "Gemini" : "Ranking local"} · {path.etapas.length} cursos</small>
          </button>)}
        </section>
        <section className="generated-path">
          {selected ? <>
            <div className="catalog-card-top"><span className="course-category-label">{selected.origem === "gemini" ? "Gerada com Gemini" : "Gerada pelo ranking local"}</span></div>
            <h2>{selected.titulo}</h2>
            <p className="muted-copy">{selected.descricao}</p>
            <ol className="path-steps">{selected.etapas.map((step) => <li key={`${selected._id}-${step.ordem}`}>
              <span className="path-step-number">{step.ordem}</span>
              <div><h3><Link href={`/courses/${step.curso._id}`}>{step.curso.titulo}</Link></h3>
                <p>{step.objetivo}</p><small>{step.justificativa}</small>
                {step.curso.recursos?.length ? <ul className="path-resources" aria-label={`Materiais de estudo para ${step.curso.titulo}`}>
                  {step.curso.recursos.map((resource) => <li key={resource.url}>
                    <a href={resource.url} target="_blank" rel="noopener noreferrer">
                      {resource.tipo === "video" ? "▶ Vídeo" : resource.tipo === "curso" ? "Curso" : resource.tipo === "artigo" ? "Artigo" : "Documentação"}: {resource.titulo}
                    </a>
                  </li>)}
                </ul> : <p className="muted-copy path-no-resources">Material de estudo ainda não cadastrado.</p>}
              </div>
            </li>)}</ol>
          </> : <StatePanel kind="empty" title="Sua trilha aparecerá aqui" detail="Gere uma trilha para ver cursos, etapas e justificativas." />}
        </section>
      </div>
    </>}
  </main></div>;
}
