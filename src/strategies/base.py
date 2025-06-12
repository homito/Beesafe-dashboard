"""
Base class for anomaly detection using the strategy design pattern.
This module provides an abstract definition for implementing custom strategies.
"""
from abc import ABC, abstractmethod


class AnomalyStrategy(ABC):
    """
    Abstract base class for anomaly detection strategies.
    
    This class defines the interface for detecting anomalies in hive history
    and generating alert messages.
    """
    @abstractmethod
    def detect(self, hive_history: list) -> bool:
        """
        Detect anomalies in the hive history.
        Args:
            hive_history (list): A list containing the hive's historical data.
        Returns:
            bool: True if an anomaly is detected, False otherwise.
        """

    @abstractmethod
    def get_alert_message(self, hive_id: str) -> str:
        """
        Generate an alert message for the detected anomaly.
        Args:
            hive_id (str): The unique identifier of the hive.
        Returns:
            str: The alert message to be sent.
        """
