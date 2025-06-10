import time
from controller.beesafe_controller import BeeSafeController
from view.dashboard import Dashboard

controller = BeeSafeController()
dashboard = Dashboard()

while True:
    controller.poll_api()
    controller.run_detectors()
    time.sleep(5)