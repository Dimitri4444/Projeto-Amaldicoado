import Link from "next/link";
export function StatePanel({ kind, title, detail, action }: {
  kind: "loading" | "empty" | "error"; title: string; detail: string; action?: { label: string; href: string };
}) {
  return <section className={`state-panel state-${kind}`} aria-live="polite" role={kind === "error" ? "alert" : "status"}>
    <span className="state-mark" aria-hidden="true">{kind === "loading" ? "···" : kind === "error" ? "!" : "○"}</span>
    <h2>{title}</h2><p>{detail}</p>{action && <Link className="text-link" href={action.href}>{action.label} <span aria-hidden="true">→</span></Link>}
  </section>;
}
