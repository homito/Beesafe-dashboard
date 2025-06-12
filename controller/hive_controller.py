import requests
from core.manager import HiveManager
from logger import setup_logger

API_URL = "https://beehives-api.esiea.fr/ruches"
INTERVAL = 5  # secondes

logger = setup_logger()

class HiveAPIController:
    def __init__(self):
        self.manager = HiveManager.get_instance()
        self.running = False

    def fetch_data(self):
        try:
            logger.info("Récupération des données de l'API...")
            response = requests.get(API_URL)
            response.raise_for_status()
            data = response.json()
            logger.debug(f"Données reçues : {data}")

            for hive_data in data:
                logger.debug(f"Traitement de la ruche : {hive_data['hive_id']}")
                self.manager.add_or_update_hive(hive_data)
            logger.info("Mise à jour des ruches terminée.")

        except Exception as e:
            logger.error(f"Erreur lors de la récupération de l'API : {e}")

    def start_polling(self):
        import threading

        def poll():
            if self.running:
                self.fetch_data()
                threading.Timer(INTERVAL, poll).start()

        self.running = True
        poll()

    def stop_polling(self):
        self.running = False