"""
Controller handling anomaly detection in hives.
"""
from core.manager import HiveManager
from strategies.concrete_anomaly import OverheatAnomaly, SilenceAnomaly, SwarmAnomaly


class AnomalyController:
    """
    Controller for managing anomaly detection in hives.
    This controller acts as the client implementing the anomaly Strategy design pattern
    and updates the HiveManager Singleton instance.
    Attributes:
        manager (HiveManager): Instance of HiveManager to access hive data.
        strategies (list): List of anomaly detection strategies to apply.
    """
    def __init__(self):
        self.manager = HiveManager.get_instance()

        # List of strategies to detect anomalies
        self.strategies = [
            OverheatAnomaly(),
            SilenceAnomaly(),
            SwarmAnomaly()
        ]

    def detect_anomalies(self):
        """
        Detects anomalies in the managed hives using the defined strategies.
        This method iterates through all hives managed by HiveManager,
        retrieves their recent history, and applies each strategy to detect anomalies.
        Returns:
            list: A list of alert messages for detected anomalies.
        """
        alerts = []

        for hive in self.manager.get_all_hives():
            history = hive.get_recent_history()
            for strategy in self.strategies:
                if strategy.detect(history):
                    alerts.append(strategy.get_alert_message(hive.id))

        return alerts

    def add_strategy(self, strategy):
        """
        Adds a new anomaly detection strategy to the controller.
        Args:
            strategy: An instance of a class implementing the anomaly detection strategy.
        """
        self.strategies.append(strategy)
