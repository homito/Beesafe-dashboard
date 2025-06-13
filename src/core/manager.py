"""
Manager handler for Hive objects.
"""
from typing import Dict, List
from models.hive import Hive


class HiveManager:
    """
    Singleton class to manage Hives
    This class is responsible for adding, updating, and retrieving Hive objects.
    Attributes:
        _instance (HiveManager): The singleton instance of the HiveManager.
        hives (Dict[str, Hive]): A dictionary mapping hive IDs to Hive objects.
    """
    _instance = None

    def __init__(self):
        if HiveManager._instance is not None:
            raise RuntimeError(
                "HiveManager est une classe singleton et a déjà été instanciée." \
                "Utilisez HiveManager.get_instance() pour accéder à l'instance."
                )
        self.hives: Dict[str, Hive] = {}
        HiveManager._instance = self

    @staticmethod
    def get_instance():
        """
        Returns the singleton instance of HiveManager.
        If the instance does not exist, it creates one.
        Returns:
            HiveManager: The singleton instance of HiveManager.
        """
        if HiveManager._instance is None:
            HiveManager()
        return HiveManager._instance

    def add_or_update_hive(self, data: dict):
        """
        Adds a new Hive or updates an existing one with the provided data.
        Args:
            data (dict): A dictionary containing hive data, including 'hive_id'.
        """
        hive_id = data["hive_id"]

        if hive_id not in self.hives:
            self.hives[hive_id] = Hive(hive_id)

        self.hives[hive_id].update(data)

    def get_hive(self, hive_id: str) -> Hive:
        """
        Retrieves a Hive object by its ID.
        Args:
            hive_id (str): The unique identifier of the hive.
        Returns:
            Hive: The Hive object associated with the given ID
        """
        return self.hives.get(hive_id)

    def get_all_hives(self) -> List[Hive]:
        """
        Returns a list of all Hive objects managed by the HiveManager.
        Returns:
            List[Hive]: A list of all Hive objects.
        """
        return list(self.hives.values())

    def get_hive_history(self, hive_id: str, n: int = 6):
        """
        Retrieves the recent history of a Hive object by its ID.
        Args:
            hive_id (str): The unique identifier of the hive.
            n (int): The number of recent history entries to retrieve. Default is 6.
        Returns:
            List[dict]: A list of the most recent history entries for the specified hive.
        """
        hive = self.get_hive(hive_id)
        return hive.get_recent_history(n) if hive else []
