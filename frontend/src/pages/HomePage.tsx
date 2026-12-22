import { Navbar } from "../components/Navbar";
import { MetricsBar } from "../components/MetricsBar";
import { MatchStudio } from "../components/MatchStudio";
import { useMatcher } from "../hooks/useMatcher";

export function HomePage() {
  const { health, metrics, result, loading, error, runMatch } = useMatcher();

  return (
    <div className="min-h-screen">
      <Navbar health={health} />
      <main className="mx-auto max-w-6xl space-y-6 px-4 py-6">
        <MetricsBar metrics={metrics} />
        {error && (
          <div className="rounded-xl border border-rose-500/40 bg-rose-500/10 px-4 py-3 text-sm text-rose-200">
            {error}
          </div>
        )}
        <MatchStudio result={result} loading={loading} onMatch={runMatch} />
      </main>
    </div>
  );
}
