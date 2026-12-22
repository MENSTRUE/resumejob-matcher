#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app.inference.engine import ResumeJobMatcherEngine  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Match CV text vs Job description using ONNX CPU + all-MiniLM-L6-v2.")
    parser.add_argument("--cv", required=True, help="CV text or path to .txt file")
    parser.add_argument("--job", required=True, help="Job text or path to .txt file")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    cv_text = Path(args.cv).read_text(encoding="utf-8") if Path(args.cv).exists() else args.cv
    job_text = Path(args.job).read_text(encoding="utf-8") if Path(args.job).exists() else args.job

    engine = ResumeJobMatcherEngine(ROOT / "models")
    engine.load()
    res = engine.match({"cv_text": cv_text, "job_text": job_text})

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Match Score   : {res['match_score']} ({res['match_percentage']}%) [{res['match_band']}]")
        print(f"Skill Coverage: {res['skill_coverage_pct']}% | Latency: {res['latency_ms']} ms")
        print(f"Matched Skills: {', '.join(res['matched_skills']) or '-'}")
        print(f"Missing Skills: {', '.join(res['missing_skills']) or '-'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
