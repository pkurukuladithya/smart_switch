from flask import Flask, render_template, request, jsonify
import serial
import time

app = Flask(__name__)

# CHANGE COM PORT HERE
arduino = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)  # allow Arduino reset

def send_cmd(cmd):
    arduino.write((cmd + "\n").encode())
    time.sleep(0.1)
    return arduino.readline().decode().strip()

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
    app.run(debug=False, host="0.0.0.0", port=5000)
