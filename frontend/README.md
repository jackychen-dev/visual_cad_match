### Visual BOM Lookup UI (Frontend)

This is a Streamlit frontend for the Visual BOM Lookup proof of concept.

## Run locally

From `frontend/`:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Configure backend URL

Set `BACKEND_URL` to point at the FastAPI server:

```bash
export BACKEND_URL="http://localhost:8000"
```


