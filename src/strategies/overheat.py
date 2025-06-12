"""
Overheat Anomaly Detection Strategy
This module is a concrete implementation of the AnomalyStrategy class.
"""
from strategies.base import AnomalyStrategy


class OverheatAnomaly(AnomalyStrategy):
    """
        Concrete implementation of the AnomalyStrategy class that detects overheat anomalies
    """
    def detect(self, hive_history: list) -> bool:
        """
        Detects overheat anomalies in the hive history.

        This method checks if the last six temperature readings in the hive history
        are all above 37 degrees Celsius, indicating a potential overheat condition.
        Args:
            hive_history (list): A list containing the hive's historical data.
        Returns:
            bool: True if an overheat anomaly is detected, False otherwise.
        """
        if len(hive_history) < 6:
            return False

        last_values = hive_history[-6:]
        return all(entry["temperature"] > 37 for entry in last_values)

    def get_alert_message(self, hive_id: str) -> str:
        """
        Generates an alert message for the detected overheat anomaly.

        This method constructs a message indicating that an overheat condition has been detected
        Args:
            hive_id (str): The unique identifier of the hive.
        Returns:
            str: The alert message to be sent.
        """
        return f"🔥 Surchauffe détectée sur {hive_id} (température > 37°C pendant 30s)"
