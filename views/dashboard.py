import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from streamlit_autorefresh import st_autorefresh
import plotly.graph_objects as go

from core.manager import HiveManager
from controller.anomaly_controller import AnomalyController
from controller.hive_controller import HiveAPIController

# Configuration de la page
st.set_page_config(page_title="BeeSafe Dashboard", layout="wide")

# Rafraîchissement automatique toutes les 5 secondes
st_autorefresh(interval=5000, key="refresh")

# Initialisation du contrôleur une seule fois
if "controller" not in st.session_state:
    st.session_state.controller = HiveAPIController()

controller = st.session_state.controller
controller.fetch_data()

# Initialisation de l'historique si absent
if "data_history" not in st.session_state:
    st.session_state.data_history = {}

# Récupération des données actuelles
manager = HiveManager.get_instance()
anomaly_controller = AnomalyController()
hives = manager.get_all_hives()

# Stockage dans l'historique local
for hive in hives:
    if hive.id not in st.session_state.data_history:
        st.session_state.data_history[hive.id] = []

    if hive.data_history:
        latest_data = hive.data_history[-1]

        # Évite d'ajouter plusieurs fois la même donnée
        if not st.session_state.data_history[hive.id] or latest_data != st.session_state.data_history[hive.id][-1]:
            st.session_state.data_history[hive.id].append(latest_data)

        # Limiter à 100 points
        if len(st.session_state.data_history[hive.id]) > 100:
            st.session_state.data_history[hive.id] = st.session_state.data_history[hive.id][-100:]

# Titre principal
st.title("🐝 BeeSafe - Dashboard en temps réel")

# Image décorative
st.sidebar.image("beehive.png", use_container_width=True)

# Section Alertes
st.subheader("🚨 Alertes détectées")
alerts = anomaly_controller.detect_anomalies()
if alerts:
    for alert in alerts:
        st.error(alert)
else:
    st.success("Aucune anomalie détectée.")

st.divider()

# Section État des ruches
st.subheader("📊 État des ruches")
st.write(f"Nombre de ruches détectées : {len(hives)}")
cols = st.columns(3)

for i, hive in enumerate(hives):
    with cols[i % 3]:
        st.markdown(
            f"""
            <div style="background-color:#f9f9f9;padding:15px;border-radius:10px">
                <h4 style="text-align:center;">{hive.id.upper()}</h4>
            """,
            unsafe_allow_html=True
        )

        latest = hive.data_history[-1] if hive.data_history else {}
        temperature = latest.get("temperature", "--")
        sound_db = latest.get("sound_db", "--")
        spectrum = latest.get("sound_spectrum", [None]*4)
        activity_in = latest.get("activity_in", "--")
        activity_out = latest.get("activity_out", "--")

        st.markdown(
            f"""
            <p><b>Température:</b> <span style="color:green;">{temperature} °C</span></p>
            <p><b>Sound_db:</b> <span style="color:teal;">{sound_db} dB</span></p>
            <p><b>sound_spectrum_1:</b> {spectrum[0]}</p>
            <p><b>sound_spectrum_2:</b> {spectrum[1]}</p>
            <p><b>sound_spectrum_3:</b> {spectrum[2]}</p>
            <p><b>sound_spectrum_4:</b> {spectrum[3]}</p>
            <p><b>activity_in:</b> {activity_in}</p>
            <p><b>activity_out:</b> {activity_out}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

# Graphique évolution température
st.subheader("📉 Évolution de la température")
fig_temp = go.Figure()

for hive in hives:
    history = st.session_state.data_history[hive.id]
    times = [i * 5 for i in range(len(history))]  # 5 sec par pas
    temps = [entry.get("temperature", None) for entry in history]

    fig_temp.add_trace(go.Scatter(
        x=times,
        y=temps,
        mode='lines+markers',
        name=hive.id
    ))

fig_temp.update_layout(
    title="Température dans les ruches",
    xaxis_title="Temps (secondes)",
    yaxis_title="Température (C)",
    yaxis=dict(range=[0, 55], dtick=5),
    height=400
)

st.plotly_chart(fig_temp, use_container_width=True)

# Graphique spectre sonore
st.divider()
st.subheader("🔊 Spectre sonore - 4 bandes")

for hive in hives:
    history = st.session_state.data_history[hive.id]
    times = [i * 5 for i in range(len(history))]
    spectrum_data = {
        "Band 1": [entry.get("sound_spectrum", [None]*4)[0] for entry in history],
        "Band 2": [entry.get("sound_spectrum", [None]*4)[1] for entry in history],
        "Band 3": [entry.get("sound_spectrum", [None]*4)[2] for entry in history],
        "Band 4": [entry.get("sound_spectrum", [None]*4)[3] for entry in history],
    }

    fig_spec = go.Figure()
    for band, values in spectrum_data.items():
        fig_spec.add_trace(go.Scatter(
            x=times,
            y=values,
            mode='lines+markers',
            name=band
        ))

    fig_spec.update_layout(
        title=f"Spectre sonore - {hive.id}",
        xaxis_title="Temps (secondes)",
        yaxis_title="Amplitude",
        yaxis=dict(range=[0, 1], dtick=0.1),
        height=400
    )
 
    st.plotly_chart(fig_spec, use_container_width=True)
