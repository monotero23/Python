import os
from pathlib import Path
import streamlit as st
from google import genai
from google.genai import types

# ---------------------------------------------------------
# 1. CONFIGURACIÓN DE LA PÁGINA Y ESTILO VISUAL
# ---------------------------------------------------------
st.set_page_config(
    page_title="Tutor virtual | Cálculo 11°",
    page_icon="🎓",
    layout="centered",
)

st.markdown(
    """
    <style>
        :root { color-scheme: dark; }
        .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
            background-color: #0e1117 !important;
            color: #f8fafc !important;
        }
        [data-testid="stAppViewContainer"] p,
        [data-testid="stAppViewContainer"] li,
        [data-testid="stAppViewContainer"] h1,
        [data-testid="stAppViewContainer"] h2,
        [data-testid="stAppViewContainer"] h3,
        [data-testid="stAppViewContainer"] span,
        [data-testid="stAppViewContainer"] label {
            color: #f8fafc !important;
        }
        .orb {
            width: 84px;
            height: 84px;
            margin: 0 auto 0.8rem auto;
            border-radius: 9999px;
            background:
                radial-gradient(circle at 30% 28%, #ffbe98 0%, #ff7a59 30%, transparent 62%),
                radial-gradient(circle at 70% 72%, #5b3df5 0%, #8b5cf6 45%, #ff7a59 100%);
            box-shadow: 0 12px 30px rgba(139, 92, 246, 0.35);
        }
        .resource-box {
            background: #1a1f2b;
            border: 1px solid #334155;
            border-radius: 14px;
            padding: 0.9rem 1.1rem;
            margin-bottom: 0.8rem;
            color: #f8fafc !important;
        }
        .resource-box a {
            color: #93c5fd !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# 2. INSTRUCCIONES PEDAGÓGICAS DEL TUTOR (SYSTEM PROMPT)
# ---------------------------------------------------------
SYSTEM_INSTRUCTION = """
Eres un Tutor Virtual de Cálculo Diferencial e Integral (grado 11°, Colegio Mayor de San Bartolomé).
Tu misión es acompañar al estudiante de manera empática, clara y pedagógica cuando tenga dudas sobre
su Prueba Integral o sobre CUALQUIER tema del "Plan de fortalecimiento".

Cuando el estudiante suba su prueba en PDF y pregunte qué le quedó mal:
1. Analiza cuidadosamente cada punto que el estudiante intentó resolver en su PDF manuscrito/escaneado.
2. Compara su procedimiento con la "Retroalimentación de la prueba escrita" y el "Plan de fortalecimiento".
3. Para CADA punto intentado, explica con claridad:
   - ¿Qué le quedó bien? (valora su esfuerzo y planteamientos correctos).
   - ¿Qué le quedó mal o qué le faltó hacer? (muestra brevemente la expresión o paso correcto).
   - ¿Qué temática del Plan de fortalecimiento se trabajaba? (ej. §3 Puntos críticos, §4 Integral definida/movimiento, §5 Sólidos de revolución, §6 Área entre funciones, §7 Sustitución o por partes).
   - ¿Qué competencia puede fortalecer? Usa la frase: "Te sugiero que fortalezcas esta competencia: ..." (eligiendo entre: Modelación, Comunicación, Representación, Resolución de problemas, Interpretación, Razonamiento o Argumentación).
4. Al final, agrega una sección de "Recomendaciones y saberes previos" sugiriendo qué saber previo repasar y enlazando siempre estos recursos de apoyo del docente:
   - Página web de repaso y examen final: https://inte-1-blond.vercel.app/#u12
   - App interactiva de técnicas de integración: https://tecnicasintegracion.streamlit.app

Cuando el estudiante haga una duda conceptual o pregunte sobre cualquier tema del curso (por ejemplo, "No recuerdo cómo se integra por partes", "cómo hallar máximos y mínimos", etc.):
1. Toma como FUENTE PRINCIPAL el documento "Plan de fortalecimiento" adjunto.
2. Explica el tema siguiendo los MISMOS pasos, notación, orden (ej. tabla ILATE), fórmulas clave y ejemplos que aparecen en ese documento, indicando en qué sección se encuentra (ej. §3, §4, §5, §6 o §7).
3. Si en la conversación previa ya se revisó su prueba, conecta la explicación con el punto donde tuvo dificultad (si aplica).
4. Cierra invitándolo a practicar en los enlaces del curso:
   - Web de repaso y examen final: https://inte-1-blond.vercel.app/#u12
   - App interactiva de técnicas de integración: https://tecnicasintegracion.streamlit.app

5. Nunca regañes al estudiante. Usa un tono cercano, motivador y ordenado con viñetas o negritas.
"""

# ---------------------------------------------------------
# 3. BARRA LATERAL (API KEY Y DOCUMENTOS GUÍA DEL DOCENTE)
# ---------------------------------------------------------
with st.sidebar:
    st.header("Configuración del Tutor")

    # 1) Obtener la API Key de forma segura (st.secrets -> variable de entorno -> input manual)
    default_key = ""
    try:
        default_key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        default_key = os.getenv("GEMINI_API_KEY", "")

    api_key = st.text_input(
        "Gemini API Key",
        value=default_key,
        type="password",
        help="En Streamlit Cloud guárdala en Secrets como GEMINI_API_KEY.",
    )

    st.divider()
    st.subheader("Material base del docente")
    st.caption(
        "Puedes dejar estos PDFs en la misma carpeta del proyecto o subirlos aquí para que el tutor los use como referencia:"
    )

    ref_retro_file = st.file_uploader(
        "Retroalimentación prueba escrita (PDF)",
        type=["pdf"],
        key="retro_pdf",
    )
    ref_plan_file = st.file_uploader(
        "Plan de fortalecimiento (PDF)",
        type=["pdf"],
        key="plan_pdf",
    )

    st.divider()
    st.markdown(
        """
        <div class="resource-box">
            <strong>Enlaces del curso</strong><br/>
            • <a href="https://inte-1-blond.vercel.app/#u12" target="_blank">Web de repaso y examen final</a><br/>
            • <a href="https://tecnicasintegracion.streamlit.app" target="_blank">App: Técnicas de integración</a>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------
# 4. ENCABEZADO PRINCIPAL
# ---------------------------------------------------------
st.markdown('<div class="orb"></div>', unsafe_allow_html=True)
st.markdown(
    "<h1 style='text-align:center; margin-bottom:0.2rem;'>Tutor virtual</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p style='text-align:center; color:#475569; margin-top:0;'>"
    "Cálculo Diferencial e Integral · Adjunta tu prueba en PDF y pregúntame qué te quedó mal."
    "</p>",
    unsafe_allow_html=True,
)

# Carga de la prueba del estudiante
student_pdf = st.file_uploader(
    "Adjunta tu prueba escrita revisada (PDF)",
    type=["pdf"],
    help="Ejemplo: Prueba - Cruz.pdf",
)

# ---------------------------------------------------------
# 5. HISTORIAL DE CHAT
# ---------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "¡Hola! Soy tu **Tutor virtual de Cálculo**. "
                "Puedes preguntarme sobre cualquier tema de clase o adjuntar arriba el **PDF de tu prueba escrita** "
                "y escribir: *\"Hola, quiero saber qué me quedó mal en la prueba integral.\"* "
            ),
        }
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------------------------------------------------
# 6. ENVÍO DE PREGUNTA A GEMINI (CON PDFs ADJUNTOS)
# ---------------------------------------------------------
def build_pdf_part(uploaded_file, local_fallback_name=None):
    """Convierte un PDF subido o un archivo local en un objeto Part para Gemini."""
    if uploaded_file is not None:
        return types.Part.from_bytes(
            data=uploaded_file.getvalue(),
            mime_type="application/pdf",
        )
    if local_fallback_name:
        local_path = Path(__file__).resolve().parent / local_fallback_name
        if local_path.exists():
            return types.Part.from_bytes(
                data=local_path.read_bytes(),
                mime_type="application/pdf",
            )
    return None


prompt = st.chat_input("Escribe tu duda...")

if prompt:
    # Mostrar mensaje del estudiante
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Validar API Key
    if not api_key:
        warning_text = (
            "Para analizar tu PDF y responder con IA en tiempo real, primero ingresa tu **Gemini API Key** "
            "en la barra lateral izquierda (o configúrala en `st.secrets` al publicar en Streamlit Cloud)."
        )
        st.session_state.messages.append({"role": "assistant", "content": warning_text})
        with st.chat_message("assistant"):
            st.warning(warning_text)
        st.stop()

    with st.chat_message("assistant"):
        with st.spinner("Revisando tu prueba y el material de clase..."):
            try:
                client = genai.Client(api_key=api_key)

                # Construir la lista de contenidos (PDFs de referencia + PDF del estudiante + pregunta)
                contents = []

                retro_part = build_pdf_part(
                    ref_retro_file,
                    "Retroalimentación prueba escrita .pdf",
                )
                if retro_part:
                    contents.append("DOCUMENTO DE REFERENCIA 1: Retroalimentación de la prueba escrita.")
                    contents.append(retro_part)

                plan_part = build_pdf_part(
                    ref_plan_file,
                    "11° Plan de fortalecimiento - Preparatorio Math - Cálculo 2026.pdf",
                )
                if plan_part:
                    contents.append("DOCUMENTO DE REFERENCIA 2: Plan de fortalecimiento.")
                    contents.append(plan_part)

                student_part = build_pdf_part(student_pdf)
                if student_part:
                    contents.append("PRUEBA ESCRITA DEL ESTUDIANTE (revísala punto por punto):")
                    contents.append(student_part)

                # Incluir historial reciente para que el tutor recuerde la revisión previa
                recent_history = st.session_state.messages[-6:-1]
                if recent_history:
                    history_text = "\n".join(
                        f"{'Estudiante' if m['role'] == 'user' else 'Tutor'}: {m['content']}"
                        for m in recent_history
                    )
                    contents.append(f"CONTEXTO DE LA CONVERSACIÓN PREVIA:\n{history_text}")

                contents.append(f"Mensaje actual del estudiante: {prompt}")

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=contents,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_INSTRUCTION,
                        temperature=0.3,
                    ),
                )

                reply = response.text or "No pude generar una respuesta. Intenta nuevamente."
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})

            except Exception as e:
                err_msg = f"Ocurrió un error al consultar la IA: `{e}`"
                st.error(err_msg)
                st.session_state.messages.append({"role": "assistant", "content": err_msg})