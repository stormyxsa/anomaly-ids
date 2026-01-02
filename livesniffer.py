from scapy.all import sniff, IP, TCP
import joblib
import numpy as np

# Load our "Frozen" brain and scaler
model = joblib.load('ids_model.pkl')
scaler = joblib.load('scaler.pkl')

def process_packet(packet):
    if packet.haslayer(IP) and packet.haslayer(TCP):
        # Extract features (simplified for this example)
        # In a full build, you'd calculate 'duration' and 'byte counts'
        sbytes = len(packet[TCP].payload)
        sttl = packet[IP].ttl
        
        # Create a feature vector that matches our training (e.g., 5 features)
        # We'll use 0 for the features we aren't calculating live right now
        feature_vector = np.array([[0, sbytes, 0, sttl, 0]])
        
        # Scale and Predict
        scaled_vector = scaler.transform(feature_vector)
        prediction = model.predict(scaled_vector)
        
        if prediction == -1:
            print(f"⚠️ ANOMALY DETECTED: Source {packet[IP].src} -> Size: {sbytes}, TTL: {sttl}")

print("Starting Live IDS Sniffer... Press Ctrl+C to stop.")
# sniff(prn=process_packet, count=10)