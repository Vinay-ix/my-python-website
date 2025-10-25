# from flask import Flask, render_template, jsonify, request
# from collections import deque
# import time

# app = Flask(__name__)

# # Active alerts and history
# active_alerts = {}
# history = deque(maxlen=50)

# @app.route('/')
# def dashboard():
#     return render_template('dashboard.html')

# @app.route('/alert', methods=['POST'])
# def post_alert():
#     data = request.get_json()
#     required_fields = ["patient_id", "name", "bed", "ward", "emergency_type"]
#     if not data or not all(field in data for field in required_fields):
#         return jsonify({"error": "Missing fields"}), 400

#     pid = data['patient_id']
#     alert_time = time.strftime("%H:%M:%S")
#     alert = {
#         "patient_id": pid,
#         "name": data['name'],
#         "bed": data['bed'],
#         "ward": data['ward'],
#         "emergency_type": data['emergency_type'],
#         "time": alert_time
#     }

#     # Add to active alerts
#     active_alerts[pid] = alert
#     # Add to history
#     history.appendleft(alert)

#     return jsonify({"message": "Alert received"}), 200

# @app.route('/get_alerts', methods=['GET'])
# def get_alerts():
#     return jsonify({
#         "active": list(active_alerts.values()),
#         "history": list(history)
#     })

# @app.route('/remove_alert/<patient_id>', methods=['POST'])
# def remove_alert(patient_id):
#     if patient_id in active_alerts:
#         del active_alerts[patient_id]
#     return jsonify({"message": "Alert removed"}), 200

# if __name__ == "__main__":
#     # host='0.0.0.0' allows Raspberry Pi or other devices on Wi-Fi to access
#     app.run(host='0.0.0.0', port=5000, debug=True)



from flask import Flask, request, render_template, jsonify
from collections import deque

app = Flask(__name__)

# Store recent alerts (you can replace with database later)
alerts = deque(maxlen=100)

@app.route('/')
def dashboard():
    """Render dashboard web page"""
    return render_template('dashboard.html')

@app.route('/alerts_json')
def get_alerts():
    """Send alerts to dashboard (AJAX)"""
    return jsonify(list(alerts))

@app.route('/alert', methods=['POST'])
def receive_alert():
    """Receive sensor data from microcontroller"""
    data = request.get_json()
    if not data:
        return jsonify({"error": "no data received"}), 400

    # Add alert to memory
    alerts.appendleft(data)
    print("✅ Received alert:", data)
    return jsonify({"status": "ok"}), 200

if __name__ == '__main__':
    # Important: allows other devices on Wi-Fi to access
    app.run(host='0.0.0.0', port=5000, debug=False)
