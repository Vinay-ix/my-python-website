# dashboard.py
import streamlit as st
import requests, json, os
from pathlib import Path

API = os.environ.get("ALERT_API", "http://localhost:5000/alerts")
ACK = os.environ.get("ALERT_ACK", "http://localhost:5000/ack/{}")
PATIENT_FILE = "patients.json"

st.set_page_config(page_title="Nurse Emergency Alerts", layout="wide")
st.title("🏥 Nurse Emergency Alerts Dashboard")

# Load patients map
patient_map = {}
if Path(PATIENT_FILE).exists():
    with open(PATIENT_FILE, "r") as f:
        for p in json.load(f):
            patient_map[p["patient_id"]] = p

def fetch():
    try:
        r = requests.get(API, timeout=2)
        if r.status_code == 200:
            return r.json()
    except:
        pass
    return {"active": [], "history": []}

data = fetch()
active = data.get("active", [])
history = data.get("history", [])

col1, col2 = st.columns([2,1])

with col1:
    st.header("Active Alerts")
    if not active:
        st.success("✅ All Patients Stable")
    else:
        for a in active:
            pid = a.get("patient_id", "unknown")
            pname = patient_map.get(pid, {}).get("name", pid)
            room = a.get("room", "")
            st.markdown("---")
            st.error(f"🚨 {a.get('signal_type')} — {pname} (ID: {pid}) | Room {room}")
            st.write("Time:", a.get("timestamp"))
            st.write("Confidence:", a.get("confidence"))
            st.json({"camera": a.get("camera_flags"), "sensors": a.get("sensors")})
            if st.button(f"Acknowledge {pid}", key=f"ack_{pid}"):
                try:
                    requests.post(ACK.format(pid), timeout=2)
                finally:
                    st.experimental_rerun()

with col2:
    st.header("Recent History")
    if history:
        for h in history[:25]:
            pid = h.get("patient_id")
            pname = patient_map.get(pid, {}).get("name", pid)
            st.write(f"- {h.get('timestamp')} — {pname} — {h.get('signal_type')}")
    else:
        st.write("No history yet.")

st.markdown("---")
st.write("Tip: Run server.py, detector_stub.py, and this dashboard at the same time in separate terminals.")
