from typing import List, Dict
from datetime import datetime


class Hive:
    def __init__(self, hive_id: str):
        self.id = hive_id
        self.data_history: List[Dict] = []

    def update(self, data: Dict):
        """
        Ajoute une nouvelle entrée dans l'historique de la ruche.
        On conserve uniquement les 100 dernières entrées.
        """
        spectrum = [
        data.get("sound_spectrum_1", 0.0),
        data.get("sound_spectrum_2", 0.0),
        data.get("sound_spectrum_3", 0.0),
        data.get("sound_spectrum_4", 0.0)
        ]
        data["sound_spectrum"] = spectrum

        self.data_history.append(data)

        print(f"Nombre d'éléments dans l'historique: {len(self.data_history)}")
        print(f"Dernière entrée: {self.data_history[-1]}")


        # Limite l'historique à 100 entrées pour éviter une surcharge mémoire
        if len(self.data_history) > 100:
            self.data_history.pop(0)

    def get_recent_history(self, n: int = 6) -> List[Dict]:
        """
        Retourne les n dernières données reçues.
        Par défaut : les 6 derniers cycles (≈ 30 secondes).
        """
        return self.data_history[-n:]

    def __repr__(self):
        return f"Hive({self.id}) with {len(self.data_history)} entries"
