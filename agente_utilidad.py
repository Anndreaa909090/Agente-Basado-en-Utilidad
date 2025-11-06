import streamlit as st
import pandas as pd
import time

st.title("🎮 Agente Basado en Utilidad - Jugador de Videojuegos")
st.markdown("""
Un agente de IA decide entre **Atacar**, **Huir** o **Esconderse**, 
según su **probabilidad de éxito**, **energía usada** y **utilidad base**.

El agente calcula la utilidad esperada y elige la mejor acción en tiempo real.
""")


def calcular_utilidad(prob, energia, utilidad):
    return round(prob * utilidad - energia, 3)
acciones = ["Atacar", "Huir", "Esconderse"]
datos = {}

st.sidebar.title("⚙️ Parámetros del agente")
st.sidebar.write("Modifica los valores y observa cómo cambia la decisión en tiempo real 👇")

for accion in acciones:
    with st.sidebar.expander(f"⚔️ {accion}"):
        prob = st.slider(f"Probabilidad de éxito - {accion}", 0.0, 1.0, 0.5, 0.1)
        energia = st.slider(f"Energía usada - {accion}", 0.0, 1.0, 0.3, 0.1)
        utilidad = st.slider(f"Utilidad base - {accion}", 0.0, 1.0, 0.5, 0.1)
        datos[accion] = {"Probabilidad": prob, "Energía": energia, "Utilidad": utilidad}


df = pd.DataFrame([
    {
        "Acción": accion,
        "Probabilidad de Éxito": datos[accion]["Probabilidad"],
        "Energía Usada": datos[accion]["Energía"],
        "Utilidad Base": datos[accion]["Utilidad"],
        "Utilidad Esperada": calcular_utilidad(
            datos[accion]["Probabilidad"], 
            datos[accion]["Energía"], 
            datos[accion]["Utilidad"]
        )
    }
    for accion in acciones
])


st.subheader("📊 Evaluación de acciones")
st.dataframe(df.style.highlight_max(axis=0, color='#90EE90'))


mejor_accion = df.loc[df["Utilidad Esperada"].idxmax(), "Acción"]
mejor_valor = df["Utilidad Esperada"].max()


st.subheader("🧠 Decisión del Agente")
st.success(f"✅ El agente elige **{mejor_accion.upper()}** (Utilidad esperada = {mejor_valor})")


mensajes = {
    "Atacar": "⚔️ ¡El agente decide atacar con valentía!",
    "Huir": "🏃‍♂️ ¡El agente prefiere huir para sobrevivir y reagruparse!",
    "Esconderse": "🕵️‍♂️ ¡El agente se esconde estratégicamente para observar al enemigo!"
}
st.info(mensajes[mejor_accion])


st.subheader("📈 Gráfico de Utilidad Esperada (tiempo real)")
st.bar_chart(df.set_index("Acción")["Utilidad Esperada"])


st.subheader("📘 Análisis Final")
st.markdown("""
**Ventajas del agente basado en utilidad:**
- Toma decisiones racionales considerando riesgo, energía y beneficio.
- Funciona en tiempo real al cambiar las condiciones del entorno.
- Puede equilibrar entre estrategias agresivas o defensivas.

**Limitaciones:**
- No aprende de experiencias pasadas (no tiene memoria).
- La función de utilidad debe definirse cuidadosamente.
- No considera emociones o factores impredecibles.

**Aplicaciones reales:**
- IA en videojuegos (NPCs que deciden atacar o escapar).
- Robots o drones con gestión de energía.
- Sistemas de defensa o supervivencia automatizados.
""")

