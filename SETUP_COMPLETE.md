3. **Monitor Activity**
   - Watch the Log section
   - Shows all commands sent to Arduino

---

## 📊 System Architecture

```
You
  ↓ (Browser)
Web Interface (http://localhost:5000)
  ↓ (MQTT over WebSocket)
Public MQTT Broker (HiveMQ)
  ↓ (MQTT over TCP)
Serial MQTT Bridge (gateway/serial_mqtt_bridge.py)
  ↓ (Serial COM3)
Arduino
  ↓
Relays (Pins 7, 6, 5, 4)
```

---

## 📁 Project Structure

```
C:\Users\ictpr\Desktop\python\smart_switch\
├── web_app.py                    ← RUN THIS
├── start.bat                     ← OR THIS
├── README.md                     ← Full documentation
├── QUICK_START.md                ← Quick reference
├── HOSTING_GUIDE.md              ← Hosting options
├── web/
│   └── static/
│       └── index.html            ← Web interface
├── gateway/
│   ├── serial_mqtt_bridge.py     ← MQTT bridge
│   ├── serial_controller.py      ← Helper class
│   └── requirements.txt
├── app/                          ← Old project
│   └── app.py
└── arduino/
    └── smart_switch.ino/
        └── smart_switch.ino.ino  ← Arduino sketch
```

---

## 🔧 Configuration Files

### Gateway Bridge Settings
File: `gateway/serial_mqtt_bridge.py`
```python
MQTT_BROKER = "broker.hivemq.com"  # Line 9
MQTT_PORT = 1883                    # Line 10
SERIAL_PORT = "COM3"                # Line 16
BAUD_RATE = 9600                    # Line 17
```

### Web Interface Settings
File: `web/static/index.html`
```javascript
const host = "broker.hivemq.com";   // Line 27 - MQTT Broker
const port = 8000;                  // Line 28 - WebSocket port
```

### Flask Server Settings
File: `web_app.py`
```python
app.run(debug=True, host="0.0.0.0", port=5000)  # Line 17
```

---

## 🐛 If Something Goes Wrong

### Issue: "Port 5000 already in use"
**Solution:** Change port in `web_app.py` line 17 from `5000` to something else like `8000`

### Issue: "Cannot connect to Arduino"
**Solution:** 
- Check COM port: Device Manager → Ports
- Update `gateway/serial_mqtt_bridge.py` line 16
- Verify baud rate is 9600

### Issue: "MQTT connection failed"
**Solution:**
- Check internet connection
- Verify broker address: `broker.hivemq.com`
- Check firewall allows connections

### Issue: "Web page won't load"
**Solution:**
- Make sure `python web_app.py` is running
- Check terminal for error messages
- Try different browser
- Allow firewall access for Python

---

## 📞 Quick Command Reference

```cmd
# Change to project directory
cd C:\Users\ictpr\Desktop\python\smart_switch

# Run the server
python web_app.py

# Install dependencies
pip install flask pyserial paho-mqtt

# Find your IP
ipconfig

# Stop server
Ctrl + C

# Check if port is in use
netstat -ano | findstr :5000

# Find Arduino port
python -m serial.tools.list_ports
```

---

## 🎯 Next Steps

1. ✅ Install dependencies: `pip install flask pyserial paho-mqtt`
2. ✅ Run: `python web_app.py`
3. ✅ Open: `http://localhost:5000`
4. ✅ Start controlling relays!

---

## 📚 Documentation Files

| File | Contains |
|------|----------|
| README.md | Complete system documentation |
| QUICK_START.md | Quick reference guide |
| HOSTING_GUIDE.md | Different hosting options |
| FIXES_APPLIED.md | What was fixed in the code |

---

## ✨ Features Ready to Use

✅ Real-time web control interface  
✅ MQTT integration  
✅ Arduino relay switching  
✅ Multi-device access (phone, tablet, etc.)  
✅ Live command logging  
✅ Error handling and recovery  
✅ Cross-platform (Windows, Mac, Linux)  

---

## 🎉 You're All Set!

**Your Smart Switch is ready to host!**

### To get started:
```cmd
cd C:\Users\ictpr\Desktop\python\smart_switch
python web_app.py
```

Then open your browser to:
```
http://localhost:5000
```

**Enjoy controlling your smart switches! 🏠⚡**
# ✅ Smart Switch - Complete Setup Guide

Your IoT Smart Switch project is now **ready to host**! Here's everything you need:

---

## 🎯 What You Now Have

### 📁 New Files Created:
1. **web_app.py** - Main Flask server to run
2. **start.bat** - Windows startup script (double-click to run)
3. **README.md** - Complete documentation
4. **HOSTING_GUIDE.md** - Detailed hosting instructions
5. **QUICK_START.md** - Quick reference guide

### ✅ All Error-Free:
- serial_controller.py ✓
- serial_mqtt_bridge.py ✓
- app.py (in app/ folder) ✓

---

## 🚀 Start Right Now

### Method 1: Windows Users (Easiest)
1. Go to: `C:\Users\ictpr\Desktop\python\smart_switch`
2. **Double-click** `start.bat`
3. Wait for terminal to show the IP addresses
4. Open browser: `http://localhost:5000`

### Method 2: Command Line
```cmd
cd C:\Users\ictpr\Desktop\python\smart_switch
python web_app.py
```

### Method 3: Terminal Anywhere
```cmd
python "C:\Users\ictpr\Desktop\python\smart_switch\web_app.py"
```

---

## 🌐 Access Your Smart Switch

### From This Computer
```
http://localhost:5000
```

### From Phone/Tablet (Same WiFi)
```
http://192.168.x.x:5000
```
(Replace x.x with your PC's IP address)

### To Find Your IP:
**Option A:** Run `start.bat` - it shows your IP automatically

**Option B:** Command prompt:
```cmd
ipconfig
```
Look for line like: `IPv4 Address ... : 192.168.1.xxx`

**Option C:** Python:
```python
import socket
print(socket.gethostbyname(socket.gethostname()))
```

---

## 📋 Before First Run

### ✅ Install Dependencies (One-Time Setup)
```cmd
pip install flask pyserial paho-mqtt
```

### ✅ Verify Arduino Connection
- Arduino connected to computer (USB)
- Check it's on **COM3** or update `gateway/serial_mqtt_bridge.py` line 16
- Sketch uploaded to Arduino

### ✅ Check Internet
- MQTT broker needs internet connection
- If no internet, update broker address to local one

---

## 🎮 How to Use the Web Interface

Once server is running:

1. **Control Individual Relays**
   - Click R1, R2, R3, or R4 buttons
   - Click ON or OFF

2. **Control All Relays**
   - Click "ALL ON" to turn all on
   - Click "ALL OFF" to turn all off


