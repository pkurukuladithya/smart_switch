# Smart Switch – Cloud IoT Relay Controller 🌐💡

Developed by **Praveena Kurukuladithya**  
Computer Science & Engineering student  
Live demo: https://praveena-cloud-iot.netlify.app/

## Overview
Smart Switch is a cloud-connected 4‑relay controller. A hosted web app publishes MQTT commands to HiveMQ Cloud; a gateway on your PC receives them and drives an Arduino over serial to toggle relays. The system also reports relay state back to MQTT so UIs can mirror the real device.

## Architecture (big picture)
- 🌐 **Cloud broker (HiveMQ Cloud)**: secure MQTT (TLS) endpoints for command/state topics.
- 🖥️ **Gateway (PC/Windows)**: Python MQTT→Serial bridge (CLI or GUI EXE) subscribes to commands and forwards to Arduino on COM3.
- 🔌 **Arduino + 4‑relay board**: listens for serial commands like `1:ON`, switches pins 7/6/5/4 (active LOW), and replies with `ACK:<relay>:<state>`.
- 🖥️ **Frontend (Netlify)**: Web UI that publishes commands and listens for state to update toggles in real time.
- 🏠 **Local Flask app (optional)**: simple LAN-only relay toggler via serial.

## Data flow
1) Frontend (browser) → MQTT `home/smart_switch/relay/<relay>` with `ON/OFF`.
2) Gateway subscribes, writes `<relay>:<payload>\n` to Arduino on serial (COM3, 9600 baud).
3) Arduino executes, prints `ACK:<relay>:<state>`.
4) Gateway publishes state to `home/smart_switch/state/<relay>` (ALL also fans out to 1‑4).
5) Frontend subscribes to state and updates UI toggles.

## Topics and protocol
- Command: `home/smart_switch/relay/<relay>` (`1`, `2`, `3`, `4`, `ALL`) payload `ON` or `OFF`.
- State: `home/smart_switch/state/<relay>` payload `ON` or `OFF`.
- Bridge status (reserved): `home/smart_switch/bridge/status` (online/offline).
- Serial command format: `<relay>:<ON|OFF>\n`
- Serial ACK format: `ACK:<relay>:<ON|OFF>`

## Components
- `gateway/serial_mqtt_bridge.py` — minimal CLI bridge, hard-coded broker/serial.
- `gateway/gateway_gui.py` — Tkinter GUI (auto-starts bridge, shows MQTT/serial status, live logs, relay state line). Build to EXE with PyInstaller.
- `arduino/smart_switch.ino/smart_switch.ino.ino` — Arduino sketch driving relays on pins 7/6/5/4 (active LOW).
- `Frontend/index.html` — Tailwind-based UI; connects to HiveMQ over WSS, publishes commands, listens for state, ignores retained state on load, defaults UI to OFF.
- `app/app.py` — optional Flask LAN controller that writes directly to serial.

## Running the gateway (GUI)
1) Install deps (once):
   ```powershell
   cd C:\Users\ictpr\Desktop\python\smart_switch
   pip install -r gateway\requirements.txt
   ```
2) Launch GUI:
   ```powershell
   cd gateway
   python gateway_gui.py
   ```
   - Opens COM3 @ 9600, connects to HiveMQ, shows MQTT/Serial/Relay status.
   - “Reset State View” resets display to OFF (retained MQTT states are ignored).

## Building the GUI as an EXE (Windows)
```powershell
cd C:\Users\ictpr\Desktop\python\smart_switch\gateway
pyinstaller --noconsole --onefile gateway_gui.py
# output: gateway\dist\gateway_gui.exe
```

## Running the gateway (CLI)
```powershell
cd C:\Users\ictpr\Desktop\python\smart_switch
python gateway/serial_mqtt_bridge.py
```

## Frontend
- Deployed at: https://praveena-cloud-iot.netlify.app/
- Reads `window.SMART_SWITCH_CONFIG` overrides; defaults point to the HiveMQ cluster in code.
- UI defaults all relays to OFF on load; ignores retained state messages so startup isn’t flipped by history.
- “Reset view” sets UI back to OFF (does not send commands).

## Local Flask (optional LAN control)
```powershell
cd C:\Users\ictpr\Desktop\python\smart_switch\app
python app.py
# open http://localhost:5000
```

## Hardware notes
- Arduino pins: 7, 6, 5, 4 → relay IN1–IN4 (active LOW). Default power-up is OFF (HIGH).
- Keep Serial Monitor closed while the gateway runs; only one process can own COM3.
- If using a different port/baud, update `SERIAL_PORT` / `BAUD_RATE` in gateway files and the Flask app.

## Security checklist
- Rotate broker credentials before sharing code; avoid committing real usernames/passwords.
- Use separate MQTT creds per device with least privilege.
- Keep broker TLS enabled (default with HiveMQ Cloud).

## Troubleshooting
- No relay toggle: check COM port ownership, wiring, relay board power/GND shared, pins match 7/6/5/4, and baud 9600.
- UI stuck with old states: click “Reset view”; retained states are ignored by design.
- MQTT connect errors: verify broker host/port/creds and internet access; HiveMQ serverless requires TLS.

## Credits
Built by **Praveena Kurukuladithya** — Cloud-based IoT project for Smart Switch control. 🚀
