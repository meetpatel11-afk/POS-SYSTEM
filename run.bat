@echo off
setlocal EnableExtensions EnableDelayedExpansion
cd /d "%~dp0"

set "VENV_DIR=.venv"
set "VENV_PY=%VENV_DIR%\Scripts\python.exe"
set "PY_CMD="
set "OPEN_BROWSER=1"

if /i "%~1"=="--no-browser" set "OPEN_BROWSER=0"

where py >nul 2>&1
if !errorlevel! equ 0 (
    py -3 -c "import sys" >nul 2>&1
    if !errorlevel! equ 0 set "PY_CMD=py -3"
)

if not defined PY_CMD (
    where python >nul 2>&1
    if !errorlevel! equ 0 set "PY_CMD=python"
)

if not defined PY_CMD (
    echo [ERROR] Python 3 was not found on PATH.
    echo Install Python 3.8 or newer, then run this file again.
    pause
    exit /b 1
)

echo Starting Bhavani Agro POS...

if not exist "%VENV_PY%" (
    echo Creating virtual environment in %VENV_DIR%...
    %PY_CMD% -m venv "%VENV_DIR%"
    if !errorlevel! neq 0 goto fail
)

echo Checking dependencies...
"%VENV_PY%" -m pip install --disable-pip-version-check --quiet -r requirements.txt
if !errorlevel! neq 0 goto fail

echo App URL: http://127.0.0.1:5000

if "%OPEN_BROWSER%"=="1" (
    start "" powershell -NoProfile -Command "Start-Sleep -Seconds 2; Start-Process 'http://127.0.0.1:5000'"
)

"%VENV_PY%" run.py
set "EXIT_CODE=!errorlevel!"

echo.
if !EXIT_CODE! equ 0 (
    echo Application stopped.
) else (
    echo [ERROR] Application stopped with exit code !EXIT_CODE!.
)

pause
exit /b !EXIT_CODE!

:fail
echo.
echo [ERROR] Setup failed. Check the messages above and try again.
pause
exit /b 1
