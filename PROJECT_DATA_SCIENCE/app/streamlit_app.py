import sys
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(APP_DIR))          # lets pages do "import adapt"

st.set_page_config(page_title="AgroRestore AI", page_icon="🌱", layout="wide")

# (file inside app_pages, menu title, icon)
PAGES = [
    ("overview.py",         "Overview",         "🏠"),
    ("explore.py",          "Explore data",     "🔎"),
    ("models.py",           "Models",           "🤖"),
    ("opportunity_map.py",  "Opportunity map",  "🗺️"),
    ("interactive_map.py",  "Interactive map",  "🛰️"),
    ("new_region.py",       "New region",       "📍"),
    ("cost_return.py",      "Cost & return",    "💰"),
]

pages = [
    st.Page(f"app_pages/{fname}", title=title, icon=icon)
    for fname, title, icon in PAGES
    if (APP_DIR / "app_pages" / fname).exists()
]

if not pages:
    st.error("No pages found in app/app_pages/.")
    st.stop()

st.sidebar.markdown("### 🌱 AgroRestore AI")
st.navigation(pages).run()
