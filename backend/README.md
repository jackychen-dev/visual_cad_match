### Visual BOM Lookup API (Backend)

This is a FastAPI backend for the Visual BOM Lookup proof of concept.

## Run locally

From `backend/`:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API docs

- Swagger UI: `http://localhost:8000/docs`

## Quick curl examples

- **Health**

```bash
curl http://localhost:8000/health
```

- **Match (placeholder)**

```bash
curl -X POST "http://localhost:8000/match" \
  -H "Content-Type: multipart/form-data" \
  -F "image=@./some_photo.jpg"
```


