"""S1 Body Systems review game - Streamlit wrapper.

The game itself is the single web page index.html. This file only shows that
page full-screen inside Streamlit. Pictures are served by Streamlit from the
static/ folder (switched on in .streamlit/config.toml).
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Siostaman na Bodhaige", layout="wide")

# Hide Streamlit's own header and padding so the game fills the screen.
st.markdown(
    """
    <style>
      header[data-testid="stHeader"], footer, #MainMenu,
      div[data-testid="stToolbar"], div[data-testid="stDecoration"] {display: none !important;}
      .block-container, div[data-testid="stMainBlockContainer"] {padding: 0 !important; max-width: 100% !important;}
      div[data-testid="stAppViewContainer"], section.main, div[data-testid="stMain"] {overflow: hidden !important;}
      iframe {height: 100vh !important; height: 100dvh !important; width: 100% !important; border: 0; display: block;}
      div[data-testid="stVerticalBlock"] {gap: 0 !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

page = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
# Inside Streamlit the pictures live at app/static/...
page = page.replace("static/images/", "app/static/images/")

components.html(page, height=900, scrolling=True)
