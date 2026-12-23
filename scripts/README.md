# Scripts — CLI Utilities

## `scripts/match_cli.py`
Utilitas CLI untuk mengevaluasi kecocokan teks CV (atau file `.txt`) terhadap deskripsi pekerjaan secara langsung menggunakan `all-MiniLM-L6-v2` dan `models/resume_job_matcher.onnx`.

### Penggunaan (PowerShell)
```powershell
.\backend\.venv\Scripts\python.exe scripts\match_cli.py --cv "ML Engineer with Python, PyTorch, ONNX, Docker" --job "Looking for ML Engineer with Python, PyTorch, Kubernetes"
.\backend\.venv\Scripts\python.exe scripts\match_cli.py --cv cv.txt --job job.txt --json
```
