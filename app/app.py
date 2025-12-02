import os
import time
import serial
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

SERIAL_PORT = os.getenv("SMART_SWITCH_SERIAL_PORT", "COM3")
BAUD_RATE = int(os.getenv("SMART_SWITCH_SERIAL_BAUD", "9600"))
arduino = None


def ensure_serial():
    """Open the serial port if needed and return whether it is available."""
    global arduino
    if arduino and arduino.is_open:
        return True
    try:
        arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        time.sleep(2)  # allow Arduino reset
        return True
    except Exception as e:
        print(f"ERROR: Cannot open serial port - {e}")
        arduino = None
        return False

def send_cmd(cmd):
    if not ensure_serial():
        return "ERROR: Serial port not available"
    try:
        arduino.write((cmd + "\n").encode())
        time.sleep(0.1)
        return arduino.readline().decode().strip()
    except Exception as e:
        return f"ERROR: {e}"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/control", methods=["POST"])
def control():
    relay = request.json.get("relay", "").strip().lower()
    action = request.json.get("action", "").strip().lower()

    relay_map = {
        "relay1": "1",
        "relay2": "2",
        "relay3": "3",
        "relay4": "4",
    }
    relay_id = relay_map.get(relay)
    if not relay_id or action not in {"on", "off"}:
        return jsonify({"result": "ERROR: Invalid relay or action"}), 400

    cmd = f"{relay_id}:{action.upper()}"
    result = send_cmd(cmd)
    return jsonify({"result": result})

@app.route("/all", methods=["POST"])
def all_relays():
    action = request.json.get("action", "").strip().lower()
    if action not in {"on", "off"}:
        return jsonify({"result": "ERROR: Invalid action"}), 400
    cmd = f"ALL:{action.upper()}"
    result = send_cmd(cmd)
    return jsonify({"result": result})

if __name__ == "__main__":
    try:
        app.run(debug=False, host="0.0.0.0", port=5000)
    finally:
        if arduino and arduino.is_open:
            arduino.close()
