import requests
import json

# URL de l'API du SOC
SOC_API_URL = "https://soc.dirisi.mil/api/alerts"

# Fonction pour envoyer une alerte
def send_alert(alert_data):
    headers = {"Content-Type": "application/json"}
    response = requests.post(SOC_API_URL, data=json.dumps(alert_data), headers=headers)
    if response.status_code == 200:
        print("Alerte envoyée avec succès au SOC.")
    else:
        print(f"Échec de l'envoi de l'alerte. Code d'erreur : {response.status_code}")

# Exemple d'alerte
alert_data = {
    "timestamp": "2025-09-07T12:00:00Z",
    "source_ip": "192.168.1.100",
    "destination_ip": "10.0.0.5",
    "threat_level": "high",
    "description": "Tentative de connexion suspecte détectée par Suricata."
}

send_alert(alert_data)
