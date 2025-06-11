import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import threading
import subprocess
from controller.hive_controller import HiveAPIController

def start_polling():
    """Démarre le polling de l'API dans un thread séparé."""
    try:
        print("[INFO] Initialisation du contrôleur HiveAPI...")
        controller = HiveAPIController()
        print("[INFO] Démarrage du polling des données des ruches...")
        controller.start_polling()
    except Exception as e:
        print(f"[ERREUR] Échec du démarrage du polling : {e}")

def main():
    # Initialiser le contrôleur avant tout
    controller = HiveAPIController()
    controller.start_polling()
    
    # Ajouter un délai pour s'assurer que les premières données sont chargées
    import time
    time.sleep(2)  # Attendre 2 secondes
    
    # Lancer Streamlit
    subprocess.run(["streamlit", "run", "views/dashboard.py"])
if __name__ == "__main__":
    main()
