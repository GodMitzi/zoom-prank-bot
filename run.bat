@echo off
title Zoom Prank Bot
cd /d "%~dp0"

if not exist "venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Python not found. Please install Python from https://www.python.org/
        pause
        exit /b 1
    )
)

call venv\Scripts\activate.bat

echo Installing/updating dependencies...
pip install -r requirements.txt -q

echo.
echo Starting Zoom Prank Bot...
echo Open in browser: http://127.0.0.1:5000
echo.
python app.py

pause
