@echo off
REM This script will start your AI Content Creator app and make it accessible on your network

echo Starting AI Content Creator...
echo =====================================

REM Activate virtual environment if it exists
if exist venv\Scripts\activate.bat (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
)

REM Install requirements if not already installed
echo Checking and installing requirements...
pip install -r requirements.txt

REM Get your IP address
for /f "tokens=2 delims=[]" %%a in ('ping -4 -n 1 %ComputerName% ^| findstr "["') do set NetworkIP=%%a

echo.
echo Your app will be accessible at:
echo Local: http://localhost:8505
echo Network: http://%NetworkIP%:8505
echo.
echo To stop the app, press Ctrl+C
echo.

REM Run the app
streamlit run app.py --server.port 8505

pause