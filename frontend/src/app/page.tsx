import Link from "next/link";
import { ApiStatus } from "@/components/api-status";
import { SiteHeader } from "@/components/site-header";
import { API_BASE_URL } from "@/lib/api";

const courses = [
  { icon: "⌘", title: "Python para começar", category: "Programação · Iniciante", match: "Demo" },
  { icon: "◒", title: "Primeiros passos em dados", category: "Análise de dados · 12h", match: "Demo" },
  { icon: "⌁", title: "Lógica que vira projeto", category: "Desenvolvimento · Prático", match: "Demo" },
];

export default function Home() {
  return (
    <div className="site-shell min-h-screen">
      <SiteHeader />
      <main>
        <section className="hero" aria-labelledby="hero-title">
          <div>
            <div className="eyebrow"><span className="eyebrow-dot" />Aprender no seu ritmo</div>
            <h1 id="hero-title">Seu próximo passo começa <em>aqui.</em></h1>
            <p className="hero-copy">Descubra cursos que combinam com seus interesses e objetivos. Um caminho de aprendizagem mais claro começa entendendo o que você quer construir.</p>
            <div className="hero-actions">
              <Link className="primary-link" href="#como-funciona">Conheça a plataforma <span aria-hidden="true">→</span></Link>
              <a className="text-link" href={`${API_BASE_URL}/docs`} target="_blank" rel="noreferrer">Ver documentação da API <span aria-hidden="true">↗</span></a>
            </div>
          </div>
          <div className="hero-art" aria-label="Exemplo visual de cursos recomendados" role="img">
            <div className="art-halo" />
            <div className="art-card" aria-hidden="true">
              <div className="art-card-top"><span>Uma trilha para você</span><span className="art-spark">✳</span></div>
              <h2>Ideias em movimento.</h2>
              <div className="art-card-subtitle">Sugestões para explorar novos caminhos</div>
              {courses.map((course) => (
                <div className="course-row" key={course.title}>
                  <span className="course-icon">{course.icon}</span>
                  <div><div className="course-name">{course.title}</div><div className="course-category">{course.category}</div></div>
                  <span className="course-match">{course.match}</span>
                </div>
              ))}
            </div>
            <div className="art-note">Feito para <strong>seu momento</strong> ✦</div>
          </div>
        </section>
        <section className="section" id="como-funciona" aria-labelledby="steps-title">
          <div className="section-inner">
            <div className="section-label">Simples por natureza</div>
            <h2 id="steps-title">Aprender fica melhor com direção.</h2>
            <div className="steps">
              <article className="step-card"><span className="step-number">01 — CONTE</span><h3>O que desperta sua curiosidade?</h3><p>Interesses e objetivos ajudam a compor seu perfil de aprendizagem.</p></article>
              <article className="step-card"><span className="step-number">02 — EXPLORE</span><h3>Encontre temas para seguir.</h3><p>Um catálogo organizado aproxima você de possibilidades relevantes.</p></article>
              <article className="step-card"><span className="step-number">03 — DESCUBRA</span><h3>Veja por que cada curso aparece.</h3><p>Recomendações explicáveis mostram os temas que combinaram com seu perfil.</p></article>
            </div>
          </div>
        </section>
      </main>
      <footer className="about" id="sobre">
        <p>Protótipo acadêmico de recomendação personalizada de cursos. As sugestões ilustradas são exemplos visuais, não ofertas reais.</p>
        <ApiStatus />
      </footer>
    </div>
  );
}
