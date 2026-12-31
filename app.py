"""
app.py — Streamlit Wrapper for Arwin's Minimalist Portfolio
===========================================================
Automatically serves the exact same minimalist portfolio as index.html
(including styles.css, projects-data.js, script.js, suit-cutout.png, and
all images/) so both GitHub Pages and Streamlit Cloud stay 100% in sync.
"""

import base64
import mimetypes
import re
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

BASE_DIR = Path(__file__).parent

st.set_page_config(
    page_title="Arwin — Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def file_to_data_uri(rel_path: str) -> str | None:
    """Encode a local asset file as a base64 data URI."""
    full_path = BASE_DIR / rel_path
    if not full_path.is_file():
        return None
    mime_type, _ = mimetypes.guess_type(str(full_path))
    if full_path.suffix.lower() == ".svg":
        mime_type = "image/svg+xml"
    mime_type = mime_type or "application/octet-stream"
    encoded = base64.b64encode(full_path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


def inline_local_assets(text: str) -> str:
    """Replace local image paths (suit-cutout.png, images/*) with base64 data URIs."""
    pattern = re.compile(
        r'(?P<quote>["\'])(?P<path>(?:suit-cutout\.png|images/[A-Za-z0-9._/-]+\.(?:png|jpg|jpeg|webp|svg|gif)))(?P=quote)'
    )

    def _replace(match: re.Match) -> str:
        rel_path = match.group("path")
        uri = file_to_data_uri(rel_path)
        if not uri:
            return match.group(0)
        q = match.group("quote")
        return f"{q}{uri}{q}"

    return pattern.sub(_replace, text)


@st.cache_data(show_spinner=False)
def build_standalone_html() -> str:
    """Inline CSS, JS, and local images into index.html for Streamlit rendering."""
    html_text = (BASE_DIR / "index.html").read_text(encoding="utf-8")
    css_text = (BASE_DIR / "styles.css").read_text(encoding="utf-8")
    data_js = (BASE_DIR / "projects-data.js").read_text(encoding="utf-8")
    script_js = (BASE_DIR / "script.js").read_text(encoding="utf-8")

    html_text = inline_local_assets(html_text)
    data_js = inline_local_assets(data_js)

    html_text = html_text.replace(
        '<link rel="stylesheet" href="styles.css" />',
        f"<style>\n{css_text}\n</style>",
    )
    html_text = html_text.replace(
        '<script src="projects-data.js"></script>',
        f"<script>\n{data_js}\n</script>",
    )
    html_text = html_text.replace(
        '<script src="script.js"></script>',
        f"<script>\n{script_js}\n</script>",
    )
    return html_text


# Remove Streamlit chrome and make the embedded portfolio fill the full viewport
st.markdown(
    """
    <style>
    html, body, [data-testid="stAppViewContainer"], .stApp {
        margin: 0 !important;
        padding: 0 !important;
        background: #FFFFFF !important;
        overflow: hidden !important;
    }
    #MainMenu, footer, [data-testid="stHeader"], [data-testid="stToolbar"] {
        display: none !important;
    }
    .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    iframe {
        position: fixed !important;
        inset: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        border: none !important;
        display: block !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

components.html(build_standalone_html(), height=900, scrolling=True)
