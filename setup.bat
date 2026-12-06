
@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

echo ==================================
echo    Goods Stock Monitor Setup
echo ==================================

set "PYTHON_EXE="

REM Check existing Python 3.10+
where python >nul 2>nul

if not errorlevel 1 (
    python -c "import sys; raise SystemExit(0 if sys.version_info >= (3,10) else 1)"
    if not errorlevel 1 set "PYTHON_EXE=python"
)

REM Install Python if not found or version is too old
if not defined PYTHON_EXE (
    echo Python 3.10+ not found. Downloading Python...

    set "INSTALLER=%TEMP%\python-3.13.17-amd64.exe"

    powershell -NoProfile -ExecutionPolicy Bypass -Command "Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.13.17/python-3.13.17-amd64.exe' -OutFile '%TEMP%\python-3.13.17-amd64.exe'"

    if errorlevel 1 goto download_error

    echo Installing Python...

    "%TEMP%\python-3.13.17-amd64.exe" /quiet InstallAllUsers=0 PrependPath=0 Include_test=0 TargetDir="%LocalAppData%\Programs\Python\Python313"

    if errorlevel 1 goto install_error

    set "PYTHON_EXE=%LocalAppData%\Programs\Python\Python313\python.exe"
)

:python_ready

echo.
echo Creating virtual environment...

if not exist ".venv\Scripts\python.exe" (
    "%PYTHON_EXE%" -m venv .venv
)

if errorlevel 1 goto venv_error

echo.
echo Installing dependencies...

.venv\Scripts\python.exe -m pip install --upgrade pip

if errorlevel 1 goto dependency_error

.venv\Scripts\python.exe -m pip install streamlit requests beautifulsoup4 apscheduler winotify

if errorlevel 1 goto dependency_error

echo.
echo ==================================
echo Setup completed successfully!
echo Double-click start.bat to launch.
echo ==================================

pause
exit /b 0

:download_error
echo Failed to download Python.
pause
exit /b 1

:install_error
echo Python installation failed.
pause
exit /b 1

:venv_error
echo Failed to create virtual environment.
pause
exit /b 1

:dependency_error
echo Dependency installation failed.
pause
exit /b 1
