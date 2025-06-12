import json
from pathlib import Path
from datetime import datetime


class AlertManager:
    def __init__(self, path="data/alert_history.jsonl"):
        self.file_path = Path(path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        self.history = self._load()

    def _load(self):
        if not self.file_path.exists():
            return []
        with open(self.file_path, "r") as f:
            return [json.loads(line) for line in f.readlines()]

    def save_alert(self, alert_entry):
        self.history.append(alert_entry)
        with open(self.file_path, "a") as f:
            f.write(json.dumps(alert_entry) + "\n")

    def get_history(self, max_entries=100):
        return self.history[-max_entries:]
