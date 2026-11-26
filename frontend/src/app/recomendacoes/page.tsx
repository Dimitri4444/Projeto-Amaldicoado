import Link from "next/link";
import { SiteHeader } from "@/components/site-header";
import { StatePanel } from "@/components/state-panel";
export default function RecommendationsPage() {
  return <div className="site-shell min-h-screen"><SiteHeader /><main className="content-page">
    <div className="page-heading"><div className="section-label">Para seu próximo passo</div><h1>Recomendações.</h1><p>Quando o recomendador estiver integrado, esta área apresentará cursos e explicará os motivos de cada sugestão.</p></div>
    <StatePanel kind="empty" title="Recomendações ainda não disponíveis" detail="O serviço de recomendação será implementado na Fase 4. Nenhum resultado foi simulado." action={{ label: "Explorar catálogo", href: "/courses" }} />
    <Link className="back-link" href="/perfil">Completar meu perfil →</Link>
  </main></div>;
}
