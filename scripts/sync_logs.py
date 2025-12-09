import requests
from elasticsearch import Elasticsearch
from datetime import datetime, timedelta

# Configuration
ES_HOST = "elasticsearch-host"
SPLUNK_HOST = "splunk-host"
SPLUNK_TOKEN = "YOUR_SPLUNK_HEC_TOKEN"
INDEX_PATTERN = "auth_logs-*"

# Connexion à Elasticsearch
es = Elasticsearch([ES_HOST])

def sync_logs():
    # Récupérer les logs des dernières 24h
    now = datetime.utcnow()
    yesterday = now - timedelta(hours=24)
    query = {
        "query": {
            "range": {
                "@timestamp": {
                    "gte": yesterday.isoformat(),
                    "lte": now.isoformat()
                }
            }
        }
    }

    # Recherche dans Elasticsearch
    logs = es.search(index=INDEX_PATTERN, body=query, size=10000)

    # Envoyer à Splunk via HEC
    splunk_url = f"https://{SPLUNK_HOST}:8088/services/collector"
    headers = {"Authorization": f"Splunk {SPLUNK_TOKEN}"}

    for log in logs["hits"]["hits"]:
        try:
            response = requests.post(
                splunk_url,
                json={"event": log["_source"]},
                headers=headers,
                verify=False  # Désactive la vérification SSL pour les tests (à activer en prod)
            )
            if response.status_code != 200:
                print(f"Erreur lors de l'envoi du log {log['_id']}: {response.text}")
        except Exception as e:
            print(f"Exception pour le log {log['_id']}: {str(e)}")

if __name__ == "__main__":
    sync_logs()
