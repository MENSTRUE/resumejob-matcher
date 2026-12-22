import { useState } from "react";
import { Sparkles, CheckCircle2, XCircle, Download, Clock, Info } from "lucide-react";
import type { MatchPayload, MatchResponse } from "../types/api";

const PRESETS: { label: string; data: MatchPayload }[] = [
  {
    label: "ML Engineer (Strong Match)",
    data: {
      cv_text:
        "Machine Learning Engineer with 4 years experience building NLP and tabular ML pipelines using Python, PyTorch, scikit-learn, ONNX, FastAPI, Docker, SQL, and AWS. Deployed low-latency inference APIs.",
      job_text:
        "We are hiring a Machine Learning Engineer to build and deploy production ML models. Requirements: Python, PyTorch, ONNX, FastAPI, Docker, Kubernetes, SQL, and CI/CD.",
      target_position: "Machine Learning Engineer",
      job_title: "Senior Machine Learning Engineer",
      years_experience: 4,
      years_required: 3,
      cv_education: "Bachelor of Computer Science",
      job_education: "Bachelor in Computer Science or related field",
      cv_category: "ENGINEERING",
      job_category: "ENGINEERING",
    },
  },
  {
    label: "Career Switch (Skill Gap)",
    data: {
      cv_text:
        "Junior Data Analyst with 1 year experience in Excel, SQL, Tableau, and basic Python scripts for monthly sales reporting.",
      job_text:
        "Senior Data Engineer needed to architect real-time streaming pipelines using Spark, Kafka, Airflow, dbt, Snowflake, AWS, Docker, and Python.",
      target_position: "Data Analyst",
      job_title: "Senior Data Engineer",
      years_experience: 1,
      years_required: 5,
      cv_education: "Bachelor of Economics",
      job_education: "Bachelor in Computer Science or Data Engineering",
      cv_category: "ANALYTICS",
      job_category: "ENGINEERING",
    },
  },
];

interface Props {
  result: MatchResponse | null;
  loading: boolean;
  onMatch: (payload: MatchPayload) => void;
}

export function MatchStudio({ result, loading, onMatch }: Props) {
  const [form, setForm] = useState<MatchPayload>(PRESETS[0].data);

  const exportJson = () => {
    if (!result) return;
    const blob = new Blob([JSON.stringify(result, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "resume_job_match_report.json";
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap gap-2">
          {PRESETS.map((p) => (
            <button
              key={p.label}
              type="button"
              onClick={() => {
                setForm(p.data);
                onMatch(p.data);
              }}
              className="rounded-lg border border-slate-700 bg-slate-800/70 px-3 py-1.5 text-xs font-medium text-slate-200 transition hover:border-sky-500/60 hover:text-white"
            >
              Preset: {p.label}
            </button>
          ))}
        </div>
        <span className="inline-flex items-center gap-1.5 text-xs text-slate-400">
          <Info className="h-3.5 w-3.5 text-sky-400" />
          Applicant self-check tool (not automated hiring)
        </span>
      </div>

      <div className="grid gap-5 lg:grid-cols-2">
        <div className="space-y-3 rounded-2xl border border-slate-800 bg-slate-900/70 p-5">
          <h2 className="text-sm font-semibold text-white">1. Candidate CV / Resume</h2>
          <div className="grid grid-cols-2 gap-3">
            <input
              type="text"
              value={form.target_position}
              onChange={(e) => setForm({ ...form, target_position: e.target.value })}
              placeholder="Target Position"
              className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-xs text-white focus:border-sky-500 focus:outline-none"
            />
            <input
              type="number"
              min={0}
              max={40}
              value={form.years_experience}
              onChange={(e) => setForm({ ...form, years_experience: Number(e.target.value) })}
              placeholder="Years Exp"
              className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-xs text-white focus:border-sky-500 focus:outline-none"
            />
          </div>
          <textarea
            rows={6}
            value={form.cv_text}
            onChange={(e) => setForm({ ...form, cv_text: e.target.value })}
            placeholder="Paste your CV summary, skills, and experience..."
            className="w-full rounded-xl border border-slate-700 bg-slate-950 p-3 font-mono text-xs text-slate-100 focus:border-sky-500 focus:outline-none"
          />
        </div>

        <div className="space-y-3 rounded-2xl border border-slate-800 bg-slate-900/70 p-5">
          <h2 className="text-sm font-semibold text-white">2. Target Job Description</h2>
          <div className="grid grid-cols-2 gap-3">
            <input
              type="text"
              value={form.job_title}
              onChange={(e) => setForm({ ...form, job_title: e.target.value })}
              placeholder="Job Title"
              className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-xs text-white focus:border-emerald-500 focus:outline-none"
            />
            <input
              type="number"
              min={0}
              max={40}
              value={form.years_required}
              onChange={(e) => setForm({ ...form, years_required: Number(e.target.value) })}
              placeholder="Years Required"
              className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-xs text-white focus:border-emerald-500 focus:outline-none"
            />
          </div>
          <textarea
            rows={6}
            value={form.job_text}
            onChange={(e) => setForm({ ...form, job_text: e.target.value })}
            placeholder="Paste the job description & required skills..."
            className="w-full rounded-xl border border-slate-700 bg-slate-950 p-3 font-mono text-xs text-slate-100 focus:border-emerald-500 focus:outline-none"
          />
        </div>
      </div>

      <div className="flex flex-wrap gap-3">
        <button
          type="button"
          disabled={loading || form.cv_text.trim().length < 10 || form.job_text.trim().length < 10}
          onClick={() => onMatch(form)}
          className="inline-flex items-center gap-2 rounded-xl bg-sky-500 px-5 py-2.5 text-sm font-semibold text-slate-950 transition hover:bg-sky-400 disabled:opacity-50"
        >
          <Sparkles className="h-4 w-4" />
          {loading ? "Computing Embeddings + ONNX Score..." : "Analyze CV–Job Match"}
        </button>

        {result && (
          <button
            type="button"
            onClick={exportJson}
            className="inline-flex items-center gap-2 rounded-xl border border-slate-700 bg-slate-800 px-4 py-2.5 text-sm font-medium text-slate-200 hover:bg-slate-700"
          >
            <Download className="h-4 w-4" />
            Export JSON Report
          </button>
        )}
      </div>

      {result && (
        <div className="space-y-5 rounded-2xl border border-slate-800 bg-slate-900/70 p-6">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex items-center gap-3">
              <span className="font-mono text-3xl font-bold text-white">{result.match_percentage}%</span>
              <span
                className={`rounded-full px-3 py-1 text-xs font-semibold uppercase ${
                  result.match_band === "strong_match"
                    ? "bg-emerald-500/15 text-emerald-300 ring-1 ring-emerald-500/40"
                    : result.match_band === "moderate_match"
                    ? "bg-amber-500/15 text-amber-300 ring-1 ring-amber-500/40"
                    : "bg-rose-500/15 text-rose-300 ring-1 ring-rose-500/40"
                }`}
              >
                {result.match_band.replace("_", " ")}
              </span>
            </div>
            <span className="inline-flex items-center gap-1 font-mono text-xs text-slate-400">
              <Clock className="h-3.5 w-3.5 text-sky-400" />
              End-to-End: {result.latency_ms} ms
            </span>
          </div>

          <div className="grid gap-4 md:grid-cols-2">
            <div className="rounded-xl border border-slate-800 bg-slate-950/70 p-4">
              <p className="mb-2 flex items-center gap-1.5 text-xs font-semibold text-emerald-400">
                <CheckCircle2 className="h-4 w-4" /> Matched Skills ({result.matched_skills.length}) · Coverage {result.skill_coverage_pct}%
              </p>
              <div className="flex flex-wrap gap-1.5">
                {result.matched_skills.length ? (
                  result.matched_skills.map((s) => (
                    <span key={s} className="rounded-md bg-emerald-500/15 px-2 py-0.5 font-mono text-xs text-emerald-300">
                      {s}
                    </span>
                  ))
                ) : (
                  <span className="text-xs text-slate-500">No overlapping keywords detected.</span>
                )}
              </div>
            </div>

            <div className="rounded-xl border border-slate-800 bg-slate-950/70 p-4">
              <p className="mb-2 flex items-center gap-1.5 text-xs font-semibold text-rose-400">
                <XCircle className="h-4 w-4" /> Missing Keywords ({result.missing_skills.length})
              </p>
              <div className="flex flex-wrap gap-1.5">
                {result.missing_skills.length ? (
                  result.missing_skills.map((s) => (
                    <span key={s} className="rounded-md bg-rose-500/15 px-2 py-0.5 font-mono text-xs text-rose-300">
                      {s}
                    </span>
                  ))
                ) : (
                  <span className="text-xs text-emerald-400">All detected job keywords are covered!</span>
                )}
              </div>
            </div>
          </div>

          <div className="rounded-xl border border-sky-500/30 bg-sky-500/10 p-4 text-xs text-sky-100">
            <p className="mb-1.5 font-semibold text-sky-300">Actionable Tailoring Recommendations:</p>
            <ul className="list-disc space-y-1 pl-4">
              {result.recommendations.map((r) => (
                <li key={r}>{r}</li>
              ))}
            </ul>
          </div>

          <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
            {[
              ["SBERT Cosine", result.feature_breakdown.sbert_cosine],
              ["Title Cosine", result.feature_breakdown.title_sbert_cosine],
              ["TF-IDF Cosine", result.feature_breakdown.tfidf_cosine],
              ["Exp Gap (yrs)", result.feature_breakdown.exp_gap],
            ].map(([lbl, val]) => (
              <div key={String(lbl)} className="rounded-lg bg-slate-950/70 p-2.5">
                <p className="text-[11px] text-slate-400">{lbl}</p>
                <p className="font-mono text-sm font-semibold text-slate-200">{val}</p>
              </div>
            ))}
          </div>

          <p className="text-[11px] text-slate-500">{result.disclaimer}</p>
        </div>
      )}
    </div>
  );
}
