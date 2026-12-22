import re
from typing import List, Set

# Curated technical, data, engineering, product, and business skill lexicon
KNOWN_SKILLS = {
    "python", "java", "javascript", "typescript", "c++", "c#", "go", "golang", "rust", "php", "ruby", "scala", "r",
    "sql", "postgresql", "mysql", "mongodb", "redis", "elasticsearch", "bigquery", "snowflake", "sqlite",
    "react", "reactjs", "next.js", "nextjs", "vue", "angular", "svelte", "html", "css", "tailwind", "node.js", "nodejs",
    "fastapi", "django", "flask", "spring boot", "express", "graphql", "rest api", "microservices",
    "pytorch", "tensorflow", "scikit-learn", "sklearn", "keras", "xgboost", "lightgbm", "onnx", "hugging face",
    "nlp", "computer vision", "machine learning", "deep learning", "llm", "rag", "langchain", "mlops", "mlflow",
    "pandas", "numpy", "scipy", "spark", "pyspark", "airflow", "dbt", "kafka", "etl", "data warehouse",
    "tableau", "power bi", "looker", "excel", "statistics", "a/b testing", "data analysis", "data science",
    "docker", "kubernetes", "aws", "gcp", "azure", "terraform", "ci/cd", "github actions", "linux", "git",
    "agile", "scrum", "jira", "figma", "product management", "ui/ux", "testing", "pytest", "jest", "playwright",
    "cybersecurity", "networking", "devops", "sre", "cloud", "api", "backend", "frontend", "full-stack",
}


def clean_text(s: str) -> str:
    if not s:
        return ""
    s = re.sub(r"https?://\S+", " ", str(s))
    s = re.sub(r"\s+", " ", s).strip()
    return s


def extract_skills_from_text(text: str) -> List[str]:
    low = text.lower()
    found: Set[str] = set()
    for skill in KNOWN_SKILLS:
        # Match whole word / phrase boundaries safely (handles c++, c#, node.js, ci/cd)
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, low):
            found.add(skill)
    return sorted(found)


def normalize_skill_list(skills: List[str] | None, fallback_text: str) -> List[str]:
    if skills:
        cleaned = sorted({s.strip().lower() for s in skills if s and s.strip()})
        if cleaned:
            return cleaned
    return extract_skills_from_text(fallback_text)
