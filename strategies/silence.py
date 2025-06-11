from strategies.base import AnomalyStrategy
import statistics


class SilenceAnomaly(AnomalyStrategy):
    """
    Détecte un silence anormal si :
    - sound_db < 35 dB
    - le spectre est plat (écart-type < 0.05)
    pendant 3 cycles consécutifs.
    """

    def detect(self, hive_history: list) -> bool:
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
        return f"🔇 Silence anormal détecté sur {hive_id} (niveau sonore < 35 dB, spectre plat)"
