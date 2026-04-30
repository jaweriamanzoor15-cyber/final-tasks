@echo off
REM Smart Idea Generator - Windows Startup Script

echo.
echo ========================================
echo  Smart Idea Generator - Startup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install/upgrade requirements
echo.
echo Installing dependencies...
pip install -r requirements.txt >nul 2>&1

REM Start the Flask app
echo.
echo ========================================
echo  Starting Flask Server...
echo ========================================
echo.
echo Opening application at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

start http://localhost:5000
python app.py

pause
