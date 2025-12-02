@echo off
REM Smart Switch Startup Script

echo.
echo =====================================
echo   Smart Switch - IoT Web Interface
echo =====================================
echo.

REM Show IP Address
for /f "tokens=2 delims=:" %%A in ('ipconfig ^| findstr /C:"IPv4 Address"') do (
    set IP=%%A
    set IP=!IP: =!
)

echo Your Computer IP Address: %IP%
echo.
echo Access the web interface at:
echo   - Local:   http://localhost:5000
echo   - Network: http://%IP%:5000
echo.
echo Starting Flask server...
echo.

REM Run the web app
python web_app.py

pause

