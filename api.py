# api.py
import requests

def fetch_data():
    url = "https://beehives-api.esiea.fr/ruches"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        print("Erreur API :", response.status_code)
        return []
