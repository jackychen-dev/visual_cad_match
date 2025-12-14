### visual_cad_match

Proof of concept scaffold for a "Visual BOM Lookup" workflow:

- FastAPI backend with placeholder match endpoint and metadata API
- Streamlit frontend that calls the backend and displays results
- Data folder for subassembly reference images and an Excel metadata database

No ML inference is implemented yet. The code includes TODOs for detection and matching.

## Quickstart

### Backend

From `backend/`:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend

From `frontend/`:

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```


