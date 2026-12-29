from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="PPI | La Tienda de Luisa y Federico",
    page_icon="🛒",
    layout="wide",
)

# Evita modo oscuro / pantalla negra en Streamlit y en el contenedor del iframe
st.markdown(
    """
    <style>
        :root { color-scheme: light; }
        .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stHeader"] {
            background-color: #ffde59 !important;
            color: #1f1b38 !important;
        }
        .block-container {
            padding-top: 1.2rem;
            padding-bottom: 2rem;
            max-width: 1120px;
        }
        iframe {
            color-scheme: light;
            background-color: #ffde59 !important;
            border-radius: 24px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

BASE_DIR = Path(__file__).resolve().parent
HTML_PATH = BASE_DIR / "la_tienda_de_luisa_y_federico.html"

if HTML_PATH.exists():
    html_content = HTML_PATH.read_text(encoding="utf-8")
    components.html(html_content, height=2300, scrolling=True)
else:
    st.error(
        "No se encontró `la_tienda_de_luisa_y_federico.html` en la misma carpeta "
        "que `tienda_luisa_federico.py`."
    )