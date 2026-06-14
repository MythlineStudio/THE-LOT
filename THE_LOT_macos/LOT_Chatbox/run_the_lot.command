#!/bin/bash
cd "$(dirname "$0")"

export TK_SILENCE_DEPRECATION=1
export PYTHONPATH="$PWD"

if [ -x "/opt/homebrew/bin/python3" ]; then
    PYTHON="/opt/homebrew/bin/python3"
elif [ -x "/usr/local/bin/python3" ]; then
    PYTHON="/usr/local/bin/python3"
elif command -v python3 >/dev/null 2>&1; then
    PYTHON="$(command -v python3)"
else
    echo "THE LOT could not find Python 3.10+."
    echo "Download Python here: https://www.python.org/downloads/"
    echo
    read -p "Press Return to close this window."
    exit 1
fi

"$PYTHON" - <<'PY_CHECK'
import sys
if sys.version_info < (3, 10):
    print("THE LOT recommends Python 3.10 or newer.")
    print("Download Python here: https://www.python.org/downloads/")
    raise SystemExit(1)
try:
    import tkinter
except Exception:
    print("Python is installed, but Tkinter is missing.")
    print("Install the standard Python from https://www.python.org/downloads/ and try again.")
    raise SystemExit(1)
PY_CHECK

if [ $? -ne 0 ]; then
    echo
    read -p "Press Return to close this window."
    exit 1
fi

"$PYTHON" ui/app.py
STATUS=$?
if [ $STATUS -ne 0 ]; then
    echo
    echo "THE LOT exited with an error."
    read -p "Press Return to close this window."
fi
