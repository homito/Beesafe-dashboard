import numpy as np
from detector.base import AnomalyDetector
class SilenceDetector(AnomalyDetector):
    def detect(self, hive):
        if hive.sound_db and hive.sound_db < 35:
            std_dev = np.std(hive.sound_spectrum)
            if std_dev < 0.05:
                return f"Silence anormal detecté dans {hive.id}"
        return None
