# 🏠 Smart Switch IoT Control System

Complete IoT smart switch system with web interface, MQTT bridge, and Arduino control.

---

## 🚀 Quick Start (30 seconds)

### Windows Users
1. **Double-click** `start.bat` in the project folder
2. Open browser to: `http://localhost:5000`
3. Done! 🎉

### Command Line
```cmd
cd C:\Users\ictpr\Desktop\python\smart_switch
python web_app.py
```

---

## 📋 System Requirements

- ✅ Python 3.7+
- ✅ Arduino with smart_switch.ino uploaded
- ✅ Arduino connected to COM3 (or update in code)
- ✅ Internet connection (for HiveMQ MQTT broker)

---

## 📦 Installation

### 1. Install Python Dependencies
```cmd
pip install flask pyserial paho-mqtt
```

### 2. Verify Arduino Setup
- Upload `arduino/smart_switch.ino/smart_switch.ino.ino` to your Arduino board
- Relays connected to pins: 7, 6, 5, 4
- Serial baud rate: 9600

### 3. Run the System
```cmd
python web_app.py
```

---

## 🌐 Access URLs

| Access Point | URL | Use Case |
|---|---|---|
| Local Computer | `http://localhost:5000` | Testing on same PC |
| Same Network | `http://192.168.x.x:5000` | Mobile, tablet, other PCs |
| Internet | `http://public-ip:5000` | Remote access (needs port forward) |

---

## 🏗️ Project Structure

```
smart_switch/
├── web_app.py                    ← START HERE (Main Flask app)
├── start.bat                     ← Batch script for Windows
├── HOSTING_GUIDE.md              ← Detailed hosting instructions
├── app/                          ← Old project (direct serial)
│   ├── app.py
│   ├── static/style.css
│   └── templates/index.html
├── web/                          ← Main web interface (MQTT)
│   └── static/index.html         ← Frontend (relay controls)
├── gateway/                      ← MQTT ↔ Serial bridge
│   ├── serial_mqtt_bridge.py     ← Bridges MQTT to Arduino
│   ├── serial_controller.py      ← Helper class
│   └── requirements.txt
└── arduino/                      ← Firmware
    └── smart_switch.ino/
        └── smart_switch.ino.ino  ← Upload this to Arduino
```

---

## 🔧 Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    WEB BROWSER                          │
│          (http://localhost:5000)                        │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│            web_app.py (Flask Server)                    │
│              Port: 5000                                 │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│        web/static/index.html (MQTT Client)             │
│      Publishes to: home/smart_switch/cmd               │
│      Subscribes to: home/smart_switch/status           │
└──────────────────┬──────────────────────────────────────┘
                   │ MQTT over WebSocket
┌──────────────────▼──────────────────────────────────────┐
│         broker.hivemq.com (MQTT Broker)                │
└──────────────────┬──────────────────────────────────────┘
                   │ MQTT
┌──────────────────▼──────────────────────────────────────┐
│   gateway/serial_mqtt_bridge.py (MQTT Subscriber)      │
│    Listens for MQTT → Sends Serial Commands            │
└──────────────────┬──────────────────────────────────────┘
                   │ Serial (COM3, 9600 baud)
┌──────────────────▼──────────────────────────────────────┐
│               Arduino Microcontroller                   │
│         Controls Relays (pins 7, 6, 5, 4)             │
└─────────────────────────────────────────────────────────┘
```

---

## 🎮 How to Use

### Web Interface
1. Open `http://localhost:5000` in browser
2. You'll see relay control buttons (R1, R2, R3, R4)
3. Click to send ON/OFF commands
4. See command log at the bottom

### Controls
- **R1/R2/R3/R4 buttons** - Turn individual relays on/off
- **ALL ON** - Turn all relays on
- **ALL OFF** - Turn all relays off
- **Log window** - Shows all commands sent

---

## 🔌 Serial Connection Setup

### Check Arduino COM Port
**Windows:**
```cmd
mode
```

**Python Alternative:**
```python
import serial.tools.list_ports
print(serial.tools.list_ports.comports())
```

### Update COM Port
If your Arduino is on a different port:
1. Edit `gateway/serial_mqtt_bridge.py` line 16
2. Change: `SERIAL_PORT = "COM3"` to your actual port

---

## 🐛 Troubleshooting

### Issue: Port 5000 Already in Use
**Solution:**
```cmd
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Issue: Arduino Not Responding
**Check:**
- ✅ Arduino is connected and powered
- ✅ COM port is correct
- ✅ Sketch is uploaded
- ✅ Baud rate is 9600

### Issue: MQTT Connection Failed
**Solution:**
- Check internet connection
- Verify broker is `broker.hivemq.com`
- Or run local MQTT broker (Mosquitto)

### Issue: Web Page Won't Load
**Check:**
- Flask server is running (check terminal)
- Correct URL: `http://localhost:5000`
- Port 5000 is not blocked by firewall

---

## 📡 MQTT Topics

| Topic | Purpose | Example |
|-------|---------|---------|
| `home/smart_switch/cmd` | Send relay commands | R1_ON |
| `home/smart_switch/status` | Receive relay status | ACK:R1_ON |
| `home/smart_switch/relay/#` | Individual relay control | home/smart_switch/relay/1:on |

---

## 🔐 Security Notes

⚠️ **For Home Use Only:**
- No authentication on public endpoints
- MQTT broker is public (use local for sensitive deployments)
- No SSL/HTTPS (use reverse proxy for internet access)

**For Production:**
- Use HTTPS/SSL
- Implement authentication
- Use private MQTT broker
- Enable firewall rules

---

## 📚 Component Details

### Flask (web_app.py)
- Serves web interface
- Handles static files
- CORS-enabled for local network

### MQTT Bridge (gateway/serial_mqtt_bridge.py)
- Receives MQTT messages
- Converts to serial commands
- Sends to Arduino

### Arduino Sketch
- Listens on serial port
- Parses relay commands
- Switches relays ON/OFF

---

## 💡 Tips & Tricks

### Access from Phone
1. Get your PC IP: `ipconfig` → look for IPv4
2. Open: `http://<YOUR_IP>:5000` on phone
3. Save as bookmark for quick access

### Run in Background (Windows)
```cmd
start python web_app.py
```

### Schedule Auto-Start
Create Windows Task Scheduler to run `start.bat` at startup

---

## 🆘 Getting Help

**Check Logs:**
- Terminal shows all Flask and MQTT messages
- Browser console (F12) shows JavaScript errors
- Arduino IDE serial monitor shows Arduino output

**Common Commands:**
```cmd
# Stop Flask server
Ctrl + C

# Show active ports
netstat -ano

# Find Arduino port
python -m serial.tools.list_ports

# Test MQTT connection
python -c "import paho.mqtt.client as mqtt; print('MQTT OK')"
```

---

## ✨ Features

✅ Real-time relay control  
✅ Web-based interface (responsive)  
✅ MQTT bridge for IoT integration  
✅ Arduino firmware included  
✅ Error handling and logging  
✅ Multi-device support  
✅ Cross-platform (Windows, Mac, Linux)  

---

## 📝 Version Info

- **Python Version**: 3.7+
- **Flask**: Latest
- **pyserial**: 3.5+
- **paho-mqtt**: 1.6+
- **Arduino**: Uno/Mega/Nano

---

## 🎓 Learning Resources

- [Flask Beginner Guide](https://flask.palletsprojects.com/)
- [MQTT Documentation](http://mqtt.org/)
- [Arduino Getting Started](https://www.arduino.cc/en/Guide)
- [PySerial Documentation](https://pyserial.readthedocs.io/)

---

**Happy Smart Switching! 🚀**

