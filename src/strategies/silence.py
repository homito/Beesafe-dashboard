"""
Silence Anomaly Detection Strategy
This module is a concrete implementation of the AnomalyStrategy class.
"""

import statistics
from strategies.base import AnomalyStrategy


class SilenceAnomaly(AnomalyStrategy):
    """
        Concrete implementation of the AnomalyStrategy class that detects silence anomalies.
    """

    def detect(self, hive_history: list) -> bool:
        """
        Detects silence anomalies in the hive history.

        This method checks if the last three entries in the hive history indicate
        abnormal silence conditions. Specifically, it looks for:
        - Sound level below 35 dB
        - A flat sound spectrum (standard deviation of the spectrum < 0.05)
        Args:
            hive_history (list): A list containing the hive's historical data.
        Returns:
            bool: True if an abnormal silence anomaly is detected, False otherwise.
        """
        if len(hive_history) < 3:
            return False

        last_entries = hive_history[-3:]

        for entry in last_entries:
            if entry["sound_db"] >= 35:
                return False

            spectrum = entry.get("sound_spectrum", [])
            if not spectrum or len(spectrum) < 2:
                return False

            std_dev = statistics.stdev(spectrum)
            if std_dev >= 0.05:
                return False

        return True

    def get_alert_message(self, hive_id: str) -> str:
        """
        Generates an alert message for the detected silence anomaly.

        This method constructs a message indicating that a silence condition has been detected
        Args:
            hive_id (str): The unique identifier of the hive.
        Returns:
            str: The alert message to be sent.
        """
        return f"🔇 Silence anormal détecté sur {hive_id} (niveau sonore < 35 dB, spectre plat)"
