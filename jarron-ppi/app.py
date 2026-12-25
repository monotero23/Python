import math
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="PPI | Sólidos de Revolución Sostenibles",
    page_icon="🏺",
    layout="wide",
)

# Estilos base inspirados en la plantilla cálida del cuaderno
st.markdown(
    """
    <style>
        .stApp {
            background-color: #fbf9f3;
            color: #2c3e50;
        }
        .ppi-card {
            background: #ffffff;
            border: 2px solid #e6e0d2;
            border-left: 7px solid #7da6c2;
            border-radius: 16px;
            padding: 1.1rem 1.3rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 14px rgba(44, 62, 80, 0.05);
        }
        .ppi-accent {
            background: #fce29f;
            padding: 0.15rem 0.55rem;
            border-radius: 8px;
            font-weight: 700;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🏺 Sólidos de Revolución Sostenibles (Enfoque PPI)")
st.caption(
    "Métodos de sustitución e integración por partes aplicados al diseño de objetos "
    "y propuestas de mejora sostenible."
)

tabs = st.tabs(
    [
        "1. Contexto",
        "2. Exp. Sustitución",
        "3. Exp. Por Partes",
        "4. Reflexión (Paso a paso)",
        "5. Acción Sostenible",
    ]
)


def render_vase_svg(points_r, label_vol):
    # Genera un perfil simétrico tipo jarrón en SVG
    width, height = 420, 240
    cx = width // 2
    n = len(points_r)
    upper = []
    lower = []
    for i, r in enumerate(points_r):
        x = 50 + (i / max(n - 1, 1)) * (width - 100)
        y_top = (height // 2) - min(r * 26, 85)
        y_bot = (height // 2) + min(r * 26, 85)
        upper.append(f"{x:.1f},{y_top:.1f}")
        lower.append(f"{x:.1f},{y_bot:.1f}")
    poly = " ".join(upper + list(reversed(lower)))
    html = f"""
    <div style="background:#fff;border:2px solid #e6e0d2;border-radius:16px;padding:12px;text-align:center;">
      <svg width="100%" viewBox="0 0 {width} {height}">
        <rect x="0" y="0" width="{width}" height="{height}" fill="#fbf9f3" rx="12"/>
        <line x1="30" y1="{height//2}" x2="{width-30}" y2="{height//2}" stroke="#94a3b8" stroke-dasharray="5,5"/>
        <polygon points="{poly}" fill="#bdd7e7" fill-opacity="0.75" stroke="#3d505e" stroke-width="2.5"/>
        <text x="18" y="28" font-size="13" fill="#3d505e" font-family="sans-serif">
          Perfil revolucionado — {label_vol}
        </text>
      </svg>
    </div>
    """
    components.html(html, height=275)


with tabs[0]:
    st.markdown(
        """
        <div class="ppi-card">
            <span class="ppi-accent">Contexto</span>
            <h4>El reto del taller de diseño circular</h4>
            <p>Tu equipo debe proyectar un jarrón modelado como sólido de revolución a partir de
            un perfil <b>r(x)</b>. El objetivo es calcular el volumen interno/material mediante
            <b>sustitución</b> o <b>integración por partes</b> y sustentar una mejora sostenible
            ante tus compañeros.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    material = st.selectbox(
        "Material base propuesto",
        ["Vidrio reciclado (2.5 g/cm³)", "Cerámica local (2.1 g/cm³)", "Bioplástico PLA (1.24 g/cm³)"],
    )
    densidad = float(material.split("(")[1].split(" ")[0])
    st.info(f"Densidad seleccionada: **{densidad} g/cm³**. Úsala en la pestaña de Acción para estimar masa.")

with tabs[1]:
    st.subheader("Experiencia 1: Método de Sustitución")
    col1, col2 = st.columns([1, 1.3])
    with col1:
        k = st.slider("Parámetro k", 0.5, 2.5, 1.0, 0.1)
        b = st.slider("Altura b (cm)", 1.0, 4.0, 2.0, 0.2)
        # Modelo: r(x)^2 = x * exp(-k * x^2) -> integral = (1 - exp(-k*b^2)) / (2k)
        vol_sub = math.pi * (1.0 - math.exp(-k * (b ** 2))) / (2.0 * k)
        st.latex(r"V = \pi \int_0^b x e^{-k x^2}\,dx = \frac{\pi}{2k}\left(1 - e^{-k b^2}\right)")
        st.metric("Volumen estimado (cm³)", f"{vol_sub:.2f}")
    with col2:
        xs = [i * b / 40 for i in range(41)]
        rs = [math.sqrt(max(x * math.exp(-k * x * x), 0.01)) for x in xs]
        render_vase_svg(rs, f"V = {vol_sub:.2f} cm³")

with tabs[2]:
    st.subheader("Experiencia 2: Integración por Partes")
    col1, col2 = st.columns([1, 1.3])
    with col1:
        a_coef = st.slider("Escala a", 0.5, 2.0, 1.0, 0.1)
        h_val = st.slider("Altura h (cm)", 1.0, 3.0, 1.5, 0.1)
        # Modelo: r(x)^2 = a * x * exp(x) -> int x e^x dx = (x-1)e^x
        antideriv_h = (h_val - 1.0) * math.exp(h_val)
        antideriv_0 = -1.0
        vol_parts = math.pi * a_coef * (antideriv_h - antideriv_0)
        st.latex(r"V = \pi \int_0^h a x e^{x}\,dx = \pi a \Big[(h-1)e^h + 1\Big]")
        st.metric("Volumen estimado (cm³)", f"{vol_parts:.2f}")
    with col2:
        xs = [i * h_val / 40 for i in range(41)]
        rs = [math.sqrt(max(a_coef * x * math.exp(x), 0.01)) for x in xs]
        render_vase_svg(rs, f"V = {vol_parts:.2f} cm³")

with tabs[3]:
    st.subheader("Reflexión: Ejemplo guiado paso a paso (Por partes)")
    st.markdown(
        """
        <div class="ppi-card">
            <b>Problema:</b> Sea el perfil con <code>r²(x) = x·eˣ</code> en <code>[0, 1]</code>.
            <ol>
                <li><b>Elegir u y dv:</b> u = x (du = dx) y dv = eˣ dx (v = eˣ).</li>
                <li><b>Aplicar fórmula:</b> ∫ u dv = uv − ∫ v du = x·eˣ − eˣ.</li>
                <li><b>Evaluar en [0, 1]:</b> [(1·e¹ − e¹) − (0·e⁰ − e⁰)] = 1.</li>
                <li><b>Multiplicar por π:</b> V = π cm³.</li>
            </ol>
        </div>
        """,
        unsafe_allow_html=True,
    )
    reflexion = st.text_area(
        "Pregunta de reflexión: ¿Por qué convino elegir u = x y no u = eˣ? ¿Qué cambiaría en el molde del jarrón?",
        placeholder="Escribe aquí tu análisis para la plenaria...",
    )
    if reflexion:
        st.success("Reflexión registrada en la sesión actual.")

with tabs[4]:
    st.subheader("Acción: Propuesta de mejora sostenible")
    vol_base = st.number_input("Volumen del diseño inicial (cm³)", min_value=10.0, value=180.0, step=5.0)
    vol_nuevo = st.number_input("Volumen del diseño optimizado (cm³)", min_value=5.0, value=145.0, step=5.0)
    ahorro_pct = ((vol_base - vol_nuevo) / vol_base) * 100.0
    propuesta = st.text_area(
        "Resumen para presentar a tus compañeros",
        value=(
            f"Redujimos el volumen de referencia en {ahorro_pct:.1f}% "
            f"({vol_base:.1f} cm³ -> {vol_nuevo:.1f} cm³), justificando el perfil "
            "con cálculo integral y priorizando abastecimiento local."
        ),
    )
    st.metric("Ahorro volumétrico", f"{ahorro_pct:.1f}%")
    st.download_button(
        "Descargar propuesta (.txt)",
        data=propuesta,
        file_name="propuesta_jarron_sostenible.txt",
        mime="text/plain",
    )