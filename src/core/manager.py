from models.hive import Hive
from typing import Dict, List


class HiveManager:
    _instance = None

    def __init__(self):
        if HiveManager._instance is not None:
            raise Exception("Ce gestionnaire est un singleton.")
        self.hives: Dict[str, Hive] = {}
        HiveManager._instance = self

    @staticmethod
    def get_instance():
        if HiveManager._instance is None:
            HiveManager()
        return HiveManager._instance

    def add_or_update_hive(self, data: dict):
        """
        Met à jour une ruche existante ou en crée une nouvelle si besoin.
        """
        hive_id = data["hive_id"]

        if hive_id not in self.hives:
            self.hives[hive_id] = Hive(hive_id)

        self.hives[hive_id].update(data)

    def get_hive(self, hive_id: str) -> Hive:
        return self.hives.get(hive_id)

    def get_all_hives(self) -> List[Hive]:
        return list(self.hives.values())

    def get_hive_history(self, hive_id: str, n: int = 6):
        hive = self.get_hive(hive_id)
        return hive.get_recent_history(n) if hive else []
