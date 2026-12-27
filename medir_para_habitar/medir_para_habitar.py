from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# Configuración básica de la página en Streamlit
st.set_page_config(
    page_title="Medir para habitar — Trigonometría (PPI)",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Oculta márgenes y encabezados innecesarios de Streamlit
# y fuerza un fondo claro para evitar pantallas en negro en modo oscuro
st.markdown(
    """
    <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
            background-color: #d3d3d3 !important;
            color: #1f2020 !important;
        }
        .block-container {
            padding-top: 0.25rem;
            padding-bottom: 0.25rem;
            padding-left: 0.25rem;
            padding-right: 0.25rem;
            max-width: 100%;
            background-color: #d3d3d3 !important;
        }
        iframe {
            background-color: #e6e6e6 !important;
            color-scheme: light !important;
        }
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

# Busca el archivo HTML en la misma carpeta que este script
html_path = Path(__file__).parent / "medir_para_habitar.html"

if html_path.exists():
    try:
        html_content = html_path.read_text(encoding="utf-8")
        # Renderiza el recurso interactivo completo con scroll habilitado
        components.html(html_content, height=960, scrolling=True)
    except Exception as exc:
        st.error(f"Ocurrió un error al cargar 'medir_para_habitar.html': {exc}")
else:
    st.error(
        "No se encontró el archivo 'medir_para_habitar.html'. "
        "Asegúrate de guardarlo en la misma carpeta que 'medir_para_habitar.py'."
    )