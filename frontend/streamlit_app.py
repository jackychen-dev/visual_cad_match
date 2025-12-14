from __future__ import annotations

import json
import os
from typing import Any

import pandas as pd
import requests
import streamlit as st


def get_backend_url() -> str:
    return os.environ.get("BACKEND_URL", "http://localhost:8000").rstrip("/")


def call_health(base_url: str) -> tuple[bool, dict[str, Any] | None, str | None]:
    try:
        resp = requests.get(f"{base_url}/health", timeout=5)
        resp.raise_for_status()
        return True, resp.json(), None
    except Exception as exc:
        return False, None, str(exc)


def call_list_subassemblies(base_url: str) -> tuple[list[str], str | None]:
    try:
        resp = requests.get(f"{base_url}/subassemblies", timeout=10)
        resp.raise_for_status()
        data = resp.json()
        ids = [row["internal_id"] for row in data]
        return ids, None
    except Exception as exc:
        return [], str(exc)


def call_components(base_url: str, subassembly_id: str) -> tuple[pd.DataFrame, str | None]:
    try:
        resp = requests.get(f"{base_url}/subassemblies/{subassembly_id}/components", timeout=10)
        resp.raise_for_status()
        rows = resp.json()
        return pd.DataFrame(rows), None
    except Exception as exc:
        return pd.DataFrame(), str(exc)


def call_match(base_url: str, image_bytes: bytes, filename: str) -> tuple[dict[str, Any] | None, str | None]:
    try:
        files = {"image": (filename, image_bytes, "application/octet-stream")}
        resp = requests.post(f"{base_url}/match", files=files, timeout=30)
        resp.raise_for_status()
        return resp.json(), None
    except Exception as exc:
        return None, str(exc)


st.set_page_config(page_title="Visual BOM Lookup", layout="wide")
st.title("Visual BOM Lookup (POC)")

base_url = get_backend_url()
st.caption(f"Backend: {base_url}")

ok, health_json, health_err = call_health(base_url)
if ok:
    st.success("Backend connection: OK")
    st.json(health_json)
else:
    st.error("Backend connection: FAILED")
    st.code(health_err or "Unknown error")

st.divider()

# Initialize session state for match results
if "match_result" not in st.session_state:
    st.session_state.match_result = None
if "match_error" not in st.session_state:
    st.session_state.match_error = None

col_left, col_right = st.columns([1, 1])

with col_left:
    st.subheader("Upload Photo")
    upload = st.file_uploader("Upload a station photo", type=["jpg", "jpeg", "png"])
    if upload is not None:
        st.image(upload, caption="Uploaded photo", use_container_width=True)
        img_bytes = upload.getvalue()
        if st.button("Run match"):
            result, err = call_match(base_url, img_bytes, upload.name)
            st.session_state.match_result = result
            st.session_state.match_error = err

with col_right:
    st.subheader("Match Results")
    
    if st.session_state.match_error:
        st.error("Match request failed")
        st.code(st.session_state.match_error)
    elif st.session_state.match_result:
        st.success("Match found!")
        
        # Show top matches with reference images
        top_matches = st.session_state.match_result.get("top_matches", [])
        if top_matches:
            for i, match in enumerate(top_matches[:3]):  # Show top 3
                internal_id = match.get("internal_id") or match.get("subassembly_id")
                score = match["score"]
                
                st.write(f"**{i+1}. {internal_id}** — Score: {score:.2%}")
                
                # Load and display the reference image
                ref_image_path = f"../data/subassemblies/{internal_id}.jpg"
                try:
                    st.image(ref_image_path, caption=f"Reference: {internal_id}", width=300)
                except Exception:
                    st.caption(f"(Reference image not found: {ref_image_path})")               

                # Fetch and display components for this match
                components_df, comp_err = call_components(base_url, internal_id)
                if not components_df.empty:
                    st.write("**Components:**")
                    st.dataframe(components_df, use_container_width=True)
                elif comp_err:
                    st.caption(f"Could not load components: {comp_err}")
                
                st.divider()  # Visual separator between matches
        else:
            st.warning("No matches found")
        # Show raw JSON for debugging
        with st.expander("Raw JSON response"):
            st.code(json.dumps(st.session_state.match_result, indent=2))
    else:
        st.caption("Upload a photo and click 'Run match' to see results here.")


