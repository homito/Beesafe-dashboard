import requests
from model.hive_manager import HiveManager
from detector.overheat import OverheatDetector
from detector.silence import SilenceDetector
from detector.swarming import SwarmingDetector

class BeeSafeController:
    def __init__(self):
        self.manager = HiveManager()
        self.detectors = [OverheatDetector(), SilenceDetector(), SwarmingDetector()]

    def poll_api(self):
        response = requests.get("https://beehives-api.esiea.fr/ruches")
        if response.status_code == 200:
            for hive_data in response.json():
                self.manager.update_hive(hive_data)

    def run_detectors(self):
        for hive in self.manager.hives.values():
            for detector in self.detectors:
                result = detector.detect(hive)
                if result:
                    print("[ALERTE]", result)