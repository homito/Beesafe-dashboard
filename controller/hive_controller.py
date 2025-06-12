import requests
import threading
from core.manager import HiveManager

API_URL = "https://beehives-api.esiea.fr/ruches"
INTERVAL = 5  # secondes


class HiveAPIController:
    def __init__(self):
        self.manager = HiveManager.get_instance()
        self.running = False

    def fetch_data(self):
        """
        Interroge l'API et met à jour le HiveManager avec les nouvelles données.
        """
        try:
            print("[DEBUG] Fetching data from API...")
            response = requests.get(API_URL)
            response.raise_for_status()
            data = response.json()
            print(f"[DEBUG] Received data: {data}")

            for hive_data in data:
                print(f"[DEBUG] Processing hive: {hive_data['hive_id']}")
                self.manager.add_or_update_hive(hive_data)
            print(f"[DEBUG] Current hives in manager: {self.manager.get_all_hives()}")    

        except Exception as e:
            print(f"[ERREUR API] {e}")

    def start_polling(self):
        """
        Lance la récupération automatique toutes les INTERVAL secondes.
        """
        self.running = True

        def poll():
            if not self.running:
                return
            self.fetch_data()
           # threading.Timer(INTERVAL, poll).start()

        poll()

    def stop_polling(self):
        self.running = False
