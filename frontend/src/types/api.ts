export interface MatchPayload {
  cv_text: string;
  job_text: string;
  target_position: string;
  job_title: string;
  years_experience: number;
  years_required: number;
  cv_education: string;
  job_education: string;
  cv_category: string;
  job_category: string;
}

export interface MatchResponse {
  match_score: number;
  match_percentage: number;
  match_band: "strong_match" | "moderate_match" | "needs_tailoring";
  matched_skills: string[];
  missing_skills: string[];
  extra_cv_skills: string[];
  skill_coverage_pct: number;
  feature_breakdown: Record<string, number>;
  recommendations: string[];
  latency_ms: number;
  model_name: string;
  disclaimer: string;
}

export interface HealthResponse {
  status: string;
  model_loaded: boolean;
  champion_model: string;
  onnx_file: string;
  embedding_model: string;
  input_name: string;
  feature_count: number;
}

export interface MetricsSummary {
  test_metrics?: {
    champion_model: string;
    n_test_pairs: number;
    test_metrics: { rmse: number; mae: number; r2: number; spearman: number; pearson: number };
    rmse_ci95: [number, number];
  };
  onnx_validation?: {
    onnx_file: string;
    ir_version: number;
    opset: number;
    max_abs_diff: number;
    median_ms_cpu: number;
    passed: boolean;
  };
  leakage_audit?: {
    cross_split_candidate_overlap: number;
    verified_disjoint: boolean;
  };
}
