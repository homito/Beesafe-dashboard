from strategies.base import AnomalyStrategy


class OverheatAnomaly(AnomalyStrategy):
    """
    Détecte une surchauffe si la température est > 37°C
    pendant au moins 6 cycles consécutifs (≈ 30s).
    """

    def detect(self, hive_history: list) -> bool:
        if len(hive_history) < 6:
            return False

        last_values = hive_history[-6:]
        return all(entry["temperature"] > 37 for entry in last_values)

    def get_alert_message(self, hive_id: str) -> str:
        return f"🔥 Surchauffe détectée sur {hive_id} (température > 37°C pendant 30s)"
