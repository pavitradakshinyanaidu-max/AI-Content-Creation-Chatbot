@echo off
REM This script starts the AI Content Creator app and opens it in your browser
REM The app will run in the background - to stop it, use Task Manager

cd /d "%~dp0"

REM Start the app in the background
start "" pythonw launch_app.py

REM Exit this script immediately
exit