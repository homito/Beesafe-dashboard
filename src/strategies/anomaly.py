"""
Base class for anomaly detection using the strategy design pattern.
This module provides an abstract definition for implementing custom strategies
and a context class to manage these strategies.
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

class AnomalyContext():
    """
    Context class for managing anomaly detection strategies.
    
    This class allows setting and executing different anomaly detection strategies
    on hive history data.

    Attributes:
        strategy (AnomalyStrategy): The current anomaly detection strategy.
    
    """
    def __init__(self, strategy: AnomalyStrategy):
        self._strategy: AnomalyStrategy = strategy

    def set_strategy(self, strategy: AnomalyStrategy):
        """
        Set a new anomaly detection strategy.
        Args:
            strategy (AnomalyStrategy): An instance of a class implementing
            the anomaly detection strategy.
        """
        self._strategy = strategy

    def detect_anomaly(self, hive_history: list) -> bool:
        """
        Detect anomalies using the current strategy.
        Args:
            hive_history (list): A list containing the hive's historical data.
        Returns:
            bool: True if an anomaly is detected, False otherwise.
        """
        return self._strategy.detect(hive_history)

    def get_alert_message(self, hive_id: str) -> str:
        """
        Generate an alert message for the detected anomaly.
        Args:
            hive_id (str): The unique identifier of the hive.
        Returns:
            str: The alert message to be sent.
        """
        return self._strategy.get_alert_message(hive_id)
