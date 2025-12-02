# 🚀 Quick Reference Card

## ⚡ Quick Start (Copy & Paste)

### Step 1: Install Dependencies
```cmd
pip install flask pyserial paho-mqtt
```

### Step 2: Run the Server
```cmd
cd C:\Users\ictpr\Desktop\python\smart_switch
python web_app.py
```

### Step 3: Open Browser
```
http://localhost:5000
```

---

## 🌐 Access URLs by Device

| Device | URL |
|--------|-----|
| This PC | `http://localhost:5000` |
| Phone/Tablet (same network) | `http://192.168.x.x:5000` |
| Remote (internet) | `http://public-ip:5000` |

---

## 📍 Find Your IP Address

### Quick Python Check
```python
import socket
print(socket.gethostbyname(socket.gethostname()))
```

### Windows Command
```cmd
ipconfig
```
Look for "IPv4 Address"

---

## 🎮 What You Can Control

- **R1, R2, R3, R4** - Individual relay switches
- **ALL ON** - Turn everything on
- **ALL OFF** - Turn everything off
- **Log** - See all commands sent

---

## 🔧 File Locations

| File | Purpose |
|------|---------|
| `web_app.py` | Main Flask server (RUN THIS) |
| `start.bat` | Windows startup script |
| `web/static/index.html` | Web interface |
| `gateway/serial_mqtt_bridge.py` | MQTT ↔ Serial bridge |
| `arduino/smart_switch.ino/smart_switch.ino.ino` | Arduino firmware |

---

## 🐛 Quick Fixes

### Port Already in Use?
Change port in `web_app.py` line 15:
```python
app.run(debug=True, host="0.0.0.0", port=8000)  # Change 5000 to 8000
```

### Arduino Not Responding?
Update COM port in `gateway/serial_mqtt_bridge.py` line 16:
```python
SERIAL_PORT = "COM3"  # Change to your port
```

### MQTT Not Connecting?
Check internet connection and broker address in `web/static/index.html` line 27:
```javascript
const host = "broker.hivemq.com";
```

---

## ✅ Checklist Before Running

- [ ] Python 3.7+ installed (`python --version`)
- [ ] Dependencies installed (`pip install flask pyserial paho-mqtt`)
- [ ] Arduino connected to COM3 (or update port)
- [ ] Arduino sketch uploaded
- [ ] Internet connection (for MQTT broker)

---

## 📊 System Flow

```
Browser (port 5000)
    ↓
web_app.py (Flask)
    ↓
web/static/index.html (MQTT Client)
    ↓
HiveMQ Broker
    ↓
serial_mqtt_bridge.py (MQTT Listener)
    ↓
Serial COM3 (9600 baud)
    ↓
Arduino (Relay Control)
```

---

## 🔑 Key Ports & Settings

- **Web Server**: Port 5000
- **Serial**: COM3, 9600 baud
- **MQTT Broker**: broker.hivemq.com:1883
- **MQTT WebSocket**: broker.hivemq.com:8000

---

## 📱 Access from Phone (Same WiFi)

1. Get PC IP: `ipconfig` (look for IPv4)
2. On phone: Open browser
3. Type: `http://<YOUR_IP>:5000`
4. Example: `http://192.168.1.50:5000`

---

## 🛑 Stop Server

Press: **Ctrl + C** in terminal

---

## 💾 Save Bookmark

On any device, bookmark: `http://YOUR_IP:5000` for quick access!

---

**All set? Open http://localhost:5000 and start controlling! 🎉**

