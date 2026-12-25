from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# Configuración básica de la página en Streamlit
st.set_page_config(
    page_title="Jarrón Sostenible — Sólidos de Revolución (PPI)",
    page_icon="🏺",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Oculta los márgenes y encabezados innecesarios de Streamlit
# para que el tablero verde ocupe todo el espacio disponible
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 0.5rem;
            padding-bottom: 0.5rem;
            padding-left: 0.5rem;
            padding-right: 0.5rem;
            max-width: 100%;
        }
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

# Busca el archivo HTML del Canvas en la misma carpeta que app.py
html_path = Path(__file__).parent / "jarron_sostenible_ppi.html"

if html_path.exists():
    html_content = html_path.read_text(encoding="utf-8")
    # Renderiza el recurso interactivo completo con scroll habilitado
    components.html(html_content, height=920, scrolling=True)
else:
    st.error(
        "No se encontró el archivo 'jarron_sostenible_ppi.html'. "
        "Asegúrate de guardarlo en la misma carpeta que 'app.py'."
    )