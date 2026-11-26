"use client";

import { useEffect, useState } from "react";
import { getApiHealth } from "@/lib/api";

type Status =
  | { state: "loading" }
  | { state: "online"; message: string }
  | { state: "offline"; message: string };

export function ApiStatus() {
  const [status, setStatus] = useState<Status>({ state: "loading" });

  useEffect(() => {
    const controller = new AbortController();
    getApiHealth(controller.signal)
      .then((health) => setStatus({ state: "online", message: health.status }))
      .catch((error: unknown) => {
        if (error instanceof Error && error.name === "AbortError") return;
        setStatus({ state: "offline", message: "API indisponível no momento" });
      });
    return () => controller.abort();
  }, []);

  if (status.state === "loading") {
    return <span className="status-pill" aria-live="polite"><span className="status-dot status-dot-loading" />Verificando API</span>;
  }

  if (status.state === "online") {
    return <span className="status-pill" aria-live="polite"><span className="status-dot" />API {status.message}</span>;
  }

  return <span className="status-pill status-pill-offline" aria-live="polite"><span className="status-dot status-dot-offline" />{status.message}</span>;
}
