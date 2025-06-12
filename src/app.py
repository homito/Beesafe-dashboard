import streamlit.web.cli as stcli
import sys

def main():
    """
    Point d'entrée principal du projet.
    Lance le dashboard Streamlit.
    Utilisable via 'poetry run beesafe' (voir pyproject.toml)
    """
    sys.argv = ["streamlit", "run", "src/views/dashboard.py"]
    stcli.main()

if __name__ == "__main__":
    main()
