import Link from "next/link";
import type { Course } from "@/lib/api";
const levels = { iniciante: "Iniciante", intermediario: "Intermediário", avancado: "Avançado" };
export function CourseCard({ course }: { course: Course }) {
  return <article className="catalog-card">
    <div className="catalog-card-top"><span className="course-category-label">{course.categoria}</span>{course.demonstracao && <span className="demo-label">Demonstração</span>}</div>
    <h2><Link href={`/courses/${course._id}`}>{course.titulo}</Link></h2><p>{course.descricao}</p>
    <div className="course-meta"><span>{levels[course.nivel]}</span><span>{course.carga_horaria_horas} h</span><span>{course.idioma}</span></div>
    <div className="course-tags">{course.tags.slice(0, 4).map((tag) => <span key={tag}>{tag}</span>)}</div>
    <Link className="course-open-link" href={`/courses/${course._id}`}>Ver detalhes <span aria-hidden="true">→</span></Link>
  </article>;
}
