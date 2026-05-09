@echo off
setlocal

set "APP_DIR=%~dp0delivery-route-optimizer"
set "APP_URL=http://localhost:5000/"
set "BUNDLED_PYTHON=C:\Users\tharu\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"

cd /d "%APP_DIR%"

if exist "%~dp0.venv\Scripts\python.exe" (
    set "PYTHON_CMD=""%~dp0.venv\Scripts\python.exe"""
)

if not defined PYTHON_CMD if exist "%BUNDLED_PYTHON%" (
    set "PYTHON_CMD=""%BUNDLED_PYTHON%"""
)

if not defined PYTHON_CMD (
    where py >nul 2>nul
    if %ERRORLEVEL% EQU 0 (
        set "PYTHON_CMD=py"
    ) else (
        set "PYTHON_CMD=python"
    )
)

echo Starting Delivery Route Optimizer...
echo.
echo Website URL: %APP_URL%
echo.

start "Delivery Route Optimizer Server" cmd /k "cd /d ""%APP_DIR%"" && %PYTHON_CMD% -m pip install -r requirements.txt && %PYTHON_CMD% app.py"
timeout /t 5 >nul
start "" "%APP_URL%"

echo The website should now be open in your browser.
echo Keep the server window open while using the website.
echo.
pause
