"""Hive model for managing hive data and history.
This module defines the Hive class, which is responsible for storing and managing
the historical data of a hive, including sound spectrum and other metrics.
"""
from typing import List, Dict
import json
from pathlib import Path
from utils.logger import setup_logger
from utils.constants import HIVE_LOG_PATH

logger = setup_logger()


class Hive:
    """
    Represents a beehive and manages its historical data.
    This class is responsible for storing the hive's data, updating it with new entries,
    and saving the data to disk. It also provides methods to retrieve recent history.
    Attributes:
        id (str): Unique identifier for the hive.
        data_history (List[Dict]): List of historical data entries for the hive.
    """
    def __init__(self, hive_id: str):
        self.id = hive_id
        self.data_history: List[Dict] = []

    def update(self, data: Dict):
        """
        Updates the hive with new data and appends it to the history.
        This method processes the incoming data, extracts relevant metrics,
        and appends the processed data to the hive's history.
        Args:
            data (Dict): A dictionary containing the hive's data.
        """
        spectrum = [
            data.get("sound_spectrum_1", 0.0),
            data.get("sound_spectrum_2", 0.0),
            data.get("sound_spectrum_3", 0.0),
            data.get("sound_spectrum_4", 0.0)
        ]
        data["sound_spectrum"] = spectrum

        self.data_history.append(data)

        logger.debug("Nombre d'éléments dans l'historique (mémoire): %d", len(self.data_history))
        logger.debug("Dernière entrée: %s", self.data_history[-1])

        if len(self.data_history) > 100:
            self.data_history = self.data_history[-100:]

        self.save_to_disk(data)

    def save_to_disk(self, data: dict):
        """
        Saves the current hive data to a JSON file on disk.
        This method creates a directory for the hive logs if it does not exist,
        and appends the current data to a JSON file named after the hive's ID.
        Args:
            data (dict): The data to be saved, typically the latest entry.
        """
        data_path = Path(HIVE_LOG_PATH)
        data_path.mkdir(exist_ok=True)
        file_path = data_path / f"{self.id}.jsonl"
        try:
            with open(file_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(data) + "\n")
        except (IOError, OSError) as e:
            logger.error("Erreur d'écriture dans le fichier %s: %s", file_path, e)

    def get_recent_history(self, n: int = 6) -> List[Dict]:
        """
        Retrieves the most recent entries from the hive's data history.
        This method returns the last `n` entries from the hive's data history.
        Args:
            n (int): The number of recent entries to retrieve. Default is 6.
        Returns:
            List[Dict]: A list containing the last `n` entries of the hive's data history.
        """
        return self.data_history[-n:]

    def __repr__(self):
        return f"Hive({self.id}) with {len(self.data_history)} entries"
