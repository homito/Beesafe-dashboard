import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from core.manager import HiveManager
from controller.anomaly_controller import AnomalyController

from streamlit_autorefresh import st_autorefresh
import matplotlib.pyplot as plt
import numpy as np 

# Configuration de la page
st.set_page_config(page_title="BeeSafe Dashboard", layout="wide")

# Rafraîchissement automatique toutes les 5 secondes
st_autorefresh(interval=5000, key="refresh")

from controller.hive_controller import HiveAPIController
if "polling_started" not in st.session_state:
    api_controller = HiveAPIController()
    api_controller.start_polling()
    st.session_state.polling_started = True

st.title("🐝 BeeSafe - Dashboard en temps réel")

# Image décorative à gauche (optionnelle)
st.sidebar.image("beehive.png", use_container_width=True)

# Gestionnaires
manager = HiveManager.get_instance()
anomaly_controller = AnomalyController()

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
hives = manager.get_all_hives()

st.write(f"Nombre de ruches détectées : {len(hives)}")
for hive in hives:
    st.write(f"{hive.id} contient {len(hive.data_history)} éléments.")


cols = st.columns(3)

for i, hive in enumerate(hives):
    with cols[i]:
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

# Section Graphique de température
fig, ax = plt.subplots()
colors = ["red", "green", "blue", "orange", "purple"]

for i, hive in enumerate(hives):
    if hive.data_history:
        times = [i * 5 for i in range(len(hive.data_history))]  # Temps simulé : 5s par point
        temps = [entry.get("temperature", None) for entry in hive.data_history]
        ax.plot(times, temps, label=hive.id, color=colors[i % len(colors)])


# Axe Y : température de 0 à 55 avec intervalle de 5
ax.set_yticks(np.arange(20, 56, 5))
ax.set_ylim(20, 55)
ax.set_ylabel("Température (°C)")

ax.set_title("Évolution de la température dans les ruches au cours du temps")
ax.legend()
ax.grid(True)

st.pyplot(fig)
