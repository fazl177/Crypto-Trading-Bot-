@echo off
setlocal
echo ===================================================
echo   FJG-01 CHRONOS ENGINE: AUTOMATED DEPLOYMENT
echo ===================================================

:: 1. Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH.
    echo Please install Python 3.10 or newer from python.org
    pause
    exit /b
)

:: 2. Create Virtual Environment if missing
if not exist "venv" (
    echo [SYSTEM] Creating secure virtual environment...
    python -m venv venv
)

:: 3. Activate Environment
call venv\Scripts\activate

:: 4. Install Dependencies
echo [SYSTEM] Installing neural interfaces (dependencies)...
python -m pip install --upgrade pip
pip install -r requirements.txt

:: 5. Launch Engine
echo [SYSTEM] All systems green. Launching Chronos...
echo.
python main.py

pause
