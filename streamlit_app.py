"""Md. Sajedul Islam - personal website, served on Streamlit Community Cloud.

The site itself is index.html. This app inlines its images, makes links work
inside Streamlit's frame, and shows the page full-screen.
"""
import base64
import mimetypes
import re
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent

st.set_page_config(
    page_title="Md. Sajedul Islam",
    page_icon="photo.jpg",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit's own header, footer and padding so only the website shows.
st.markdown(
    """
    <style>
      #MainMenu, header, footer, [data-testid="stToolbar"],
      [data-testid="stDecoration"], [data-testid="stStatusWidget"] {display:none !important;}
      .block-container, [data-testid="stMainBlockContainer"] {padding:0 !important; max-width:100% !important;}
      [data-testid="stMain"], [data-testid="stAppViewContainer"] > .main {padding:0 !important;}
      [data-testid="stVerticalBlock"] {gap:0 !important;}
      [data-testid="stElementContainer"]:has(> [data-testid="stMarkdown"]) {display:none !important;}
      iframe {display:block; width:100%; height:100vh !important; border:0;}
    </style>
    """,
    unsafe_allow_html=True,
)


def data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


# Inside Streamlit's frame: open outside links in a new tab, and scroll
# in-page links (#projects, #contact ...) instead of reloading.
LINK_FIX = """
<script>
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('a[href]');
  if (!a) return;
  var href = a.getAttribute('href');
  if (href.charAt(0) === '#') {
    e.preventDefault();
    var t = href.length > 1 && document.getElementById(href.slice(1));
    if (t) t.scrollIntoView({behavior: 'smooth', block: 'start'});
  } else if (!a.target) {
    a.target = '_blank';
    a.rel = 'noopener';
  }
}, true);
</script>
"""


@st.cache_data
def build_page() -> str:
    html = (ROOT / "index.html").read_text(encoding="utf-8")

    def inline(match: re.Match) -> str:
        name = match.group(2)
        f = ROOT / name
        return f'{match.group(1)}="{data_uri(f)}"' if f.exists() else match.group(0)

    html = re.sub(r'(src|href)="([\w\-.]+\.(?:jpg|jpeg|png|webp|gif|svg))"', inline, html)
    return html.replace("</body>", LINK_FIX + "</body>", 1)


# A fixed, screen-tall frame keeps the sticky menu and chat button in view.
st.iframe(build_page(), height=900)
