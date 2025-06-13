"""
Controller handling API interactions for hive data
"""
import threading
import requests
from core.manager import HiveManager
from utils.logger import setup_logger

API_URL = "https://beehives-api.esiea.fr/ruches"
INTERVAL = 5  # secondes

logger = setup_logger()

class HiveAPIController:
    """
        Controller for managing API interactions for hive data.
        This controller fetches hive data from an external API
        and updates the HiveManager Singleton instance.
        Attributes:
            manager (HiveManager): Instance of HiveManager to access and update hive data.
            running (bool): Flag indicating whether the API polling is active.
        """
    def __init__(self):
        self.manager = HiveManager.get_instance()
        self.running = False

    def fetch_data(self):
        """
        Fetches hive data from the external API and updates the HiveManager.
        This method retrieves data from the specified API URL, processes each hive's data,
        and updates the HiveManager with the new or updated hive information.
        It handles exceptions and logs the process for debugging purposes.
        """
        try:
            logger.info("Récupération des données de l'API...")
            timeout = INTERVAL * 2
            response = requests.get(API_URL, timeout=timeout)
            response.raise_for_status()
            data = response.json()
            logger.debug("Données reçues : %s", data)

            for hive_data in data:
                logger.debug("Traitement de la ruche : %s", hive_data['hive_id'])
                self.manager.add_or_update_hive(hive_data)
            logger.info("Mise à jour des ruches terminée.")

        except requests.exceptions.RequestException as e:
            logger.error("Erreur lors de la récupération de l'API : %s", e)

    def start_polling(self):
        """
        Starts polling the API at regular intervals to fetch hive data.
        This method sets up a timer to call the `fetch_data` method every INTERVAL seconds.
        It uses a recursive timer to continuously fetch data until stopped.
        """
        def poll():
            if self.running:
                self.fetch_data()
                threading.Timer(INTERVAL, poll).start()

        self.running = True
        poll()

    def stop_polling(self):
        """
        Stops the API polling by setting the running flag to False.
        This method halts the recursive timer that fetches data from the API.
        """
        self.running = False
