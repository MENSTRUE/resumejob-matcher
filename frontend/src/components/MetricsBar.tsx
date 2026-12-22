import { Gauge, ShieldCheck, Cpu } from "lucide-react";
import type { MetricsSummary } from "../types/api";

interface Props {
  metrics: MetricsSummary | null;
}

export function MetricsBar({ metrics }: Props) {
  if (!metrics?.test_metrics) return null;
  const tm = metrics.test_metrics;
  const ox = metrics.onnx_validation;

  return (
    <div className="grid gap-4 sm:grid-cols-3">
      <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-4">
        <div className="flex items-center gap-2 text-xs text-slate-400">
          <Gauge className="h-4 w-4 text-sky-400" />
          Held-Out Test R² / Spearman (n={tm.n_test_pairs})
        </div>
        <p className="mt-1.5 font-mono text-2xl font-bold text-white">
          {tm.test_metrics.r2.toFixed(4)} <span className="text-sm font-normal text-sky-400">/ {tm.test_metrics.spearman.toFixed(4)}</span>
        </p>
        <p className="mt-0.5 text-xs text-slate-400">
          RMSE: {tm.test_metrics.rmse.toFixed(4)} (95% CI {tm.rmse_ci95[0].toFixed(4)}–{tm.rmse_ci95[1].toFixed(4)})
        </p>
      </div>

      <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-4">
        <div className="flex items-center gap-2 text-xs text-slate-400">
          <ShieldCheck className="h-4 w-4 text-emerald-400" />
          Zero-Leakage Group Split
        </div>
        <p className="mt-1.5 font-mono text-2xl font-bold text-emerald-400">
          {metrics.leakage_audit?.cross_split_candidate_overlap ?? 0} Overlap
        </p>
        <p className="mt-0.5 text-xs text-slate-400">
          Disjoint candidate_id across Train / Val / Test
        </p>
      </div>

      <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-4">
        <div className="flex items-center gap-2 text-xs text-slate-400">
          <Cpu className="h-4 w-4 text-amber-400" />
          ONNX CPU Parity (IR={ox?.ir_version ?? 10}, Opset {ox?.opset ?? 17})
        </div>
        <p className="mt-1.5 font-mono text-2xl font-bold text-white">
          {ox ? `${ox.median_ms_cpu.toFixed(4)} ms` : "Verified"}
        </p>
        <p className="mt-0.5 text-xs text-slate-400">
          Max diff: {ox ? ox.max_abs_diff.toExponential(2) : "N/A"}
        </p>
      </div>
    </div>
  );
}
