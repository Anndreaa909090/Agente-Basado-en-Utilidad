import streamlit as st
import pandas as pd
import time

# --- Título principal ---
st.title("🎮 Agente Basado en Utilidad - Jugador de Videojuegos")
st.markdown("""
Un agente de IA decide entre **Atacar**, **Huir** o **Esconderse**, 
según su **probabilidad de éxito**, **energía usada** y **utilidad base**.

El agente calcula la utilidad esperada y elige la mejor acción en tiempo real.
""")

# --- Función de utilidad esperada ---
def calcular_utilidad(prob, energia, utilidad):
    return round(prob * utilidad - energia, 3)

# --- Entradas dinámicas ---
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

# --- Calcular utilidades ---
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

# --- Mostrar tabla de resultados ---
st.subheader("📊 Evaluación de acciones")
st.dataframe(df.style.highlight_max(axis=0, color='#90EE90'))

# --- Seleccionar mejor acción ---
mejor_accion = df.loc[df["Utilidad Esperada"].idxmax(), "Acción"]
mejor_valor = df["Utilidad Esperada"].max()

# --- Mostrar decisión del agente ---
st.subheader("🧠 Decisión del Agente")
st.success(f"✅ El agente elige **{mejor_accion.upper()}** (Utilidad esperada = {mejor_valor})")

# --- Mensaje dinámico según la acción ---
mensajes = {
    "Atacar": "⚔️ ¡El agente decide atacar con valentía!",
    "Huir": "🏃‍♂️ ¡El agente prefiere huir para sobrevivir y reagruparse!",
    "Esconderse": "🕵️‍♂️ ¡El agente se esconde estratégicamente para observar al enemigo!"
}
st.info(mensajes[mejor_accion])

# --- Gráfico dinámico ---
st.subheader("📈 Gráfico de Utilidad Esperada (tiempo real)")
st.bar_chart(df.set_index("Acción")["Utilidad Esperada"])

# --- Análisis final ---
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
