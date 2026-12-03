import Link from "next/link";

export function SiteHeader() {
  return <header className="site-header">
    <Link className="brand" href="/" aria-label="Trilhas, página inicial"><span className="brand-mark" aria-hidden="true">t</span><span>trilhas<span className="brand-period">.</span></span></Link>
    <nav className="main-nav" aria-label="Navegação principal"><Link href="/courses">Cursos</Link><Link href="/perfil">Meu perfil</Link><Link href="/historico">Histórico</Link><Link href="/recomendacoes">Recomendações</Link><Link href="/trilhas">Trilhas IA</Link><Link href="/#sobre">Sobre</Link></nav>
    <div className="header-actions"><Link className="header-login" href="/login">Entrar</Link><Link className="header-signup" href="/cadastro">Criar conta</Link></div>
  </header>;
}
