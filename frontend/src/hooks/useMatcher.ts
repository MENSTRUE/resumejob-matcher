import { useEffect, useState } from "react";
import { api } from "../services/api";
import type { HealthResponse, MatchPayload, MatchResponse, MetricsSummary } from "../types/api";

export function useMatcher() {
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [metrics, setMetrics] = useState<MetricsSummary | null>(null);
  const [result, setResult] = useState<MatchResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([api.health(), api.metrics()])
      .then(([h, m]) => {
        setHealth(h);
        setMetrics(m);
      })
      .catch(() => setHealth(null));
  }, []);

  const runMatch = async (payload: MatchPayload) => {
    setLoading(true);
    setError(null);
    try {
      const res = await api.match(payload);
      setResult(res);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Failed to evaluate CV-Job match");
    } finally {
      setLoading(false);
    }
  };

  return { health, metrics, result, loading, error, runMatch };
}
