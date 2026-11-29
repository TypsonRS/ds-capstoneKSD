import sys
import runpy
import traceback
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(APP_DIR))

st.set_page_config(page_title="AgroRestore AI", page_icon="🌱", layout="wide")

PAGES = [
    ("overview.py",         "Overview",         "🏠"),
    ("explore.py",          "Explore data",     "🔎"),
    ("models.py",           "Models",           "🤖"),
    ("opportunity_map.py",  "Opportunity map",  "🗺️"),
    ("interactive_map.py",  "Interactive map",  "🛰️"),
    ("new_region.py",       "New region",       "📍"),
    ("cost_return.py",      "Cost & return",    "💰"),
]
ENTRY_NAMES = ("render", "show", "main", "app", "page", "run", "display")


def make_runner(path: Path):
    def runner():
        try:
            ns = runpy.run_path(str(path), run_name="__main__")
            # If the file only DEFINES a function and the script drew nothing, call it.
            if not st.session_state.get(f"_drawn_{path.name}"):
                for name in ENTRY_NAMES:
                    fn = ns.get(name)
                    if callable(fn) and getattr(fn, "__module__", None) in (None, "__main__", path.stem):
                        st.session_state[f"_drawn_{path.name}"] = True
                        fn()
                        break
        except Exception:
            st.error(f"Error in {path.name}")
            st.code(traceback.format_exc())
    runner.__name__ = path.stem
    return runner


pages = []
for fname, title, icon in PAGES:
    p = APP_DIR / "app_pages" / fname
    if p.exists():
        pages.append(st.Page(make_runner(p), title=title, icon=icon))

st.sidebar.markdown("### 🌱 AgroRestore AI")

if not pages:
    st.error(f"No page files found in {APP_DIR / 'app_pages'}")
    st.write("Files seen:", [x.name for x in (APP_DIR / "app_pages").glob("*")]
             if (APP_DIR / "app_pages").exists() else "folder missing")
    st.stop()

st.navigation(pages).run()
