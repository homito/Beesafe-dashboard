"""
# BeeSafe - Dashboard
This module provides the main dashboard for the BeeSafe application,
which is a real-time monitoring system for beehives. It is designed to
be the implementation of the view layer in the MVC architecture of the project.
It uses Streamlit for the frontend and integrates with various controllers
to fetch and display hive data, detect anomalies, and manage alerts.
"""
import traceback
from datetime import datetime
import streamlit as st
from streamlit_autorefresh import st_autorefresh
import plotly.graph_objects as go
from core.manager import HiveManager
from controller.anomaly_controller import AnomalyController
from controller.hive_controller import HiveAPIController
from controller.alert_controller import AlertController
from utils.constants import MAX_DISPLAY, FETCH_INTERVAL

def main():
    """
    Main function to run the BeeSafe dashboard.
    This function initializes the Streamlit app, sets up the page configuration,
    and manages the state of the application, including fetching data from the API,
    detecting anomalies, and displaying alerts and hive data.
    """
    try:
        st.set_page_config(page_title="BeeSafe Dashboard", layout="wide")
        st_autorefresh(interval=(FETCH_INTERVAL * 1000), key="refresh")

        if "controller" not in st.session_state:
            st.session_state.controller = HiveAPIController()

        if "alert_controller" not in st.session_state:
            st.session_state.alert_controller = AlertController()
            st.session_state.previous_alerts = set()

        if "data_history" not in st.session_state:
            st.session_state.data_history = {}

        controller = st.session_state.controller
        alert_controller = st.session_state.alert_controller
        previous_alerts = st.session_state.previous_alerts

        try:
            controller.fetch_data()
        except Exception as e:
            st.error(f"Erreur lors de la récupération de données : {e}")

        anomaly_controller = AnomalyController()
        alerts = anomaly_controller.detect_anomalies()
        new_alerts = []

        for alert in alerts:
            hive_id = alert.split("sur ")[-1].split(" ")[0]
            anomaly_type = (
                "Surchauffe" if "Surchauffe" in alert else
                "Silence" if "Silence" in alert else
                "Essaimage"
            )
            alert_key = f"{hive_id}-{anomaly_type}"
            if alert_key not in previous_alerts:
                previous_alerts.add(alert_key)
                alert_entry = {
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "hive_id": hive_id,
                    "type": anomaly_type,
                    "message": alert
                }
                alert_controller.save_alert(alert_entry)
                new_alerts.append(alert)

        manager = HiveManager.get_instance()
        hives = manager.get_all_hives()

        if not hives:
            st.warning("Aucune ruche détectée pour le moment. En attente de données...")
            st.stop()

        for hive in hives:
            if hive.id not in st.session_state.data_history:
                st.session_state.data_history[hive.id] = []
            if hive.data_history:
                latest_data = hive.data_history[-1]
                if (
                    not st.session_state.data_history[hive.id] or
                    latest_data != st.session_state.data_history[hive.id][-1]
                ):
                    st.session_state.data_history[hive.id].append(latest_data)
                if len(st.session_state.data_history[hive.id]) > MAX_DISPLAY:
                    st.session_state.data_history[hive.id] = (
                        st.session_state.data_history[hive.id][-MAX_DISPLAY:]
                    )

        st.title("🐝 BeeSafe - Dashboard en temps réel")
        st.sidebar.image("resources/img/beehive.png", use_container_width=True)

        st.subheader("🚨 Alertes détectées")
        if new_alerts:
            for alert in new_alerts:
                st.error(alert)
        else:
            st.success("Aucune nouvelle anomalie détectée.")

        st.divider()
        st.subheader("📜 Historique des alertes")
        alert_history = alert_controller.get_history()

        if alert_history:
            def get_action(anomaly_type):
                return {
                    "Surchauffe": "Ventilation ou déplacer à l’ombre",
                    "Silence": "Inspection terrain ou capteur",
                    "Essaimage": "Inspection + équilibrage des cadres"
                }.get(anomaly_type, "—")

            alert_display = [{
                "Date": entry["timestamp"],
                "Ruche": entry["hive_id"],
                "Type d'anomalie": entry["type"],
                "Action à effectuer": get_action(entry["type"])
            } for entry in alert_history]

            st.dataframe(alert_display, use_container_width=True)
        else:
            st.info("Aucune alerte détectée pour l’instant.")

        st.subheader("📊 État des ruches")
        st.write(f"Nombre de ruches détectées : {len(hives)}")
        cols = st.columns(3)

        for i, hive in enumerate(hives):
            with cols[i % 3]:
                st.markdown(
                    f"""
                    <div style=\"background-color:#f9f9f9;padding:15px;border-radius:10px\">
                    <h4 style=\"text-align:center;\">{hive.id.upper()}</h4>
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
                    <p><b>Température:</b> <span style=\"color:green;\">{temperature} °C</span></p>
                    <p><b>Sound_db:</b> <span style=\"color:teal;\">{sound_db} dB</span></p>
                    <p><b>Spectrum 1:</b> {spectrum[0]}</p>
                    <p><b>Spectrum 2:</b> {spectrum[1]}</p>
                    <p><b>Spectrum 3:</b> {spectrum[2]}</p>
                    <p><b>Spectrum 4:</b> {spectrum[3]}</p>
                    <p><b>Activity In:</b> {activity_in}</p>
                    <p><b>Activity Out:</b> {activity_out}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        st.subheader("📉 Évolution de la température")
        fig_temp = go.Figure()

        for hive in hives:
            history = st.session_state.data_history[hive.id]
            times = [i * 5 for i in range(len(history))]
            temps = [entry.get("temperature", None) for entry in history]
            fig_temp.add_trace(go.Scatter(x=times, y=temps, mode='lines+markers', name=hive.id))

        fig_temp.update_layout(
            title="Température dans les ruches",
            xaxis_title="Temps (secondes)",
            yaxis_title="Température (°C)",
            yaxis=dict(range=[0, 55], dtick=5),
            height=400
        )
        st.plotly_chart(fig_temp, use_container_width=True)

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
                fig_spec.add_trace(go.Scatter(x=times, y=values, mode='lines+markers', name=band))

            fig_spec.update_layout(
                title=f"Spectre sonore - {hive.id}",
                xaxis_title="Temps (secondes)",
                yaxis_title="Amplitude",
                yaxis=dict(range=[0, 1], dtick=0.1),
                height=400
            )
            st.plotly_chart(fig_spec, use_container_width=True)

        st.sidebar.write("🛠 Debug")
        st.sidebar.write(f"Nombre de ruches : {len(hives)}")
        for hive in hives:
            st.sidebar.write(f"{hive.id} : {len(hive.data_history)} données")

    except Exception as e:
        st.error(f"❌ Une erreur critique empêche le chargement du dashboard : {e}")
        st.code(traceback.format_exc())

if __name__ == "__main__":
    main()
