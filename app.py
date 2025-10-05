import streamlit as st
from pathlib import Path
import webbrowser

BASE_DIR = Path(__file__).resolve().parent
HTML_FILE = BASE_DIR / "taskl.html"

st.set_page_config(page_title="Task Tackler Preview", layout="centered")

st.title("Task Tackler — Streamlit Preview")

st.markdown(
    "This Streamlit app displays your existing `taskl.html` without modifying it. You can either preview the HTML inside the app or open the original file in your browser.")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("In-app preview")
    if HTML_FILE.exists():
        html_content = HTML_FILE.read_text(encoding="utf-8")
        # Use unsafe_allow_html to embed raw HTML; we won't change the file, only read it.
        st.components.v1.html(html_content, height=900, scrolling=True)
    else:
        st.error(f"HTML file not found at {HTML_FILE}")

with col2:
    st.subheader("Actions")
    if st.button("Open standalone HTML in default browser"):
        webbrowser.open(str(HTML_FILE.resolve().as_uri()))
        st.write("Opened in your default browser (if permitted).")

    st.markdown("---")
    st.markdown("Notes: This app only reads and embeds `taskl.html`. It does not modify the file.")


# Minimal health endpoint
if st.button("Check HTML readable"):
    try:
        _ = HTML_FILE.read_text(encoding="utf-8")
        st.success("READ_OK: taskl.html loaded successfully")
    except Exception as e:
        st.error(f"READ_ERROR: {e}")
