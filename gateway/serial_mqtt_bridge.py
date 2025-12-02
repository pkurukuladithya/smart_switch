"""
Simple MQTT-to-serial bridge for Smart Switch.

Behavior closely matches your earlier working version:
- Subscribes to home/smart_switch/relay/# and forwards payload to Arduino as "<relay>:<payload>\n"
- Prints any serial output from the Arduino
"""

import time

import paho.mqtt.client as mqtt
import serial

# ------------------------------
# Hard-coded settings
# ------------------------------
MQTT_BROKER = "c005101261304b20a212d3d7ccabe4e5.s1.eu.hivemq.cloud"
MQTT_PORT = 8883
MQTT_USERNAME = "praveena"
MQTT_PASSWORD = "Chandanee23$"
MQTT_TOPIC = "home/smart_switch/relay"
MQTT_STATE_TOPIC = "home/smart_switch/state"

SERIAL_PORT = "COM3"
BAUD_RATE = 9600

ser = None
mqtt_client = None


def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT broker with rc =", rc)
    client.subscribe(MQTT_TOPIC + "/#")


def on_message(client, userdata, msg):
    global ser
    payload = msg.payload.decode().strip()
    topic = msg.topic

    print(f"[MQTT] {topic} -> {payload}")

    relay_num = topic.split("/")[-1]
    command = f"{relay_num}:{payload}\n"
    print("[SERIAL] Sending:", command.strip())

    if ser and ser.is_open:
        try:
            ser.write(command.encode())
        except Exception as e:
            print("ERROR writing to serial:", e)


def publish_state_from_ack(line: str):
    """
    Parse ACK:<relay>:<state> and publish to MQTT_STATE_TOPIC/<relay>.
    """
    global mqtt_client
    payload = line[4:]
    parts = [p.strip().upper() for p in payload.replace(" ", ":").split(":") if p.strip()]
    if len(parts) < 2:
        return
    relay, state = parts[0], parts[1]
    if relay not in {"1", "2", "3", "4", "ALL"}:
        return
    if state not in {"ON", "OFF"}:
        return

    if mqtt_client:
        topic = f"{MQTT_STATE_TOPIC}/{relay}"
        try:
            mqtt_client.publish(topic, state, qos=0, retain=False)
            print(f"[MQTT] Published state {state} -> {topic}")
            if relay == "ALL":
                for r in ("1", "2", "3", "4"):
                    mqtt_client.publish(f"{MQTT_STATE_TOPIC}/{r}", state, qos=0, retain=False)
        except Exception as e:
            print("ERROR publishing state:", e)


def main():
    global ser, mqtt_client

    print("Opening serial port", SERIAL_PORT)
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        time.sleep(2)
        print("Serial Connected to", SERIAL_PORT)
    except Exception as e:
        print("ERROR: Could not open serial port!", e)
        return

    client = mqtt.Client()
    client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD)
    client.tls_set()  # HiveMQ serverless uses TLS
    client.on_connect = on_connect
    client.on_message = on_message

    print("Connecting to MQTT broker...")
    client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)
    client.loop_start()
    mqtt_client = client

    print("\n===== SERIAL <-> MQTT BRIDGE RUNNING =====\n")

    try:
        while True:
            if ser.in_waiting > 0:
                data = ser.readline().decode(errors="ignore").strip()
                if data:
                    print("[SERIAL] Arduino says:", data)
                    if data.startswith("ACK:"):
                        publish_state_from_ack(data)
            time.sleep(0.05)
    except KeyboardInterrupt:
        print("\nStopping bridge...")
    finally:
        client.loop_stop()
        try:
            client.disconnect()
        except Exception:
            pass
        if ser and ser.is_open:
            ser.close()
        print("Closed cleanly.")


if __name__ == "__main__":
    main()
