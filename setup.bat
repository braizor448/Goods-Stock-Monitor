
@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ==================================
echo    Goods Stock Monitor Setup
echo ==================================

set "PYTHON_EXE="

REM Check existing Python 3.10+
where python >nul 2>nul
if not errorlevel 1 (
    python --version
    set "PYTHON_EXE=python"
)

REM Install Python if not found
if not defined PYTHON_EXE (
    echo Python not found. Downloading Python...

    set "INSTALLER=%TEMP%\python-3.13.17-amd64.exe"

    powershell -NoProfile -ExecutionPolicy Bypass -Command "Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.13.17/python-3.13.17-amd64.exe' -OutFile '%TEMP%\python-3.13.17-amd64.exe'"

    if errorlevel 1 (
        echo Failed to download Python.
        pause
        exit /b 1
    )

    echo Installing Python...
    "%TEMP%\python-3.13.17-amd64.exe" /quiet InstallAllUsers=0 PrependPath=0 Include_test=0 TargetDir="%LocalAppData%\Programs\Python\Python313"

    if errorlevel 1 (
        echo Python installation failed.
        pause
        exit /b 1
    )

    set "PYTHON_EXE=%LocalAppData%\Programs\Python\Python313\python.exe"
)

echo.
echo Creating virtual environment...

if not exist ".venv\Scripts\python.exe" (
    "%PYTHON_EXE%" -m venv .venv
)

if errorlevel 1 (
    echo Failed to create virtual environment.
    pause
    exit /b 1
)

echo.
echo Installing dependencies...

.venv\Scripts\python.exe -m pip install --upgrade pip

.venv\Scripts\python.exe -m pip install streamlit requests beautifulsoup4 apscheduler winotify

if errorlevel 1 (
    echo Dependency installation failed.
    pause
    exit /b 1
)

echo.
echo ==================================
echo Setup completed successfully!
echo Double-click start.bat to launch.
echo ==================================

pause
