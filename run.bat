@echo off
REM Quick Start Script for Email AI Analyzer
REM This batch file helps you get started quickly

echo.
echo ====================================
echo  Email AI Summary & Job Analyzer
echo ====================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found!
    echo Please install Python 3.9+ from https://www.python.org/
    pause
    exit /b 1
)

echo [✓] Python found
echo.

REM Check if venv exists
if not exist "venv" (
    echo [→] Creating virtual environment...
    python -m venv venv
)

REM Activate venv
call venv\Scripts\activate.bat

REM Install dependencies
echo [→] Installing dependencies...
python -m pip install -r requirements.txt --quiet

echo [✓] Setup complete!
echo.
echo Next steps:
echo 1. Download credentials.json from Google Cloud Console
echo 2. Create .env file with your Openrouter API key
echo 3. Run: venv\Scripts\python.exe -m streamlit run app.py
echo.
echo For detailed setup: Read SETUP_GUIDE.md
echo.
echo Starting Streamlit now...
venv\Scripts\python.exe -m streamlit run app.py
