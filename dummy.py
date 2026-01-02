import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib

# -- 1. THE DATA PIPELINE --
class IDSDataLoader:
    def __init__(self, path):
        self.path = path
        self.scaler = StandardScaler()
        # Fixed typo: 'sbytes' instead of 'sybytes'
        self.feature_cols = ['dur', 'sbytes', 'dbytes', 'sttl', 'dttl']
        
    def get_clean_data(self):
        df = pd.read_csv(self.path)
        X = df[self.feature_cols].fillna(0)
        
        # We scale inside the loader to keep the 'Main' block clean
        X_scaled = self.scaler.fit_transform(X)
        return X_scaled, df['label'], self.feature_cols

# -- 2. THE ANALYTICS ENGINE --
def run_ids(X, contamination_rate=0.03):
    model = IsolationForest(contamination=contamination_rate, random_state=42)
    print(f"[*] Training Isolation Forest (Sensitivity: {contamination_rate})...")
    
    predictions = model.fit_predict(X)
    return model, predictions

def explain_anomalies(X_scaled, predictions, feature_names):
    anomalies = X_scaled[predictions == -1]
    if len(anomalies) == 0:
        return
    
    importance = np.mean(np.abs(anomalies), axis=0)
    report = sorted(zip(feature_names, importance), key=lambda x: x[1], reverse=True)
    
    print("\n[!] Root Cause Analysis (Anomaly Drivers):")
    for feature, score in report:
        print(f" -> {feature}: {score:.2f} deviance")

# -- 3. SYSTEM EXECUTION --
if __name__ == "__main__":
    DATA_PATH = "UNSW_NB15_training-set.csv"
    
    try:
        # Load and Preprocess
        loader = IDSDataLoader(DATA_PATH)
        X_scaled, y_true, feat_names = loader.get_clean_data()
        
        # Train and Detect
        model, results = run_ids(X_scaled)
        
        # Report
        num_anomalies = (results == -1).sum()
        print(f"[+] Detection Complete. {num_anomalies} anomalies flagged.")
        explain_anomalies(X_scaled, results, feat_names)

        # Persistence
        joblib.dump(model, 'ids_model.pkl')
        joblib.dump(loader.scaler, 'scaler.pkl')
        print("\n[+] Model and Scaler exported successfully.")

    except FileNotFoundError:
        print("[X] Error: Dataset file not found.")