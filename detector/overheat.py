from detector.base import AnomalyDetector
class OverheatDetector(AnomalyDetector):
    def detect(self, hive):
        if hive.temperature and hive.temperature > 37:
            return f"Surchauffe detectée dans {hive.id}"
        return None