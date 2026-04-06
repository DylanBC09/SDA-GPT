import streamlit as st
import google.generativeai as genai
import os

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error("No se encontró la API key. Revisá la variable de entorno.")
    st.stop()

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-flash-latest")

st.set_page_config(page_title="SDA GPT", layout="centered")
st.markdown("<h1>💬 SDA GPT</h1>", unsafe_allow_html=True)

profesor_img = "profesor.png"     
estudiante_img = "estudiante.png"

context = """
Contexto para SDA GPT: Asistente especializado en análisis de datos simbólicos de tipo intervalo.
Incluye medias, varianzas, histogramas simbólicos, formas alpha de nubes de puntos,
diferencias simétricas, aplicaciones en R y cálculo de índices de Sobol.
Fragmento de Bertrand y Goupil (2000):

\\section*{Variables de Intervalo - Estadísticas Univariadas}
Supongamos la variable $Y_j \\equiv Z$ y que la observación para el objeto $u$ es
$Z(u) = [a_u, b_u]$, $u \\in E = \\{1, ..., m\\}$:

\\[
P \\{x \\leq \\xi \\mid x \\in vir(d_u) \\} =
\\begin{cases}
0, & \\xi < a_u \\\\
\\frac{\\xi - a_u}{b_u - a_u}, & a_u \\leq \\xi < b_u \\\\
1, & \\xi \\geq b_u
\\end{cases}
\\]

Media simbólica:
\\[
\\bar{Z} = \\frac{1}{2m} \\sum_{u \\in E} (b_u + a_u)
\\]

Varianza simbólica:
\\[
S^2 = \\frac{1}{3m} \\sum_{u \\in E} (b_u^2 + b_u a_u + a_u^2)
- \\frac{1}{4m^2} \\left( \\sum_{u \\in E} (b_u + a_u) \\right)^2
\\]
"""

if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat(history=[])

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    avatar = profesor_img if msg["role"] == "assistant" else estudiante_img
    with st.chat_message(msg["role"]):
        st.image(avatar, width=50)
        st.markdown(msg["content"])

user_input = st.chat_input("Escribí algo...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.image(estudiante_img, width=50)
        st.markdown(user_input)

    full_prompt = context + "\nUsuario: " + user_input
    response = st.session_state.chat.send_message(full_prompt)

    st.session_state.messages.append({"role": "assistant", "content": response.text})
    with st.chat_message("assistant"):
        st.image(profesor_img, width=50)
        st.markdown(response.text)