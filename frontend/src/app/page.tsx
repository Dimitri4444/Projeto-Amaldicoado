import Link from "next/link";
import { ApiStatus } from "@/components/api-status";
import { SiteHeader } from "@/components/site-header";

export default function Home() {
  return <div className="site-shell min-h-screen"><SiteHeader /><main>
    <section className="hero" aria-labelledby="hero-title">
      <div><div className="eyebrow"><span className="eyebrow-dot" />Aprender no seu ritmo</div>
        <h1 id="hero-title">Seu próximo passo começa <em>aqui.</em></h1>
        <p className="hero-copy">Explore cursos e organize seus próximos objetivos de aprendizagem em um só lugar.</p>
        <div className="hero-actions"><Link className="primary-link" href="/courses">Explorar catálogo <span aria-hidden="true">→</span></Link><Link className="text-link" href="/cadastro">Criar meu perfil <span aria-hidden="true">↗</span></Link></div>
      </div>
      <div className="hero-art" aria-label="Etapas para personalizar sua experiência" role="img"><div className="art-halo" /><div className="art-card">
        <div className="art-card-top"><span>Seu caminho de aprendizagem</span><span className="art-spark">✳</span></div><h2>Começa por você.</h2><div className="art-card-subtitle">Um passo de cada vez</div>
        <div className="journey-step"><span>01</span><div><strong>Seus interesses</strong><small>Temas que despertam curiosidade</small></div></div><div className="journey-line" />
        <div className="journey-step"><span>02</span><div><strong>Seus objetivos</strong><small>O que você quer aprender</small></div></div><div className="journey-line" />
        <div className="journey-step"><span>03</span><div><strong>Novas possibilidades</strong><small>Explore o catálogo de demonstração</small></div></div>
      </div></div>
    </section>
    <section className="section" id="como-funciona" aria-labelledby="steps-title"><div className="section-inner">
      <div className="section-label">Simples por natureza</div><h2 id="steps-title">Aprender fica melhor com direção.</h2><div className="steps">
        <article className="step-card"><span className="step-number">01 — CONTE</span><h3>O que desperta sua curiosidade?</h3><p>Interesses e objetivos ajudam a compor seu perfil de aprendizagem.</p></article>
        <article className="step-card"><span className="step-number">02 — EXPLORE</span><h3>Encontre temas para seguir.</h3><p>Um catálogo organizado aproxima você de possibilidades relevantes.</p></article>
        <article className="step-card"><span className="step-number">03 — DESCUBRA</span><h3>Entenda as recomendações.</h3><p>Quando o recomendador estiver integrado, cada sugestão mostrará seus motivos.</p></article>
      </div>
    </div></section>
  </main><footer className="about" id="sobre"><p>Protótipo acadêmico. O catálogo atual contém cursos fictícios identificados como demonstração; recomendações serão habilitadas em uma etapa futura.</p><ApiStatus /></footer></div>;
}
