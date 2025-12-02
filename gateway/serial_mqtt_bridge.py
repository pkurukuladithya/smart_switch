import serial
import paho.mqtt.client as mqtt
import time

# ------------------------------
# MQTT SETTINGS (HiveMQ Serverless)
# ------------------------------
MQTT_BROKER = "c005101261304b20a212d3d7ccabe4e5.s1.eu.hivemq.cloud"
MQTT_PORT = 8883
MQTT_USERNAME = "praveena"
MQTT_PASSWORD = "Chandanee23$"

# Topic format:
# home/smart_switch/relay/1
# home/smart_switch/relay/2
# etc.
MQTT_TOPIC = "home/smart_switch/relay"

# ------------------------------
# SERIAL SETTINGS
# ------------------------------
SERIAL_PORT = "COM3"
BAUD_RATE = 9600

ser = None  # global serial reference


# ----------------------------------------------------
# MQTT CALLBACKS
# ----------------------------------------------------
def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT broker with rc =", rc)
    # Subscribe to ALL relay commands
    client.subscribe(MQTT_TOPIC + "/#")


def on_message(client, userdata, msg):
    global ser
    payload = msg.payload.decode()
    topic = msg.topic

    print(f"[MQTT] {topic} → {payload}")

    # Extract relay number from topic
    # Example: home/smart_switch/relay/2  → "2"
    relay_num = topic.split("/")[-1]

    # Command format for Arduino:  "2:ON\n"
    command = f"{relay_num}:{payload}\n"
    print("[SERIAL] Sending:", command.strip())

    if ser:
        ser.write(command.encode())


# ----------------------------------------------------
# SERIAL INITIALIZATION
# ----------------------------------------------------
print("Opening serial port", SERIAL_PORT)

try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)
    print("Serial Connected to", SERIAL_PORT)
except Exception as e:
    print("ERROR: Could not open serial port!", e)
    exit(1)


# ----------------------------------------------------
# MQTT INITIALIZATION
# ----------------------------------------------------
client = mqtt.Client()               # MQTT v3.1.1 (works best with HiveMQ)
client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD)

# TLS enabled — no custom CA needed for serverless plan
client.tls_set()

client.on_connect = on_connect
client.on_message = on_message

print("Connecting to MQTT broker...")
client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)

# Start MQTT network loop
client.loop_start()

print("\n===== SERIAL ↔ MQTT BRIDGE RUNNING =====\n")


# ----------------------------------------------------
# MAIN LOOP (Monitor Serial output)
# ----------------------------------------------------
try:
    while True:
        if ser.in_waiting > 0:
            data = ser.readline().decode(errors="ignore").strip()
            if data:
                print("[SERIAL] Arduino says:", data)

        time.sleep(0.1)

except KeyboardInterrupt:
    print("\nStopping bridge...")

finally:
    client.loop_stop()
    if ser:
        ser.close()

    print("Closed cleanly.")
