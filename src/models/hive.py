from typing import List, Dict
from datetime import datetime
import json
from pathlib import Path
from logger import setup_logger

logger = setup_logger()

HIVE_LOG_PATH = "data/hives/"

class Hive:
    def __init__(self, hive_id: str):
        self.id = hive_id
        self.data_history: List[Dict] = []

    def update(self, data: Dict):
        spectrum = [
            data.get("sound_spectrum_1", 0.0),
            data.get("sound_spectrum_2", 0.0),
            data.get("sound_spectrum_3", 0.0),
            data.get("sound_spectrum_4", 0.0)
        ]
        data["sound_spectrum"] = spectrum

        self.data_history.append(data)

        logger.debug(f"Nombre d'éléments dans l'historique (mémoire): {len(self.data_history)}")
        logger.debug(f"Dernière entrée: {self.data_history[-1]}")

        if len(self.data_history) > 100:
            self.data_history = self.data_history[-100:]

        self.save_to_disk(data)

    def save_to_disk(self, data: dict):
        data_path = Path(HIVE_LOG_PATH) 
        data_path.mkdir(exist_ok=True)
        file_path = data_path / f"{self.id}.jsonl"
        try:
            with open(file_path, "a") as f:
                f.write(json.dumps(data) + "\n")
        except Exception as e:
            logger.error(f"Erreur d'écriture dans le fichier {file_path}: {e}")

    def get_recent_history(self, n: int = 6) -> List[Dict]:
        return self.data_history[-n:]

    def __repr__(self):
        return f"Hive({self.id}) with {len(self.data_history)} entries"