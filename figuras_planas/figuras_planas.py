from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# Configuración básica de la página en Streamlit
st.set_page_config(
    page_title="Figuras Planas y Espacios Escolares (PPI)",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Oculta márgenes y encabezados innecesarios de Streamlit
# y fuerza un fondo beige claro para evitar pantallas en negro en modo oscuro
st.markdown(
    """
    <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
            background-color: #eeebe4 !important;
            color: #111111 !important;
        }
        .block-container {
            padding-top: 0.25rem;
            padding-bottom: 0.25rem;
            padding-left: 0.25rem;
            padding-right: 0.25rem;
            max-width: 100%;
            background-color: #eeebe4 !important;
        }
        iframe {
            background-color: #eeebe4 !important;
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
html_path = Path(__file__).parent / "figuras_planas.html"

if html_path.exists():
    try:
        html_content = html_path.read_text(encoding="utf-8")
        # Renderiza el recurso interactivo completo con scroll habilitado
        components.html(html_content, height=960, scrolling=True)
    except Exception as exc:
        st.error(f"Ocurrió un error al cargar 'figuras_planas.html': {exc}")
else:
    st.error(
        "No se encontró el archivo 'figuras_planas.html'. "
        "Asegúrate de guardarlo en la misma carpeta que 'figuras_planas.py'."
    )