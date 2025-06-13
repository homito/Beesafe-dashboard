"""
Constants used across the application.
"""

# Constants for API and data handling
API_URL = "https://beehives-api.esiea.fr/ruches"
FETCH_INTERVAL = 5

# Paths for data storage
HIVE_LOG_PATH = "data/hives/"
ALERT_LOG_PATH = "data/alerts/"

# Maximum number of entries to display in the UI
MAX_DISPLAY = 200

# Anomaly detection thresholds
ANOMALY_THRESHOLDS = {
    "overheat": {
        "duration": 6,
        "criteria": 37
        },
    "silence": {
        "duration": 3,
        "criteria1": 35,
        "criteria2": 0.05
        },
    "swarm": {
        "duration": 3,
        "criteria": 30
        }
}
