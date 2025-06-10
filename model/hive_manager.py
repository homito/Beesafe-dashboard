class HiveManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(HiveManager, cls).__new__(cls)
            cls._instance.hives = {}
            cls._instance.observers = []
        return cls._instance

    def update_hive(self, hive_data):
        hive_id = hive_data["hive_id"]
        if hive_id not in self.hives:
            self.hives[hive_id] = Hive(hive_id)
        self.hives[hive_id].update(hive_data)
        self.notify_observers()

    def add_observer(self, observer):
        self.observers.append(observer)

    def notify_observers(self):
        for obs in self.observers:
            obs.update(self.hives)

