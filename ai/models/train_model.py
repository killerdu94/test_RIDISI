import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import joblib
import logging
import os

#  Configuration des logs
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 📁 Chemins
DATA_PATH = "ai/data/Data_Hackaton_v20241004.csv"
MODEL_PATH = "ai/models/anomaly_model.pkl"

def load_data(path):
    try:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Fichier introuvable : {path}")
        df = pd.read_csv(path)
        logger.info(f"Données chargées depuis {path}")
        return df
    except Exception as e:
        logger.error(f"Erreur de chargement : {e}")
        return None

def preprocess(df):
    try:
        df = df.drop(columns=["log_id", "timestamp"], errors="ignore")
        df = pd.get_dummies(df, drop_first=True)

        if "is_anomaly" in df.columns:
            X = df.drop(columns=["is_anomaly"])
            y = df["is_anomaly"]
        else:
            X = df.copy()
            y = pd.Series([0] * len(df))

        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

        logger.info("Prétraitement terminé.")
        return X_scaled, y, scaler
    except Exception as e:
        logger.error(f"Erreur de prétraitement : {e}")
        return None, None, None

def train(X, y):
    try:
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        model = IsolationForest(n_estimators=100, contamination="auto", random_state=42)
        model.fit(X_train)

        y_pred = model.predict(X_test)
        y_pred = [1 if p == -1 else 0 for p in y_pred]

        logger.info("📊 Évaluation du modèle :")
        logger.info(classification_report(y_test, y_pred))
        logger.info(f"Matrice de confusion :\n{confusion_matrix(y_test, y_pred)}")
        logger.info(f"Précision : {accuracy_score(y_test, y_pred)}")

        return model
    except Exception as e:
        logger.error(f"Erreur d'entraînement : {e}")
        return None

def save(model, scaler, path):
    try:
        joblib.dump({"model": model, "scaler": scaler}, path)
        logger.info(f"Modèle sauvegardé à {path}")
    except Exception as e:
        logger.error(f"Erreur de sauvegarde : {e}")

def main():
    df = load_data(DATA_PATH)
    if df is None: return

    X, y, scaler = preprocess(df)
    if X is None or y is None: return

    model = train(X, y)
    if model is None: return

    save(model, scaler, MODEL_PATH)

if __name__ == "__main__":
    main()