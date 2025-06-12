from abc import ABC, abstractmethod


class AnomalyStrategy(ABC):
    @abstractmethod
    def detect(self, hive_history: list) -> bool:
        """Analyse un historique et retourne True si une anomalie est détectée."""
        pass

    @abstractmethod
    def get_alert_message(self, hive_id: str) -> str:
        """Retourne un message d'alerte en cas de détection."""
        pass
