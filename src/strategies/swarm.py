"""
Silence Anomaly Detection Strategy
This module is a concrete implementation of the AnomalyStrategy class.
"""
from strategies.base import AnomalyStrategy


class SwarmAnomaly(AnomalyStrategy):
    """
        Concrete implementation of the AnomalyStrategy class that detects swarm anomalies
    """

    def detect(self, hive_history: list) -> bool:
        """
            Detects a swarming anomaly in the hive activity.

            This method identifies a potential swarming event if the outgoing activity
            exceeds the incoming activity by more than 30 for three consecutive cycles.
            Args:
                hive_history (list): A list containing the hive's historical activity data.
            Returns:
                bool: True if a swarming anomaly is detected, False otherwise.
        """
        if len(hive_history) < 3:
            return False

        last_entries = hive_history[-3:]

        for entry in last_entries:
            if entry["activity_out"] <= entry["activity_in"] + 30:
                return False

        return True

    def get_alert_message(self, hive_id: str) -> str:
        """
        Generates an alert message for the swarm overheat anomaly.

        This method constructs a message indicating that a swarm condition has been detected
        Args:
            hive_id (str): The unique identifier of the hive.
        Returns:
            str: The alert message to be sent.
        """
        return f"🕊️ Essaimage potentiel détecté sur {hive_id} (sorties massives d'abeilles)"
