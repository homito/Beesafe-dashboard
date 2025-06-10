import streamlit as st
from model.hive_manager import HiveManager

class Dashboard:
    def __init__(self):
        self.manager = HiveManager()
        self.manager.add_observer(self)

    def update(self, hives):
        st.title("BeeSafe Dashboard")
        for hive in hives.values():
            st.subheader(f"Ruche {hive.id}")
            st.metric("Température", hive.temperature)
            st.metric("Sound dB", hive.sound_db)
            st.metric("Entrées", hive.activity_in)
            st.metric("Sorties", hive.activity_out)
            st.line_chart(hive.sound_spectrum)
