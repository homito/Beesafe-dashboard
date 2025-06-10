import time
from api import fetch_data
from collections import deque
#from detector import detect_overheat, detect_silence, detect_swarm

# Historique des ruches (30 cycles = 2min30 de données si besoin)
history = {
    "ruche_1": deque(maxlen=30),
    "ruche_2": deque(maxlen=30),
    "ruche_3": deque(maxlen=30)
}

def print_latest_state():
    for hive_id, records in history.items():
        if records:
            latest = records[-1]
            print(f"{hive_id}: Temp={latest['temperature']}°C | Sound={latest['sound_db']}dB | In={latest['activity_in']} | Out={latest['activity_out']}")

while True:
    data = fetch_data()
    
    for hive in data:
        hive_id = hive["hive_id"]
        history[hive_id].append(hive)

    print_latest_state()

    # 🔍 Analyse des anomalies
    #for hive_id, records in history.items():
    #    if detect_overheat(records):
    #        print(f"⚠️ {hive_id} EN SURCHAUFFE !")
    #    if detect_silence(records):
    #       print(f"🔇 {hive_id} SILENCE ANORMAL !")
    #    if detect_swarm(records):
    #        print(f"🐝 {hive_id} ESSAIMAGE DÉTECTÉ !")

    print("-" * 50)
    time.sleep(5)
