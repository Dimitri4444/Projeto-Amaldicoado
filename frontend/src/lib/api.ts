export type ApiHealth = { sistema: string; status: string };
export type Course = {
  _id: string; titulo: string; descricao: string; categoria: string;
  nivel: "iniciante" | "intermediario" | "avancado"; tags: string[];
  carga_horaria_horas: number; idioma: string; url: string | null; demonstracao: boolean;
};
export type CourseList = { items: Course[]; total: number; limit: number; offset: number };
export type UserProfile = {
  _id: string; nome: string; email: string; interesses: string[];
  objetivos_aprendizagem: string[]; criado_em: string;
};
export type CourseFilters = { categoria?: string; nivel?: string; tag?: string };
export const API_BASE_URL = (process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000").replace(/\/$/, "");

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...init, headers: { "Content-Type": "application/json", ...init?.headers }, cache: "no-store",
  });
  const payload: unknown = await response.json().catch(() => null);
  if (!response.ok) {
    const detail = typeof payload === "object" && payload !== null && "detail" in payload
      ? String(payload.detail) : `A API respondeu com status ${response.status}.`;
    throw new Error(detail);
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
export function registerUser(input: { nome: string; email: string; senha: string; interesses: string[]; objetivos_aprendizagem: string[] }): Promise<UserProfile> {
  return request("/auth/register", { method: "POST", body: JSON.stringify(input) });
}
export function loginUser(email: string, senha: string): Promise<{ access_token: string; token_type: string }> {
  return request("/auth/login", { method: "POST", body: JSON.stringify({ email, senha }) });
}
export function getMyProfile(token: string): Promise<UserProfile> {
  return request("/users/me", { headers: { Authorization: `Bearer ${token}` } });
}
export function updateMyProfile(token: string, input: { interesses?: string[]; objetivos_aprendizagem?: string[] }): Promise<UserProfile> {
  return request("/users/me", { method: "PATCH", headers: { Authorization: `Bearer ${token}` }, body: JSON.stringify(input) });
}
