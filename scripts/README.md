# Scripts — CLI Utilities

## `scripts/match_cli.py`
Utilitas baris perintah untuk mengevaluasi kecocokan CV (teks langsung atau file `.txt`) terhadap deskripsi pekerjaan menggunakan `all-MiniLM-L6-v2` dan `models/resume_job_matcher.onnx` tanpa perlu menjalankan server FastAPI.

### Penggunaan (PowerShell)
```powershell
# Input teks langsung
.\backend\.venv\Scripts\python.exe scripts\match_cli.py --cv "ML Engineer with Python, PyTorch, ONNX, Docker" --job "Looking for ML Engineer with Python, PyTorch, Kubernetes"

# Input file .txt dengan output JSON mentah
.\backend\.venv\Scripts\python.exe scripts\match_cli.py --cv cv.txt --job job.txt --json
```
* **Keamanan:** Membaca file lokal secara *read-only* dan tidak mengirim teks ke luar mesin lokal.
