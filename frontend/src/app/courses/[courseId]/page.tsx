"use client";
import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { SiteHeader } from "@/components/site-header";
import { StatePanel } from "@/components/state-panel";
import { getCourse, type Course } from "@/lib/api";
const levels = { iniciante: "Iniciante", intermediario: "Intermediário", avancado: "Avançado" };
export default function CourseDetailPage() {
  const params = useParams<{ courseId: string }>(); const [course, setCourse] = useState<Course | null>(null);
  const [state, setState] = useState<"loading" | "ready" | "error">("loading"); const [error, setError] = useState("");
  useEffect(() => { let active = true;
    getCourse(params.courseId).then((result) => { if (active) { setCourse(result); setState("ready"); } })
      .catch((cause: unknown) => { if (active) { setError(cause instanceof Error ? cause.message : "Não foi possível carregar o curso."); setState("error"); } });
    return () => { active = false; };
  }, [params.courseId]);
  return <div className="site-shell min-h-screen"><SiteHeader /><main className="content-page detail-page"><Link className="back-link" href="/courses">← Voltar ao catálogo</Link>
    {state === "loading" && <StatePanel kind="loading" title="Carregando curso" detail="Buscando os detalhes na API." />}
    {state === "error" && <StatePanel kind="error" title="Curso indisponível" detail={error} action={{ label: "Ver catálogo", href: "/courses" }} />}
    {state === "ready" && course && <article className="course-detail-card">
      <div className="catalog-card-top"><span className="course-category-label">{course.categoria}</span>{course.demonstracao && <span className="demo-label">Curso fictício · Demonstração</span>}</div>
      <h1>{course.titulo}</h1><p className="detail-description">{course.descricao}</p>
      <div className="detail-facts"><div><span>Nível</span><strong>{levels[course.nivel]}</strong></div><div><span>Carga horária</span><strong>{course.carga_horaria_horas} horas</strong></div><div><span>Idioma</span><strong>{course.idioma}</strong></div></div>
      <div className="course-tags">{course.tags.map((tag) => <span key={tag}>{tag}</span>)}</div>
      {course.url ? <a className="primary-link" href={course.url} target="_blank" rel="noreferrer">Abrir referência externa <span aria-hidden="true">↗</span></a> : <p className="detail-note">Este curso demonstrativo não possui uma oferta externa.</p>}
    </article>}
  </main></div>;
}
