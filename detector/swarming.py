from detector.base import AnomalyDetector
class SwarmingDetector(AnomalyDetector):
    def detect(self, hive):
        if hive.activity_out and hive.activity_in:
            if hive.activity_out > hive.activity_in + 30:
                return f"Essaimage potentiel dans {hive.id}"
        return None
