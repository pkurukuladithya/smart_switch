# 🌐 Smart Switch - Hosting Guide

## Project Structure
```
smart_switch/
├── web_app.py              ← MAIN FILE TO RUN (hosts the web interface)
├── app/                    ← Old project (direct Arduino control)
├── gateway/                ← MQTT bridge (Arduino ↔ MQTT)
├── web/                    ← Web interface files
│   └── static/
│       └── index.html      ← Frontend (MQTT-based)
└── arduino/                ← Arduino firmware
```

---

## 📋 Setup Steps

### 1. Install Dependencies
```cmd
pip install flask pyserial paho-mqtt
```

### 2. Run the Web Server
```cmd
cd C:\Users\ictpr\Desktop\python\smart_switch
python web_app.py
```

### 3. Open in Browser
- **Local**: `http://localhost:5000`
- **Network**: `http://<YOUR_COMPUTER_IP>:5000`

---

## 🔧 Finding Your Computer IP Address

### Option A: Using Command Prompt
```cmd
ipconfig
```
Look for "IPv4 Address" under your network adapter (e.g., `192.168.1.100`)

### Option B: From Python
```python
import socket
print(socket.gethostbyname(socket.gethostname()))
```

---

## 🚀 Three Hosting Options

### Option 1: Local Network (Recommended for Home IoT)
- **URL**: `http://<YOUR_IP>:5000`
- **Access from**: Any device on your network
- **Setup**: Run `python web_app.py`

### Option 2: Internet Hosting (Port Forwarding)
1. Forward port 5000 on your router
2. Get your public IP
3. **URL**: `http://<PUBLIC_IP>:5000`
⚠️ **Security**: Not recommended without SSL/HTTPS

### Option 3: Cloud Hosting (Gunicorn + PythonAnywhere/Heroku)
```cmd
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web_app:app
```

---

## 🌐 MQTT Broker Settings
The web interface connects to: `broker.hivemq.com` (public MQTT broker)

**To use your own MQTT broker**, edit `web/static/index.html` line 27:
```javascript
const host = "your-broker-address";
```

---

## 📱 What the Web Interface Does

✅ Connects to MQTT broker  
✅ Sends relay commands (R1_ON, R1_OFF, etc.)  
✅ Receives status updates  
✅ Shows connection log  

**How to use it:**
1. Click relay buttons (R1, R2, R3, R4)
2. See commands in the log
3. Arduino receives via MQTT bridge

---

## 🔌 How the Full System Works

```
[Web Browser]
     ↓
[web_app.py] (Flask Server @ port 5000)
     ↓
[web/static/index.html] (MQTT Client)
     ↓
[broker.hivemq.com] (MQTT Broker)
     ↓
[gateway/serial_mqtt_bridge.py] (Listens for MQTT messages)
     ↓
[Serial Port COM3]
     ↓
[Arduino] (Controls relays)
```

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| "Port 5000 already in use" | Change port in `web_app.py` line 13 |
| "Cannot connect to MQTT" | Check broker address, use public one or run local broker |
| "Arduino not responding" | Check COM port, baud rate, and Arduino sketch |
| "Connection refused" | Make sure firewall allows Python/Flask |

---

## 📦 Requirements for Full System

1. ✅ **Flask** - Web server
2. ✅ **pyserial** - Arduino communication
3. ✅ **paho-mqtt** - MQTT library
4. ✅ **Arduino with sketch uploaded**
5. ✅ **MQTT Broker** (using HiveMQ public free broker)

All installed via: `pip install flask pyserial paho-mqtt`

---

## ✅ Quick Start Command
```cmd
cd C:\Users\ictpr\Desktop\python\smart_switch && python web_app.py
```
Then open: **http://localhost:5000**

