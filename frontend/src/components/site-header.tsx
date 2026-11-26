import Link from "next/link";
import { API_BASE_URL } from "@/lib/api";

export function SiteHeader() {
  return (
    <header className="site-header">
      <Link className="brand" href="/" aria-label="Trilhas, página inicial">
        <span className="brand-mark" aria-hidden="true">t</span>
        <span>trilhas<span className="brand-period">.</span></span>
      </Link>
      <nav className="main-nav" aria-label="Navegação principal">
        <Link href="#como-funciona">Como funciona</Link>
        <Link href="#sobre">Sobre o projeto</Link>
      </nav>
      <a className="header-link" href={`${API_BASE_URL}/docs`} target="_blank" rel="noreferrer">
        Explorar API <span aria-hidden="true">↗</span>
      </a>
    </header>
  );
}
