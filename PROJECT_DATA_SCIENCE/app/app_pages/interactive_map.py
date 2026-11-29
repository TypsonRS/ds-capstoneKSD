from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

MAP_HTML = Path(__file__).resolve().parent.parent / "assets" / "interactive_map.html"

st.title("Interactive opportunity map")
st.caption("Switch layers (top-right), choose a basemap, and click anywhere on the map "
           "to see the scores of every model.")


@st.cache_data(show_spinner="Loading map...")
def load_map_html(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")


if not MAP_HTML.exists():
    st.error("Map file not found: app/assets/interactive_map.html. "
             "Build it in the notebook, copy it there, then commit and push.")
    st.stop()

html = load_map_html(str(MAP_HTML))
components.html(html, height=780, scrolling=False)

st.download_button("⬇️ Download the map (HTML)", data=html,
                   file_name="agrorestore_interactive_map.html", mime="text/html")
