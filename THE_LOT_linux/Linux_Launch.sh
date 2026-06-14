#!/usr/bin/env bash
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_DIR="$SCRIPT_DIR/LOT_Chatbox"
APP_FILE="$APP_DIR/ui/app.py"

if [ ! -f "$APP_FILE" ]; then
  echo
  echo "THE LOT could not find the application file:"
  echo "$APP_FILE"
  echo
  echo "Make sure Linux_Launch.sh is still beside the LOT_Chatbox folder."
  echo
  read -r -p "Press Enter to close this window."
  exit 1
fi

PYTHON=""

if command -v python3 >/dev/null 2>&1; then
  PYTHON="$(command -v python3)"
elif command -v python >/dev/null 2>&1; then
  PYTHON="$(command -v python)"
fi

if [ -z "$PYTHON" ]; then
  echo
  echo "THE LOT could not find Python 3.10 or newer."
  echo
  echo "Install Python 3 and Tkinter using your Linux distro's software manager."
  echo
  echo "Examples:"
  echo "  Ubuntu/Debian: sudo apt update && sudo apt install python3 python3-tk"
  echo "  Fedora:        sudo dnf install python3 python3-tkinter"
  echo "  Arch:          sudo pacman -S python tk"
  echo
  read -r -p "Press Enter to close this window."
  exit 1
fi

"$PYTHON" - <<'PY_CHECK'
import sys

if sys.version_info < (3, 10):
    print("THE LOT found Python, but it is older than Python 3.10.")
    print("Please install Python 3.10 or newer.")
    raise SystemExit(1)

try:
    import tkinter
except Exception:
    print("THE LOT found Python, but Tkinter is missing.")
    print()
    print("Install Tkinter using your Linux distro's software manager.")
    print("Examples:")
    print("  Ubuntu/Debian: sudo apt install python3-tk")
    print("  Fedora:        sudo dnf install python3-tkinter")
    print("  Arch:          sudo pacman -S tk")
    raise SystemExit(1)
PY_CHECK

if [ $? -ne 0 ]; then
  echo
  read -r -p "Press Enter to close this window."
  exit 1
fi

export PYTHONPATH="$APP_DIR"
cd "$APP_DIR" || exit 1

"$PYTHON" ui/app.py
STATUS=$?

if [ $STATUS -ne 0 ]; then
  echo
  echo "THE LOT exited with an error."
  echo "This window stayed open so you can read the message."
  echo
  read -r -p "Press Enter to close this window."
fi
