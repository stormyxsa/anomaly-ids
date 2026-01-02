import joblib
import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix

# 1. Load the 'frozen' brain and scaler
try:
    model = joblib.load('ids_model.pkl')
    scaler = joblib.load('scaler.pkl')
    print("[+] Model and Scaler loaded successfully.")
except:
    print("[X] Error: Could not find saved model files.")

# 2. Load the Testing Dataset (Data the model has NEVER seen)
TEST_DATA = "UNSW_NB15_training-set.csv"
features = ['dur', 'sbytes', 'dbytes', 'sttl', 'dttl']

df_test = pd.read_csv(TEST_DATA)
X_test = df_test[features].fillna(0)
y_true = df_test['label'] # 1 = Attack, 0 = Normal

# 3. Process and Predict
X_test_scaled = scaler.transform(X_test) # Use the SAME scaler from training!
raw_preds = model.predict(X_test_scaled)

# Convert Isolation Forest (-1/1) to Dataset (1/0)
# -1 (Anomaly) becomes 1 (Attack)
# 1 (Normal) becomes 0 (Normal)
y_pred = [1 if p == -1 else 0 for p in raw_preds]

# 4. The Final Grade
print("\n--- FINAL VALIDATION REPORT ---")
print(classification_report(y_true, y_pred, target_names=['Normal', 'Attack']))