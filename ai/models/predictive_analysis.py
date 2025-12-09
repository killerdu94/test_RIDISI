import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

# 🔹 Chargement des données
data = pd.read_csv("ai/data/Data_Hackaton_v20241004.csv")

# 🔹 Prétraitement : normalisation des colonnes numériques
numeric_columns = data.select_dtypes(include=["int64", "float64"]).columns
scaler = StandardScaler()
scaled_data = scaler.fit_transform(data[numeric_columns])

# 🔹 Détection d'anomalies
model = IsolationForest(contamination=0.05, random_state=42)
model.fit(scaled_data)
data["anomaly"] = model.predict(scaled_data)

# 🔹 Sauvegarde des résultats complets
data.to_csv("ai/data/anomalies_detected.csv", index=False)

# 🔹 Sauvegarde des anomalies uniquement
anomalies = data[data["anomaly"] == -1]
anomalies.to_csv("ai/data/anomalies_only.csv", index=False)

# 🔹 Affichage
print("Analyse terminée.")
print(f"Nombre d'anomalies détectées : {len(anomalies)}")
print("Extrait des anomalies :")
print(anomalies.head())
