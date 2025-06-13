"""
Concrete Anomaly Strategy Module
This module contains concrete implementations of the AnomalyStrategy class.

Classes:
    OverheatAnomaly: Detects overheat anomalies based on temperature readings.
    SilenceAnomaly: Detects silence anomalies based on sound levels and spectrum.
    SwarmAnomaly: Detects swarm anomalies based on hive activity patterns.
"""
import statistics
from src.strategies.anomaly import AnomalyStrategy
from utils.constants import ANOMALY_THRESHOLDS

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
        if len(hive_history) < ANOMALY_THRESHOLDS["overheat"]["duration"]:
            return False

        last_values = hive_history[-(ANOMALY_THRESHOLDS["overheat"]["duration"]):]
        return all(
            entry["temperature"] > ANOMALY_THRESHOLDS["overheat"]["criteria"]
            for entry in last_values
        )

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
        if len(hive_history) < ANOMALY_THRESHOLDS["silence"]["duration"]:
            return False

        last_entries = hive_history[-(ANOMALY_THRESHOLDS["silence"]["duration"]):]

        for entry in last_entries:
            if entry["sound_db"] >= ANOMALY_THRESHOLDS["silence"]["criteria1"]:
                return False

            spectrum = entry.get("sound_spectrum", [])
            if not spectrum or len(spectrum) < 2:
                return False

            std_dev = statistics.stdev(spectrum)
            if std_dev >= ANOMALY_THRESHOLDS["silence"]["criteria2"]:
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
        if len(hive_history) < ANOMALY_THRESHOLDS["swarm"]["duration"]:
            return False

        last_entries = hive_history[-(ANOMALY_THRESHOLDS["swarm"]["duration"]):]

        for entry in last_entries:
            if (
                entry["activity_out"]
                <= entry["activity_in"] + ANOMALY_THRESHOLDS["swarm"]["criteria"]
            ):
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
