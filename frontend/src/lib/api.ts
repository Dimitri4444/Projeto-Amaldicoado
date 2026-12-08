export type ApiHealth = { sistema: string; status: string };
export type LearningResource = { titulo: string; tipo: "curso" | "video" | "documentacao" | "artigo"; url: string };
export type Course = {
  _id: string; titulo: string; descricao: string; categoria: string;
  nivel: "iniciante" | "intermediario" | "avancado"; tags: string[];
  carga_horaria_horas: number; idioma: string; url: string | null; recursos: LearningResource[]; demonstracao: boolean;
};
export type CourseList = { items: Course[]; total: number; limit: number; offset: number };
export type UserProfile = {
  _id: string; nome: string; email: string; interesses: string[];
  objetivos_aprendizagem: string[]; criado_em: string | null;
};
export type CourseFilters = { categoria?: string; nivel?: string; tag?: string };
export type InteractionHistoryItem = {
  _id: string;
  curso_id: string;
  tipo: "visualizacao" | "favorito" | "inicio" | "conclusao";
  ocorrido_em: string;
  curso_titulo: string | null;
  curso_categoria: string | null;
};
export type InteractionHistory = { items: InteractionHistoryItem[]; total: number; limit: number; offset: number };
export type RecommendationItem = {
  curso: Course;
  pontuacao_relativa: number | null;
  justificativa: string;
};
export type RecommendationList = {
  personalizada: boolean;
  items: RecommendationItem[];
  origem: "baseline" | "gemini";
  aviso: string | null;
};
export type LearningPathStep = {
  ordem: number;
  curso: Course;
  objetivo: string;
  justificativa: string;
};
export type LearningPath = {
  _id: string;
  titulo: string;
  descricao: string;
  objetivo: string;
  etapas: LearningPathStep[];
  origem: "baseline" | "gemini";
  modelo: string | null;
  criado_em: string;
};
export type LearningPathList = { items: LearningPath[]; total: number; limit: number; offset: number };
export type RegisterInput = {
  nome: string; email: string; senha: string; interesses: string[]; objetivos_aprendizagem: string[];
};
export const API_BASE_URL = (process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000").replace(/\/$/, "");
const TOKEN_KEY = "trilhas_access_token";

export function saveAccessToken(token: string): void { window.sessionStorage.setItem(TOKEN_KEY, token); }
export function getAccessToken(): string | null {
  return typeof window === "undefined" ? null : window.sessionStorage.getItem(TOKEN_KEY);
}
export function clearAccessToken(): void {
  if (typeof window !== "undefined") window.sessionStorage.removeItem(TOKEN_KEY);
}

function readableDetail(payload: unknown, status: number): string {
  if (typeof payload === "object" && payload !== null && "detail" in payload) {
    const detail = payload.detail;
    if (typeof detail === "string") return detail;
    if (Array.isArray(detail)) {
      const messages = detail.map((item) => {
        if (typeof item !== "object" || item === null) return "Confira os campos informados.";
        const error = item as { loc?: unknown[]; msg?: string };
        const field = error.loc?.at(-1);
        const labels: Record<string, string> = { email: "E-mail", senha: "Senha", nome: "Nome", categoria: "Categoria" };
        const fieldName = typeof field === "string" ? labels[field] ?? field : "Campo";
        const message = error.msg ?? "valor inválido";
        return `${fieldName}: ${message.replace("Field required", "campo obrigatório")}`;
      });
      return messages.join(" · ");
    }
  }
  return `A API respondeu com status ${status}.`;
}

async function request<T>(path: string, init: RequestInit = {}): Promise<T> {
  const headers = new Headers(init.headers);
  if (init.body && !headers.has("Content-Type")) headers.set("Content-Type", "application/json");
  let response: Response;
  try {
    response = await fetch(`${API_BASE_URL}${path}`, { ...init, headers, cache: "no-store" });
  } catch (cause) {
    if (cause instanceof Error && cause.name === "AbortError") throw cause;
    throw new Error(`Não foi possível conectar à API em ${API_BASE_URL}. Confira se o backend está em execução.`);
  }
  const payload: unknown = await response.json().catch(() => null);
  if (!response.ok) {
    if (response.status === 401) clearAccessToken();
    throw new Error(readableDetail(payload, response.status));
  }
  return payload as T;
}

export function getApiHealth(signal?: AbortSignal): Promise<ApiHealth> { return request("/health", { signal }); }
export function getCourses(filters: CourseFilters = {}): Promise<CourseList> {
  const params = new URLSearchParams({ limit: "50", offset: "0" });
  if (filters.categoria) params.set("categoria", filters.categoria);
  if (filters.nivel) params.set("nivel", filters.nivel);
  if (filters.tag) params.append("tag", filters.tag);
  return request(`/courses?${params.toString()}`);
}
export function getCourse(id: string): Promise<Course> { return request(`/courses/${encodeURIComponent(id)}`); }
export function registerUser(input: RegisterInput): Promise<UserProfile> {
  return request("/auth/register", { method: "POST", body: JSON.stringify(input) });
}
export function loginUser(email: string, senha: string): Promise<{ access_token: string; token_type: string }> {
  return request("/auth/login", { method: "POST", body: JSON.stringify({ email, senha }) });
}
function authenticatedHeaders(): HeadersInit {
  const token = getAccessToken();
  if (!token) throw new Error("Sua sessão terminou. Entre novamente para continuar.");
  return { Authorization: `Bearer ${token}` };
}
export function getMyProfile(): Promise<UserProfile> {
  return request("/users/me", { headers: authenticatedHeaders() });
}
export function updateMyProfile(input: { interesses: string[]; objetivos_aprendizagem: string[] }): Promise<UserProfile> {
  return request("/users/me", { method: "PATCH", headers: authenticatedHeaders(), body: JSON.stringify(input) });
}

export function getMyInteractionHistory(offset = 0, limit = 20): Promise<InteractionHistory> {
  const params = new URLSearchParams({ limit: String(limit), offset: String(offset) });
  return request(`/interactions?${params.toString()}`, { headers: authenticatedHeaders() });
}
export function getMyRecommendations(limit = 10): Promise<RecommendationList> {
  const params = new URLSearchParams({ limit: String(limit) });
  return request(`/recommendations?${params.toString()}`, { headers: authenticatedHeaders() });
}
export function generateMyAIRecommendations(limit = 10): Promise<RecommendationList> {
  const params = new URLSearchParams({ limit: String(limit) });
  return request(`/recommendations/generate?${params.toString()}`, {
    method: "POST",
    headers: authenticatedHeaders(),
  });
}
export function createLearningPath(input: { objetivo: string; limite_cursos: number }): Promise<LearningPath> {
  return request("/learning-paths", {
    method: "POST",
    headers: authenticatedHeaders(),
    body: JSON.stringify(input),
  });
}
export function getLearningPaths(offset = 0, limit = 20): Promise<LearningPathList> {
  const params = new URLSearchParams({ limit: String(limit), offset: String(offset) });
  return request(`/learning-paths?${params.toString()}`, { headers: authenticatedHeaders() });
}
export function getLearningPath(id: string): Promise<LearningPath> {
  return request(`/learning-paths/${encodeURIComponent(id)}`, { headers: authenticatedHeaders() });
}
