import os
import platform
import subprocess
import threading
import tkinter as tk
import webbrowser
from pathlib import Path
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText

from engine.engine_bridge import get_ollama_status, get_system_info, run_prompt

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "output"
LOGO_PATH = BASE_DIR / "resources" / "TheLOTTransparent.png"

OLLAMA_DOWNLOAD_URL = "https://ollama.com/download"
OLLAMA_LIBRARY_URL = "https://ollama.com/library"
PYTHON_DOWNLOAD_URL = "https://www.python.org/downloads/"


class LOTChatbox(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("THE LOT — Local-Only Toolset")
        self.geometry("1050x680")
        self.minsize(950, 620)
        self.configure(bg="#0f1115")

        self.mode = tk.StringVar(value="PLAN")
        self.selected_model = tk.StringVar(value="")
        self.status_text = tk.StringVar(value="Checking Ollama...")
        self.model_text = tk.StringVar(value="Active model: checking...")
        self.system_text = tk.StringVar(value="")
        self.is_running = False

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_rowconfigure(0, weight=1)

        main = tk.Frame(self, bg="#0f1115")
        main.grid(row=0, column=0, sticky="nsew", padx=24, pady=24)
        main.grid_columnconfigure(0, weight=1)
        main.grid_rowconfigure(1, weight=1)

        tk.Label(main, text="OUTPUT", bg="#0f1115", fg="#d8dee9", font=("Helvetica", 13, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 8))

        self.output_box = ScrolledText(
            main,
            bg="#161a22",
            fg="#e6edf3",
            insertbackground="#e6edf3",
            font=("Menlo", 13),
            wrap="word",
            relief="flat",
            padx=14,
            pady=14,
        )
        self.output_box.grid(row=1, column=0, sticky="nsew")
        self.output_box.insert("end", "THE LOT READY\n")

        input_frame = tk.Frame(main, bg="#0f1115")
        input_frame.grid(row=2, column=0, sticky="ew", pady=(18, 0))
        input_frame.grid_columnconfigure(0, weight=1)

        tk.Label(input_frame, text="INPUT", bg="#0f1115", fg="#d8dee9", font=("Helvetica", 13, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 8))

        self.input_box = tk.Text(
            input_frame,
            height=4,
            bg="#ffffff",
            fg="#111111",
            insertbackground="#111111",
            font=("Menlo", 13),
            wrap="word",
            relief="flat",
            padx=12,
            pady=10,
        )
        self.input_box.grid(row=1, column=0, sticky="ew")
        self.input_box.bind("<Return>", self.handle_enter)
        self.input_box.bind("<Shift-Return>", self.handle_shift_enter)
        self.input_box.focus_set()

        sidebar = tk.Frame(self, bg="#0b0d11", width=260)
        sidebar.grid(row=0, column=1, sticky="ns", padx=(0, 24), pady=24)
        sidebar.grid_propagate(False)

        self.add_logo(sidebar)
        self.add_status(sidebar)
        self.add_modes(sidebar)

        spacer = tk.Frame(sidebar, bg="#0b0d11")
        spacer.pack(expand=True, fill="both")

        self.run_button = tk.Label(sidebar, text="RUN", bg="#1f6feb", fg="#ffffff", font=("Helvetica", 13, "bold"), cursor="hand2", padx=12, pady=12)
        self.run_button.pack(fill="x", padx=24, pady=(0, 12))
        self.run_button.bind("<Button-1>", self.handle_run_click)
        self.run_button.bind("<Enter>", lambda event: self.run_button.config(bg="#388bfd") if not self.is_running else None)
        self.run_button.bind("<Leave>", lambda event: self.run_button.config(bg="#1f6feb") if not self.is_running else None)

        self.output_button = tk.Label(sidebar, text="OPEN OUTPUT", bg="#30363d", fg="#ffffff", font=("Helvetica", 13, "bold"), cursor="hand2", padx=12, pady=12)
        self.output_button.pack(fill="x", padx=24, pady=(0, 24))
        self.output_button.bind("<Button-1>", lambda event: self.open_output())
        self.output_button.bind("<Enter>", lambda event: self.output_button.config(bg="#484f58"))
        self.output_button.bind("<Leave>", lambda event: self.output_button.config(bg="#30363d"))

        self.refresh_status()

    def add_logo(self, parent):
        if LOGO_PATH.exists():
            try:
                raw_logo = tk.PhotoImage(file=str(LOGO_PATH))
                self.logo_img = raw_logo.subsample(8, 8)
                tk.Label(parent, image=self.logo_img, bg="#0b0d11").pack(pady=(8, 16))
                return
            except Exception:
                pass
        tk.Label(parent, text="THE LOT", bg="#0b0d11", fg="#ffffff", font=("Helvetica", 22, "bold")).pack(pady=(20, 22))

    def add_status(self, parent):
        tk.Label(parent, textvariable=self.status_text, bg="#0b0d11", fg="#ffffff", font=("Helvetica", 12, "bold"), wraplength=210, justify="left").pack(anchor="w", padx=24, pady=(0, 4))
        tk.Label(parent, textvariable=self.model_text, bg="#0b0d11", fg="#c9d1d9", font=("Helvetica", 10), wraplength=210, justify="left").pack(anchor="w", padx=24, pady=(0, 8))

        self.model_menu = ttk.Combobox(parent, textvariable=self.selected_model, state="readonly", width=24)
        self.model_menu.pack(fill="x", padx=24, pady=(0, 8))

        self.setup_frame = tk.Frame(parent, bg="#0b0d11")
        self.setup_frame.pack(fill="x", padx=24, pady=(0, 12))

        self.ollama_download_button = self.link_button(self.setup_frame, "Ollama Download", OLLAMA_DOWNLOAD_URL)
        self.ollama_library_button = self.link_button(self.setup_frame, "Ollama Library", OLLAMA_LIBRARY_URL)
        self.python_button = self.link_button(self.setup_frame, "Python Downloads", PYTHON_DOWNLOAD_URL)

        self.system_label = tk.Label(parent, textvariable=self.system_text, bg="#0b0d11", fg="#8b949e", font=("Helvetica", 9), wraplength=210, justify="left")
        self.system_label.pack(anchor="w", padx=24, pady=(0, 8))

    def link_button(self, parent, text, url):
        label = tk.Label(parent, text=text, bg="#30363d", fg="#ffffff", font=("Helvetica", 10, "bold"), cursor="hand2", padx=8, pady=7)
        label.pack(fill="x", pady=(0, 6))
        label.bind("<Button-1>", lambda event: webbrowser.open(url))
        label.bind("<Enter>", lambda event: label.config(bg="#484f58"))
        label.bind("<Leave>", lambda event: label.config(bg="#30363d"))
        return label

    def add_modes(self, parent):
        tk.Label(parent, text="MODE", bg="#0b0d11", fg="#ffffff", font=("Helvetica", 15, "bold")).pack(anchor="w", padx=24, pady=(8, 14))
        for m in ["PLAN", "SUMMARIZE", "DECIDE", "WRITE"]:
            tk.Radiobutton(parent, text=m, value=m, variable=self.mode, bg="#0b0d11", fg="#ffffff", selectcolor="#1f6feb", activebackground="#0b0d11", activeforeground="#ffffff", font=("Helvetica", 13, "bold")).pack(anchor="w", padx=24, pady=8)

    def refresh_status(self):
        status = get_ollama_status()
        info = get_system_info()
        ram = "Unknown RAM" if info["ram_gb"] is None else f"{info['ram_gb']} GB RAM"
        python_note = f"Python {info['python_version']}"
        if not info["python_ok"]:
            python_note += " — update recommended"
        self.system_text.set(f"{info['os']} / {info['architecture']} / {ram}\n{python_note}")

        state = status["state"]
        self.status_text.set(state)

        models = status["models"]
        self.model_menu["values"] = models
        if models:
            if self.selected_model.get() not in models:
                self.selected_model.set(status["active_model"])
            self.model_text.set(f"Active model: {self.selected_model.get()}")
        else:
            self.selected_model.set("")
            self.model_text.set("Active model: none")

        self.show_setup_buttons(state, info["python_ok"])
        self.after(10000, self.refresh_status)

    def show_setup_buttons(self, state, python_ok):
        need_ollama = state == "Ollama Not Available"
        need_library = state == "No Models Installed"
        need_python = not python_ok

        self.ollama_download_button.pack_forget()
        self.ollama_library_button.pack_forget()
        self.python_button.pack_forget()

        if need_ollama:
            self.ollama_download_button.pack(fill="x", pady=(0, 6))
        if need_library:
            self.ollama_library_button.pack(fill="x", pady=(0, 6))
        if need_python:
            self.python_button.pack(fill="x", pady=(0, 6))

    def handle_enter(self, event):
        prompt = self.input_box.get("1.0", "end").strip()
        if prompt and not self.is_running:
            self.run()
        return "break"

    def handle_shift_enter(self, event):
        self.input_box.insert("insert", "\n")
        return "break"

    def handle_run_click(self, event):
        if not self.is_running:
            self.run()

    def set_running_state(self, running):
        self.is_running = running
        if running:
            self.run_button.config(text="RUNNING...", bg="#484f58", cursor="arrow")
        else:
            self.run_button.config(text="RUN", bg="#1f6feb", cursor="hand2")

    def run(self):
        prompt = self.input_box.get("1.0", "end").strip()
        if not prompt or self.is_running:
            return
        self.set_running_state(True)
        self.output_box.delete("1.0", "end")
        self.output_box.insert("end", "Running...\n")
        mode = self.mode.get()
        model = self.selected_model.get().strip() or None
        threading.Thread(target=self.run_worker, args=(prompt, mode, model), daemon=True).start()

    def run_worker(self, prompt, mode, model):
        result = run_prompt(prompt, mode, model)
        self.after(0, lambda: self.finish_run(result))

    def finish_run(self, result):
        self.output_box.delete("1.0", "end")
        self.output_box.insert("end", result)
        self.input_box.delete("1.0", "end")
        self.set_running_state(False)
        self.refresh_status()

    def open_output(self):
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        system = platform.system()
        try:
            if system == "Darwin":
                subprocess.run(["open", str(OUTPUT_DIR)], check=False)
            elif system == "Windows":
                os.startfile(str(OUTPUT_DIR))  # type: ignore[attr-defined]
            else:
                subprocess.run(["xdg-open", str(OUTPUT_DIR)], check=False)
        except Exception as e:
            self.output_box.delete("1.0", "end")
            self.output_box.insert("end", f"Could not open output folder automatically.\n\nFolder location:\n{OUTPUT_DIR}\n\nError: {e}")


if __name__ == "__main__":
    app = LOTChatbox()
    app.mainloop()
