from strategies.base import AnomalyStrategy


class SwarmAnomaly(AnomalyStrategy):
    """
    Détecte un essaimage si :
    activity_out > activity_in + 30
    pendant 3 cycles consécutifs.
    """

    def detect(self, hive_history: list) -> bool:
        if len(hive_history) < 3:
            return False

        last_entries = hive_history[-3:]

        for entry in last_entries:
            if entry["activity_out"] <= entry["activity_in"] + 30:
                return False

        return True

    def get_alert_message(self, hive_id: str) -> str:
        return f"🕊️ Essaimage potentiel détecté sur {hive_id} (sorties massives d'abeilles)"
