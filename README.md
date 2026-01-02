Anomaly-Based IDS with Isolation Forest
A machine learning-driven Intrusion Detection System (IDS) that identifies network threats by detecting statistical anomalies in traffic flow. This project utilizes the UNSW-NB15 dataset features to distinguish between benign activity and potential attacks.

🚀 How It Works
The system uses an Isolation Forest algorithm, which works by isolating observations by randomly selecting a feature and then randomly selecting a split value between the maximum and minimum values of the selected feature.

Detection Pipeline:
Ingestion: Processes network flow data (CSV format).

Preprocessing: Scales five key network features (dur, sbytes, dbytes, sttl, dttl) using StandardScaler.

Analysis: The Analytics Engine calculates "anomaly scores."

Root Cause Analysis: For every flagged anomaly, the system calculates which feature (e.g., source bytes or duration) contributed most to the deviance.

🛠️ Tech Stack
Python 3.x

Scikit-Learn: Machine learning modeling (Isolation Forest).

Pandas/NumPy: Data manipulation.

Joblib: Model persistence and serialization.

📦 Installation & Setup
  i advise you make a venv
1. Clone & Environment
Bash

# Clone the repo (Once created)
git clone https://github.com/yourusername/anomaly-ids.git
cd anomaly-ids

# Install dependencies
pip install -r requirements.txt
2. Dataset
This project is configured for the UNSW-NB15 dataset. Ensure the UNSW_NB15_training-set.csv file is in the root directory.

3. Usage
Run the main script to train the model and generate an anomaly report:

Bash

python main.py
📊 Root Cause Analysis Example
When an anomaly is detected, the system outputs a deviance report to help security analysts understand the threat:

i also added some testers: livesniffer.py and validate_ids.py

ENJOY!!

Plaintext

[!] Root Cause Analysis (Anomaly Drivers):
 -> sbytes: 4.82 deviance
 -> dur: 2.15 deviance
 -> sttl: 0.89 deviance