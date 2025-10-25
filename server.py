from flask import Flask, request, jsonify
from collections import deque
import time

app = Flask(__name__)

# Store active alerts and history
active = {}            # patient_id -> latest alert dict
history = deque(maxlen=1000)  # keeps last 1000 alerts

# ---------------- ROUTES ---------------- #

# Homepage
@app.route('/')
def home():
    return "🚑 Nurse Alert Server is running. Use /alert to send alerts."

# Health check
@app.route('/test')
def test():
    return jsonify({"status": "ok", "message": "Server is working ✅"})

# Post a new alert
@app.route('/alert', methods=['POST'])
def post_alert():
    data = request.get_json()
    if not data:
        return jsonify({"error": "no json"}), 400

    pid = data.get('patient_id', f"unknown_{int(time.time())}")
    alert = {
        "patient_id": pid,
        "message": data.get("message", "no message"),
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
    }

    active[pid] = alert       # Update active alerts
    history.append(alert)     # Log in history
    return jsonify({"status": "alert received", "alert": alert}), 201

# Get all active alerts
@app.route('/alerts', methods=['GET'])
def get_alerts():
    return jsonify(list(active.values()))

# Get alert history
@app.route('/history', methods=['GET'])
def get_history():
    return jsonify(list(history))

# ---------------- MAIN ---------------- #
if __name__ == '__main__':
    app.run(debug=True)
