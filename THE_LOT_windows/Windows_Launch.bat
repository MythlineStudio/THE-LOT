@echo off
setlocal EnableDelayedExpansion

title THE LOT Launcher
cd /d "%~dp0"

set "APP_DIR=%~dp0LOT_Chatbox"
set "APP_FILE=%APP_DIR%\ui\app.py"
set "PYTHON_DOWNLOAD=https://www.python.org/downloads/"

if not exist "%APP_FILE%" (
    echo.
    echo THE LOT could not find the application file:
    echo %APP_FILE%
    echo.
    echo Make sure you did not move Windows_Launch.bat away from the THE LOT folder.
    echo.
    pause
    exit /b 1
)

set "PYTHON_CMD="

where py >nul 2>nul
if not errorlevel 1 (
    py -3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3,10) else 1)" >nul 2>nul
    if not errorlevel 1 set "PYTHON_CMD=py -3"
)

if not defined PYTHON_CMD (
    where python >nul 2>nul
    if not errorlevel 1 (
        python -c "import sys; raise SystemExit(0 if sys.version_info >= (3,10) else 1)" >nul 2>nul
        if not errorlevel 1 set "PYTHON_CMD=python"
    )
)

if not defined PYTHON_CMD (
    for /d %%D in ("%LOCALAPPDATA%\Programs\Python\Python3*") do (
        if exist "%%D\python.exe" (
            "%%D\python.exe" -c "import sys; raise SystemExit(0 if sys.version_info >= (3,10) else 1)" >nul 2>nul
            if not errorlevel 1 set "PYTHON_CMD=%%D\python.exe"
        )
    )
)

if not defined PYTHON_CMD (
    for /d %%D in ("C:\Program Files\Python3*") do (
        if exist "%%D\python.exe" (
            "%%D\python.exe" -c "import sys; raise SystemExit(0 if sys.version_info >= (3,10) else 1)" >nul 2>nul
            if not errorlevel 1 set "PYTHON_CMD=%%D\python.exe"
        )
    )
)

if not defined PYTHON_CMD (
    for /d %%D in ("C:\Program Files (x86)\Python3*") do (
        if exist "%%D\python.exe" (
            "%%D\python.exe" -c "import sys; raise SystemExit(0 if sys.version_info >= (3,10) else 1)" >nul 2>nul
            if not errorlevel 1 set "PYTHON_CMD=%%D\python.exe"
        )
    )
)

if not defined PYTHON_CMD (
    echo.
    echo THE LOT could not find Python 3.10 or newer.
    echo.
    echo THE LOT needs Python 3.10 or newer to run.
    echo.
    echo Opening the official Python download page now...
    echo.
    echo When installing Python:
    echo 1. Click Download Python.
    echo 2. Run the installer.
    echo 3. If you see "Add python.exe to PATH", check it.
    echo 4. Click Install Now.
    echo 5. When Python finishes installing, close this window.
    echo 6. Double-click Windows_Launch.bat again.
    echo.
    start "" "%PYTHON_DOWNLOAD%"
    pause
    exit /b 1
)

%PYTHON_CMD% -c "import tkinter" >nul 2>nul
if errorlevel 1 (
    echo.
    echo THE LOT found Python, but Tkinter is missing.
    echo.
    echo Please install the standard Python from python.org.
    echo Opening the official Python download page now...
    echo.
    start "" "%PYTHON_DOWNLOAD%"
    pause
    exit /b 1
)

set "PYTHONPATH=%APP_DIR%"
cd /d "%APP_DIR%"
%PYTHON_CMD% ui\app.py

if errorlevel 1 (
    echo.
    echo THE LOT exited with an error.
    echo This window stayed open so you can read the message instead of watching it vanish like a raccoon in headlights.
    echo.
    pause
)

endlocal