class Hive:
    def __init__(self, hive_id):
        self.id = hive_id
        self.temperature = None
        self.sound_db = None
        self.sound_spectrum = []
        self.activity_in = None
        self.activity_out = None
        self.history = []

    def update(self, data):
        self.temperature = data["temperature"]
        self.sound_db = data["sound_db"]
        self.sound_spectrum = data["sound_spectrum"]
        self.activity_in = data["activity_in"]
        self.activity_out = data["activity_out"]
        self.history.append(data)