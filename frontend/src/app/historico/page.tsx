"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import { SiteHeader } from "@/components/site-header";
import { StatePanel } from "@/components/state-panel";
import { getAccessToken, getMyInteractionHistory, type InteractionHistoryItem } from "@/lib/api";

const labels = { visualizacao: "Visualizou", favorito: "Favoritou", inicio: "Iniciou", conclusao: "Concluiu" };
const dateFormat = new Intl.DateTimeFormat("pt-BR", { dateStyle: "medium", timeStyle: "short" });

export default function HistoryPage() {
  const [items, setItems] = useState<InteractionHistoryItem[]>([]);
  const [total, setTotal] = useState(0);
  const [state, setState] = useState<"loading" | "ready" | "error" | "unauthenticated">("loading");
  const [error, setError] = useState("");
  const [loadingMore, setLoadingMore] = useState(false);

  async function loadHistory(offset = 0, append = false) {
    if (append) setLoadingMore(true); else { setState("loading"); setError(""); }
    try {
      const result = await getMyInteractionHistory(offset);
      setItems((current) => append ? [...current, ...result.items] : result.items);
      setTotal(result.total);
      setState("ready");
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Não foi possível carregar o histórico.");
      if (!append) setState("error");
    } finally { setLoadingMore(false); }
  }

  useEffect(() => {
    if (!getAccessToken()) { setState("unauthenticated"); return; }
    void loadHistory();
  }, []);

  return <div className="site-shell min-h-screen"><SiteHeader /><main className="content-page history-page">
    <div className="page-heading"><div className="section-label">Seu percurso</div><h1>Histórico de aprendizagem.</h1><p>Interações recentes com cursos, organizadas da mais nova para a mais antiga.</p></div>
    {state === "loading" && <StatePanel kind="loading" title="Carregando histórico" detail="Buscando suas interações." />}
    {state === "unauthenticated" && <StatePanel kind="empty" title="Entre para consultar seu histórico" detail="Seu histórico é privado e fica associado à sua conta." action={{ label: "Fazer login", href: "/login" }} />}
    {state === "error" && <section><StatePanel kind="error" title="Não foi possível carregar o histórico" detail={error} /><button className="retry-button" type="button" onClick={() => void loadHistory()}>Tentar novamente</button></section>}
    {state === "ready" && items.length === 0 && <StatePanel kind="empty" title="Seu histórico ainda está vazio" detail="Quando houver interações com cursos, elas aparecerão aqui." action={{ label: "Explorar cursos", href: "/courses" }} />}
    {state === "ready" && items.length > 0 && <>
      <ol className="history-list">{items.map((item) => <li className="history-item" key={item._id}>
        <span className={`history-marker history-${item.tipo}`} aria-hidden="true">{item.tipo === "favorito" ? "♡" : item.tipo === "conclusao" ? "✓" : item.tipo === "inicio" ? "▶" : "·"}</span>
        <div className="history-content"><div className="history-event">{labels[item.tipo]}</div>
          {item.curso_titulo ? <Link className="history-course" href={`/courses/${item.curso_id}`}>{item.curso_titulo}</Link> : <span className="history-course history-course-unavailable">Curso indisponível</span>}
          {item.curso_categoria && <span className="history-category">{item.curso_categoria}</span>}
        </div><time className="history-date" dateTime={item.ocorrido_em}>{dateFormat.format(new Date(item.ocorrido_em))}</time>
      </li>)}</ol>
      <p className="history-count">Exibindo {items.length} de {total} interações</p>
      {items.length < total && <button className="primary-button history-more" type="button" disabled={loadingMore} onClick={() => void loadHistory(items.length, true)}>{loadingMore ? "Carregando…" : "Carregar mais"}</button>}
      {error && <p className="form-error" role="alert">{error}</p>}
    </>}
    <Link className="back-link" href="/courses">Explorar cursos →</Link>
  </main></div>;
}
