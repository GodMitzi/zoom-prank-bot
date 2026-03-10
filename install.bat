@echo off
title Zoom Prank Bot - First-Time Setup
cd /d "%~dp0"

echo ============================================
echo   Zoom Prank Bot - Installation
echo ============================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH.
    echo Please install Python from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo Creating virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo ============================================
echo   Installation complete!
echo ============================================
echo.
echo Next steps:
echo 1. Install VB-Audio Virtual Cable from https://vb-audio.com/Cable/
echo 2. Install FFmpeg and add to PATH (see SETUP_GUIDE.md)
echo 3. Run run.bat to start the bot
echo.
pause
