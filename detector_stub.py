# detector_stub.py
import time, random, json, requests
from datetime import datetime
import os

SERVER = os.environ.get("ALERT_SERVER", "http://localhost:5000/alert")
PATIENTS_FILE = "patients.json"

# Load patients list
with open(PATIENTS_FILE, "r") as f:
    patients = json.load(f)

print("[DETECTOR-STUB] Sending simulated alerts to", SERVER)
try:
    while True:
        time.sleep(6)  # check every 6 seconds
        # Randomly decide whether to emit an alert (30% chance)
        if random.random() < 0.30:
            p = random.choice(patients)
            hr = random.randint(55, 140)
            spo2 = random.randint(85, 99)
            accel = {"x": round(random.uniform(-2,2), 3),
                     "y": round(random.uniform(-2,2), 3),
                     "z": round(random.uniform(-2,2), 3)}
            payload = {
                "patient_id": p["patient_id"],
                "patient_name": p["name"],
                "room": p["room"],
                "timestamp": datetime.now().isoformat(),
                "signal_type": random.choice(["help_signal", "seizure_rigidity_awake", "fall_detected"]),
                "confidence": round(random.uniform(0.6, 0.99), 2),
                "camera_flags": {"avg_ear": round(random.uniform(0.15,0.35), 3), "blink_count": random.randint(0,4), "gesture_type": random.choice(["fist","peace","none"])},
                "sensors": {"heart_rate": hr, "spo2": spo2, "accel": accel},
                "notes": "Simulated event"
            }
            try:
                r = requests.post(SERVER, json=payload, timeout=2)
                print(f"[DETECTOR-STUB] Sent alert for {p['patient_id']} -> {payload['signal_type']} (resp {r.status_code})")
            except Exception as e:
                print("[DETECTOR-STUB] Error sending alert:", e)
        else:
            print("[DETECTOR-STUB] No event this cycle.")
except KeyboardInterrupt:
    print("Stopped detector stub.")
