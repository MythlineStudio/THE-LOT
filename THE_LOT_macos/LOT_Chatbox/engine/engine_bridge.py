import json
import platform
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.error import URLError, HTTPError
from urllib.request import Request, urlopen

OUTPUT_DIR = Path(__file__).resolve().parents[1] / "output"
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"
OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"

MODES = {
    "PLAN": "Create a useful, practical plan. Be specific. Do not explain your reasoning.",
    "SUMMARIZE": "Create a concise, structured summary. Do not explain your reasoning.",
    "DECIDE": "Evaluate the options and give one clear decision with brief reasoning. Do not reveal internal thinking.",
    "WRITE": "Produce clean, ready-to-use written output. Do not explain your reasoning.",
}

FILLER_INPUTS = {"hi", "hello", "hey", "test", "ok", "okay"}
MAX_OUTPUT_CHARS = 6000


def get_system_info():
    return {
        "os": platform.system() or "Unknown",
        "architecture": platform.machine() or "Unknown",
        "python_version": platform.python_version(),
        "python_ok": sys.version_info >= (3, 10),
        "ram_gb": _get_ram_gb(),
    }


def _get_ram_gb():
    try:
        if platform.system() == "Darwin":
            import subprocess
            result = subprocess.run(["sysctl", "-n", "hw.memsize"], capture_output=True, text=True, timeout=2)
            if result.returncode == 0:
                return round(int(result.stdout.strip()) / (1024 ** 3))
        if platform.system() == "Linux":
            meminfo = Path("/proc/meminfo")
            if meminfo.exists():
                for line in meminfo.read_text(encoding="utf-8", errors="ignore").splitlines():
                    if line.startswith("MemTotal:"):
                        kb = int(line.split()[1])
                        return round(kb / (1024 ** 2))
        if platform.system() == "Windows":
            import ctypes
            class MEMORYSTATUSEX(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]
            stat = MEMORYSTATUSEX()
            stat.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):
                return round(stat.ullTotalPhys / (1024 ** 3))
    except Exception:
        pass
    return None


def is_ollama_available():
    try:
        with urlopen(OLLAMA_BASE_URL, timeout=2) as response:
            return 200 <= response.status < 500
    except Exception:
        return False


def get_available_models():
    try:
        with urlopen(OLLAMA_TAGS_URL, timeout=3) as response:
            raw = response.read().decode("utf-8")
        data = json.loads(raw or "{}")
        models = []
        for model in data.get("models", []):
            name = model.get("name")
            if name:
                models.append(name)
        return models
    except Exception:
        return []


def get_ollama_status():
    if not is_ollama_available():
        return {"state": "Ollama Not Available", "models": [], "active_model": None}
    models = get_available_models()
    if not models:
        return {"state": "No Models Installed", "models": [], "active_model": None}
    return {"state": "Connected", "models": models, "active_model": models[0]}


def clean_output(text):
    text = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", text)
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"Thinking\.\.\..*?done thinking\.", "", text, flags=re.DOTALL | re.IGNORECASE)
    return text.strip()


def run_prompt(prompt, mode, model_name=None):
    cleaned = prompt.strip().lower()

    if len(cleaned) < 10 or cleaned in FILLER_INPUTS:
        return "Awaiting a concrete task."

    if mode not in MODES:
        return "Invalid mode."

    status = get_ollama_status()
    if status["state"] == "Ollama Not Available":
        return (
            "Ollama Not Available\n\n"
            "THE LOT talks to Ollama locally at http://localhost:11434.\n"
            "Open Ollama, wait a few seconds, then try again.\n\n"
            "If Ollama is not installed yet, use the Ollama Download button."
        )
    if status["state"] == "No Models Installed":
        return (
            "No Models Installed\n\n"
            "Ollama is running, but it has no local AI model installed yet.\n"
            "Use the Ollama Library button, choose a model, then install it from Terminal/Command Prompt.\n\n"
            "Beginner-friendly examples:\n"
            "ollama pull qwen3:8b\n"
            "ollama pull llama3.2\n"
            "ollama pull phi3:mini"
        )

    models = status["models"]
    model = model_name if model_name in models else status["active_model"]

    system_prompt = """
You are THE LOT, a local-only AI workbench.

Mode: {mode}
Instruction: {instruction}

Rules:
- Return only the final answer.
- Do not show thinking.
- Do not show internal reasoning.
- Do not use phrases like "Okay" or "the user wants."
- Be practical, direct, and useful.
""".format(mode=mode, instruction=MODES[mode]).strip()

    final_prompt = "/no_think\n\n" + system_prompt + "\n\nUser task:\n" + prompt

    payload = {
        "model": model,
        "prompt": final_prompt,
        "stream": False,
        "options": {"temperature": 0.4},
    }

    try:
        request = Request(
            OLLAMA_GENERATE_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(request, timeout=180) as response:
            data = json.loads(response.read().decode("utf-8"))
    except (URLError, HTTPError):
        return "Disconnected During Generation\n\nOllama stopped responding while THE LOT was working. Start Ollama again, then try once more."
    except Exception as e:
        return "Model unavailable.\n\nError: {error}".format(error=e)

    output = clean_output(data.get("response", ""))

    if not output:
        return "Model returned no output. Try a shorter prompt or a different installed model."

    if len(output) > MAX_OUTPUT_CHARS:
        output = output[:MAX_OUTPUT_CHARS] + "\n\n[...truncated]"

    save_output(output, mode)
    return output


def save_output(content, mode):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_mode = mode.lower().replace(" ", "_")
    path = OUTPUT_DIR / "{ts}_{mode}.txt".format(ts=ts, mode=safe_mode)
    path.write_text(content, encoding="utf-8")
