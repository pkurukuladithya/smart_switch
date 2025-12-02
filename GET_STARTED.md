# 🎬 Step-by-Step: Get Your Smart Switch Hosted

## ⏱️ Total Time: 5 minutes

---

## Step 1: Open Terminal (1 minute)

### For Windows:
1. Press: **Windows Key + R**
2. Type: `cmd`
3. Press: **Enter**

A black terminal window opens.

---

## Step 2: Install Required Software (2 minutes)

Copy & paste this command into terminal:
```cmd
pip install flask pyserial paho-mqtt
```

Press **Enter** and wait for it to finish. You should see:
```
Successfully installed flask ... paho-mqtt ...
```

---

## Step 3: Start the Server (30 seconds)

Copy & paste this into terminal:
```cmd
cd C:\Users\ictpr\Desktop\python\smart_switch && python web_app.py
```

Press **Enter**

You should see:
```
 * Running on http://127.0.0.1:5000
 * WARNING: This is a development server...
```

✅ **Server is running!**

---

## Step 4: Open Web Browser (30 seconds)

1. Open your web browser (Chrome, Firefox, Edge, Safari)
2. In the address bar, type:
   ```
   http://localhost:5000
   ```
3. Press **Enter**

🎉 **You should see the Smart Switch Control Panel!**

---

## Step 5: Test the Controls (1 minute)

You should see:
- **R1, R2, R3, R4 buttons** with ON/OFF
- **ALL ON** and **ALL OFF** buttons
- **Log window** at the bottom

Try clicking a button:
1. Click **R1 ON**
2. Check the log - should show: "Sent: R1_ON"

✅ **It's working!**

---

## 🌐 Alternative Access Methods

### From Phone on Same WiFi:
1. Get your PC IP address (shown when you run the server, or use: `ipconfig`)
2. On phone browser type:
   ```
   http://192.168.x.x:5000
   ```
   (Replace x.x with your IP)

### From Another Computer on Same Network:
1. Same as above - just use your PC's IP address

---

## 🛑 Stop the Server

When done, press in terminal:
```
Ctrl + C
```

---

## 🔄 Next Time - Quick Run

### Option 1: Windows Batch File
Double-click: `start.bat`

### Option 2: Terminal
```cmd
cd C:\Users\ictpr\Desktop\python\smart_switch && python web_app.py
```

---

## 🆘 Troubleshooting

### "ModuleNotFoundError: No module named 'flask'"
→ Install dependencies again:
```cmd
pip install flask pyserial paho-mqtt
```

### "Address already in use"
→ Port 5000 is taken. Change it:
Edit `web_app.py` line 15, change `5000` to `8000`

### "Connection refused"
→ Server isn't running
Start it with: `python web_app.py`

### "Arduino not responding"
→ Check COM port and Arduino connection
See troubleshooting in README.md

---

## ✅ Success Checklist

- [ ] Terminal shows "Running on http://127.0.0.1:5000"
- [ ] Browser opens control panel at http://localhost:5000
- [ ] You see R1, R2, R3, R4 buttons
- [ ] Clicking buttons shows in log
- [ ] Can access from phone on same WiFi

---

## 📱 Pro Tips

1. **Bookmark the URL**: Save http://localhost:5000 in bookmarks
2. **Mobile Access**: Use phone IP URL for quick access: http://192.168.x.x:5000
3. **Keep Terminal Open**: Don't close terminal or server stops
4. **Auto-Start**: Use `start.bat` to run automatically

---

## 🎊 You're Done!

Your Smart Switch is now **hosted and accessible**! 

**Next:** See QUICK_START.md for more options

