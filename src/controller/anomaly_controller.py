from core.manager import HiveManager
from strategies.overheat import OverheatAnomaly
from strategies.silence import SilenceAnomaly
from strategies.swarm import SwarmAnomaly


class AnomalyController:
    def __init__(self):
        self.manager = HiveManager.get_instance()

        # Liste des stratégies à appliquer à chaque ruche
        self.strategies = [
            OverheatAnomaly(),
            SilenceAnomaly(),
            SwarmAnomaly()
        ]

    def detect_anomalies(self):
        """
        Parcourt chaque ruche, applique les stratégies
        et retourne une liste de messages d'alerte.
        """
        alerts = []

        for hive in self.manager.get_all_hives():
            history = hive.get_recent_history()
            for strategy in self.strategies:
                if strategy.detect(history):
                    alerts.append(strategy.get_alert_message(hive.id))

        return alerts
