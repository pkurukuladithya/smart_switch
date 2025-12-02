from flask import Flask, render_template, request, jsonify
import serial
import time

app = Flask(__name__)

# CHANGE COM PORT HERE
try:
    arduino = serial.Serial('COM3', 9600, timeout=1)
    time.sleep(2)  # allow Arduino reset
except Exception as e:
    print(f"ERROR: Cannot open serial port - {e}")
    arduino = None

def send_cmd(cmd):
    if not arduino or not arduino.is_open:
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
    relay = request.json.get("relay")
    action = request.json.get("action")
    cmd = f"{relay}_{action}"
    result = send_cmd(cmd)
    return jsonify({"result": result})

@app.route("/all", methods=["POST"])
def all_relays():
    action = request.json.get("action")
    cmd = f"all_{action}"
    result = send_cmd(cmd)
    return jsonify({"result": result})

if __name__ == "__main__":
    try:
        app.run(debug=False, host="0.0.0.0", port=5000)
    finally:
        if arduino and arduino.is_open:
            arduino.close()
