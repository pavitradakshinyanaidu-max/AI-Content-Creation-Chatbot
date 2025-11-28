@echo off
REM This script stops the AI Content Creator app

echo Stopping AI Content Creator...
taskkill /f /im python.exe /fi "WINDOWTITLE eq launch_app.py"
taskkill /f /im python.exe /fi "WINDOWTITLE eq app.py"
taskkill /f /im streamlit.exe
echo AI Content Creator has been stopped.
pause