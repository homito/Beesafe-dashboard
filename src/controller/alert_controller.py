"""
Alert Manager Module handler
This module manages alert history for the Hive system.
"""
import json
from pathlib import Path
from utils.constants import ALERT_LOG_PATH

class AlertController:
    """
    AlertController is responsible for controlling the alert history.
    It handles loading, saving, and retrieving alert entries from a JSONL file.
    Attributes:
        file_path (Path): The path to the alert history file.
        history (List[dict]): A list of alert entries loaded from the history file.
    """
    def __init__(self, path=ALERT_LOG_PATH + "alert_history.jsonl"):
        self.file_path = Path(path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        self.history = self._load()

    def _load(self):
        """
        Loads the alert history from the file.
        Returns:
            List[dict]: A list of alert entries loaded from the history file.
        """
        if not self.file_path.exists():
            return []
        with open(self.file_path, "r", encoding="utf-8") as f:
            return [json.loads(line) for line in f.readlines()]

    def save_alert(self, alert_entry):
        """
        Saves an alert entry to the history file.
        Args:
            alert_entry (dict): A dictionary containing the alert details, such as timestamp,
                                hive_id, type, and message.
        """
        self.history.append(alert_entry)
        with open(self.file_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(alert_entry) + "\n")

    def get_history(self, max_entries=100):
        """
        Retrieves the alert history, limited to the most recent entries.
        Args:
            max_entries (int): The maximum number of entries to retrieve from the history.
                               Defaults to 100.
        Returns:
            List[dict]: A list of the most recent alert entries, limited to `max_entries`.
        """
        return self.history[-max_entries:]
