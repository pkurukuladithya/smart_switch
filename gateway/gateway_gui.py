"""
GUI launcher for the Smart Switch gateway.

- Uses the same hard-coded settings as serial_mqtt_bridge.py
- Subscribes to home/smart_switch/relay/# and forwards "<relay>:<payload>\\n" to the Arduino
- Shows live MQTT/serial status and streaming logs
"""

import queue
import threading
import time
import tkinter as tk
from tkinter import scrolledtext, ttk

import paho.mqtt.client as mqtt
import serial

# ------------------------------
# Hard-coded settings (match serial_mqtt_bridge.py)
# ------------------------------
MQTT_BROKER = "c005101261304b20a212d3d7ccabe4e5.s1.eu.hivemq.cloud"
MQTT_PORT = 8883
MQTT_USERNAME = "praveena"
MQTT_PASSWORD = "Chandanee23$"
MQTT_TOPIC = "home/smart_switch/relay"
MQTT_STATE_TOPIC = "home/smart_switch/state"

SERIAL_PORT = "COM3"
BAUD_RATE = 9600


class GatewayApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Smart Switch Gateway")

        self.log_queue: queue.Queue[str] = queue.Queue()
        self.status_queue: queue.Queue[tuple[str, str]] = queue.Queue()

        self.mqtt_status = tk.StringVar(value="Offline")
        self.serial_status = tk.StringVar(value="Offline")
        self.state_status = tk.StringVar(value="1=OFF, 2=OFF, 3=OFF, 4=OFF")
        self.state_map = {"1": "OFF", "2": "OFF", "3": "OFF", "4": "OFF"}

        self.client: mqtt.Client | None = None
        self.ser: serial.Serial | None = None
        self.stop_event = threading.Event()
        self.bridge_thread: threading.Thread | None = None
        self.running = False

        self._build_ui()

        # start automatically
        self.start_bridge()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.after(200, self._drain_queues)

    # UI -------------------------------------------------
    def _build_ui(self):
        self._setup_styles()

        header = ttk.Frame(self.root, padding=12)
        header.grid(row=0, column=0, sticky="ew")

        title = ttk.Label(header, text="Smart Switch Gateway", style="Title.TLabel")
        title.grid(row=0, column=0, sticky="w", pady=(0, 6))

        stat_frame = ttk.Frame(header)
        stat_frame.grid(row=1, column=0, sticky="w")

        ttk.Label(stat_frame, text="MQTT:", style="LabelBold.TLabel").grid(row=0, column=0, sticky="w", padx=(0, 6))
        ttk.Label(stat_frame, textvariable=self.mqtt_status, style="Value.TLabel").grid(row=0, column=1, sticky="w")

        ttk.Label(stat_frame, text="Serial:", style="LabelBold.TLabel").grid(row=1, column=0, sticky="w", padx=(0, 6))
        ttk.Label(stat_frame, textvariable=self.serial_status, style="Value.TLabel").grid(row=1, column=1, sticky="w")

        ttk.Label(stat_frame, text="Relays:", style="LabelBold.TLabel").grid(row=2, column=0, sticky="w", padx=(0, 6))
        ttk.Label(stat_frame, textvariable=self.state_status, style="Value.TLabel").grid(row=2, column=1, sticky="w")

        controls = ttk.Frame(self.root, padding=10)
        controls.grid(row=1, column=0, sticky="ew")
        self.start_btn = ttk.Button(controls, text="Start Gateway", command=self.start_bridge)
        self.start_btn.grid(row=0, column=0, padx=6)
        self.stop_btn = ttk.Button(controls, text="Stop Gateway", command=self.stop_bridge, state="disabled")
        self.stop_btn.grid(row=0, column=1, padx=6)
        ttk.Button(controls, text="Reset State View", command=self._reset_state_display).grid(row=0, column=2, padx=6)

        log_frame = ttk.LabelFrame(self.root, text="Activity", padding=10)
        log_frame.grid(row=2, column=0, sticky="nsew", padx=10, pady=(0, 10))
        self.log_view = scrolledtext.ScrolledText(log_frame, width=90, height=18, state="disabled", font=("Consolas", 9))
        self.log_view.grid(row=0, column=0, sticky="nsew")
        log_frame.rowconfigure(0, weight=1)
        log_frame.columnconfigure(0, weight=1)

        self.root.rowconfigure(2, weight=1)
        self.root.columnconfigure(0, weight=1)

    # Bridge lifecycle -----------------------------------
    def start_bridge(self):
        if self.running:
            return
        self.stop_event.clear()
        self.bridge_thread = threading.Thread(target=self._bridge_loop, daemon=True)
        self.bridge_thread.start()
        self.running = True
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        self._log("Gateway starting...")

    def stop_bridge(self):
        if not self.running:
            return
        self._log("Stopping gateway...")
        self.stop_event.set()
        if self.bridge_thread and self.bridge_thread.is_alive():
            self.bridge_thread.join(timeout=2)
        self.bridge_thread = None
        self.running = False
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")

    def _bridge_loop(self):
        # Serial init
        try:
            self.ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
            time.sleep(2)
            self._status("serial", f"online ({SERIAL_PORT} @ {BAUD_RATE})")
            self._log(f"Serial connected to {SERIAL_PORT} @ {BAUD_RATE}")
            # On reconnect, assume relays default to OFF until state arrives
            self._reset_state_display(default_state="OFF", show_unknown=False)
        except Exception as e:
            self._status("serial", f"error: {e}")
            self._log(f"ERROR: Could not open serial port: {e}")
            return

        # MQTT init
        try:
            self.client = mqtt.Client()
            self.client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD)
            self.client.tls_set()
            self.client.on_connect = self._on_connect
            self.client.on_message = self._on_message
            self.client.on_disconnect = self._on_disconnect
            self.client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)
            self.client.loop_start()
            self._log("Connecting to MQTT broker...")
        except Exception as e:
            self._status("mqtt", f"error: {e}")
            self._log(f"ERROR: MQTT connection failed: {e}")
            return

        self._log("===== SERIAL <-> MQTT BRIDGE RUNNING =====")

        # Main loop
        try:
            while not self.stop_event.is_set():
                if self.ser and self.ser.in_waiting > 0:
                    line = self.ser.readline().decode(errors="ignore").strip()
                    if line:
                        self._log(f"[SERIAL] Arduino says: {line}")
                time.sleep(0.05)
        finally:
            try:
                if self.client:
                    self.client.loop_stop()
                    self.client.disconnect()
            except Exception:
                pass
            try:
                if self.ser:
                    self.ser.close()
            except Exception:
                pass
            self._status("mqtt", "offline")
            self._status("serial", "offline")
            self._log("Gateway stopped.")

    # MQTT callbacks -------------------------------------
    def _on_connect(self, client, userdata, flags, rc):
        self._log(f"Connected to MQTT broker with rc={rc}")
        client.subscribe(MQTT_TOPIC + "/#")
        client.subscribe(MQTT_STATE_TOPIC + "/#")
        self._status("mqtt", "online")
        self._reset_state_display()

    def _on_disconnect(self, client, userdata, rc):
        self._log(f"MQTT disconnected with rc={rc}")
        self._status("mqtt", "offline")

    def _on_message(self, client, userdata, msg):
        payload = msg.payload.decode().strip()
        topic = msg.topic
        relay_num = topic.split("/")[-1]
        if topic.startswith(MQTT_STATE_TOPIC):
            self._update_state(relay_num, payload.upper(), retained=msg.retain)
            return

        command = f"{relay_num}:{payload}\n"
        self._log(f"[MQTT] {topic} -> {payload}")
        self._log(f"[SERIAL] Sending: {command.strip()}")

        if self.ser and self.ser.is_open:
            try:
                self.ser.write(command.encode())
            except Exception as e:
                self._log(f"ERROR writing to serial: {e}")

    # Logging / status helpers ---------------------------
    def _log(self, msg: str):
        self.log_queue.put(msg)

    def _status(self, key: str, value: str):
        self.status_queue.put((key, value))

    def _drain_queues(self):
        while not self.log_queue.empty():
            msg = self.log_queue.get()
            self.log_view.configure(state="normal")
            self.log_view.insert(tk.END, msg + "\n")
            self.log_view.see(tk.END)
            self.log_view.configure(state="disabled")
        while not self.status_queue.empty():
            key, val = self.status_queue.get()
            if key == "mqtt":
                self.mqtt_status.set(f"MQTT: {val}")
            elif key == "serial":
                self.serial_status.set(f"Serial: {val}")
            elif key == "state":
                self.state_status.set(f"State: {val}")
        self.root.after(200, self._drain_queues)

    # Shutdown -------------------------------------------
    def on_close(self):
        self.stop_bridge()
        self.root.destroy()

    def run(self):
        self.root.mainloop()

    # State helpers ---------------------------------------
    def _render_state(self) -> str:
        items = [f"{k}={self.state_map.get(k, '?')}" for k in ("1", "2", "3", "4")]
        return ", ".join(items)

    def _reset_state_display(self, default_state: str = "OFF", show_unknown: bool = False):
        val = "?" if show_unknown else default_state
        for k in self.state_map:
            self.state_map[k] = val
        self._status("state", self._render_state())

    def _update_state(self, relay: str, state: str, retained: bool = False):
        # Ignore retained state so startup defaults stay OFF
        if retained:
            self._log(f"[STATE] [retained] {relay} -> {state} (ignored)")
            return
        if relay.upper() == "ALL":
            for k in self.state_map:
                self.state_map[k] = state
        elif relay in self.state_map:
            self.state_map[relay] = state
        self._status("state", self._render_state())
        self._log(f"[STATE] {relay} -> {state}")

    def _setup_styles(self):
        style = ttk.Style()
        style.configure("Title.TLabel", font=("Segoe UI", 16, "bold"))
        style.configure("LabelBold.TLabel", font=("Segoe UI", 10, "bold"))
        style.configure("Value.TLabel", font=("Segoe UI", 10))


if __name__ == "__main__":
    GatewayApp().run()
