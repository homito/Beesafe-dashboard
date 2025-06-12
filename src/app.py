import subprocess
import sys
import os

# S'assurer que le dossier parent est dans le path (utile si tu lances en dehors du projet)
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def main():
    """
    Point d'entrée principal du projet.
    Lance le dashboard Streamlit.
    Utilisable via 'poetry run beesafe' (voir pyproject.toml)
    """
    print("[INFO] Lancement de BeeSafe Dashboard via Streamlit...")
    subprocess.run(["streamlit", "run", "src/views/dashboard.py"])

if __name__ == "__main__":
    main()
