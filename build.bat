@echo off
echo ========================================
echo   Mover - Movement Reminder App Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo [1/3] Installing required packages...
pip install pyinstaller --quiet

echo [2/3] Creating executable...
pyinstaller --onefile --noconsole --name "Mover" --icon=NONE mover.py

echo [3/3] Cleaning up build files...
rmdir /s /q build 2>nul
del /q mover.spec 2>nul

echo.
echo ========================================
echo   Build Complete!
echo ========================================
echo.
echo Executable created at: dist\Mover.exe
echo.
echo To add to Windows startup:
echo   1. Press Win+R
echo   2. Type: shell:startup
echo   3. Copy Mover.exe to that folder
echo.
pause
