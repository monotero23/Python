from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# Configuración básica de la página en Streamlit
st.set_page_config(
    page_title="Jumping Rabbit — Recta Numérica Interactiva",
    page_icon="🐰",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Oculta los márgenes y encabezados innecesarios de Streamlit
# para que el escenario del conejo ocupe toda la pantalla
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 0rem;
            padding-bottom: 0rem;
            padding-left: 0rem;
            padding-right: 0rem;
            max-width: 100%;
        }
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

# Busca el archivo HTML en la misma carpeta que este script
html_path = Path(__file__).parent / "jumping_rabbit.html"

if html_path.exists():
    html_content = html_path.read_text(encoding="utf-8")
    # Renderiza el recurso interactivo completo
    components.html(html_content, height=780, scrolling=False)
else:
    st.error(
        "No se encontró el archivo 'jumping_rabbit.html'. "
        "Asegúrate de guardarlo en la misma carpeta que 'app_jumping_rabbit.py'."
    )