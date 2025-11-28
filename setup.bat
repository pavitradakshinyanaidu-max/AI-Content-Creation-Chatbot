@echo off
REM Setup script for the AI Content Creation Assistant on Windows

REM Create virtual environment
python -m venv venv

REM Activate virtual environment
call venv\Scripts\activate

REM Install dependencies
pip install -r requirements.txt

REM Run the application
streamlit run app.py