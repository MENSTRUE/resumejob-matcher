import type { HealthResponse, MatchPayload, MatchResponse, MetricsSummary } from "../types/api";

const BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE_URL}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || `HTTP ${res.status}`);
  }
  return res.json();
}

export const api = {
  health: () => request<HealthResponse>("/health"),
  metrics: () => request<MetricsSummary>("/api/v1/metrics"),
  match: (payload: MatchPayload) =>
    request<MatchResponse>("/api/v1/match", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
};
