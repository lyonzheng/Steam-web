"""Visible Windows desktop host. No listener, remote commands, or game launching."""
import json
import os
import platform
import queue
import sys
import threading
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from uuid import UUID, uuid4

import psutil
from cloud import CloudClient, load_config

ROOT = Path(sys.executable).parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent.parent
CONFIG = ROOT / "cloud-config.json"
WEBSITE = "https://lyonzheng.github.io/Steam-web/"
SETUP_GUIDE = "https://github.com/lyonzheng/Steam-web/blob/main/backend/README.md"


def host_id():
    folder = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "SteamWebHost"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "device-id.json"
    try:
        return str(UUID(json.loads(target.read_text())["id"]))
    except (OSError, ValueError, KeyError, TypeError):
        value = str(uuid4())
        target.write_text(json.dumps({"id": value}), encoding="utf-8")
        return value


def steam_status():
    installed = False
    if platform.system() == "Windows":
        import winreg
        for hive, subkey in [(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam"),
                             (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam")]:
            for name in ("SteamPath", "InstallPath"):
                try:
                    with winreg.OpenKey(hive, subkey) as key:
                        path = winreg.QueryValueEx(key, name)[0]
                        if isinstance(path, str) and (Path(path) / "steam.exe").is_file():
                            installed = True
                except OSError:
                    pass
    running = any((p.info.get("name") or "").lower() == "steam.exe"
                  for p in psutil.process_iter(["name"], ad_value=None))
    return {"installed": installed or running, "running": running}


class HostApp:
    def __init__(self, root):
        self.root = root
        root.title("Steam Web Host — v0.2 preview")
        root.geometry("550x525")
        root.minsize(480, 490)
        self.client = None
        self.device = host_id()
        self.sharing = False
        self.busy = False
        self.closing = False
        self.job = None
        self.results = queue.Queue()
        self.configuration_error = None
        try:
            load_config(CONFIG)
        except ValueError as exc:
            self.configuration_error = str(exc)
        frame = ttk.Frame(root, padding=22)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Steam Web Host", font=("Segoe UI", 22, "bold")).pack(anchor="w")
        ttk.Label(frame, text="Read-only PC status • No remote game controls").pack(anchor="w", pady=(4, 14))
        self.status = tk.StringVar(value=self.configuration_error or "Not sharing • Sign in to begin")
        ttk.Label(frame, textvariable=self.status, wraplength=470, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 12))
        self.entries = {}
        for name, default, mask in [("Host label", "Gaming PC", ""), ("Account email", "", ""), ("Password", "", "*")]:
            ttk.Label(frame, text=name).pack(anchor="w")
            entry = ttk.Entry(frame, show=mask)
            entry.insert(0, default)
            entry.pack(fill="x", pady=(3, 9))
            self.entries[name] = entry
        self.consent = tk.BooleanVar()
        self.permission = ttk.Checkbutton(frame, variable=self.consent,
            text="I have permission to share this PC's basic status.")
        self.permission.pack(anchor="w", pady=3)
        actions = ttk.Frame(frame)
        actions.pack(fill="x", pady=(8, 3))
        self.start = ttk.Button(actions, text="Sign in & start sharing", command=self.start_share)
        self.start.pack(side="left")
        self.stop = ttk.Button(actions, text="Stop sharing", command=self.stop_share, state="disabled")
        self.stop.pack(side="left", padx=8)
        links = ttk.Frame(frame)
        links.pack(anchor="w", pady=5)
        ttk.Button(links, text="Open Steam Web", command=self.open_web).pack(side="left")
        ttk.Button(links, text="Setup guide", command=self.open_setup).pack(side="left", padx=8)
        ttk.Label(frame, text="Shares name, CPU/RAM usage and Steam availability only.\nClosing this app stops sharing. No account credentials are saved.",
                  wraplength=470).pack(anchor="w", pady=(8, 0))
        self.set_controls()
        root.protocol("WM_DELETE_WINDOW", self.close)
        root.after(100, self.drain)

    def open_web(self):
        import webbrowser
        webbrowser.open(WEBSITE)

    def open_setup(self):
        import webbrowser
        webbrowser.open(SETUP_GUIDE)

    def set_controls(self):
        blocked = self.busy or self.sharing or bool(self.configuration_error)
        self.start.config(state="disabled" if blocked else "normal")
        self.stop.config(state="normal" if self.sharing and not self.busy else "disabled")
        self.permission.config(state="disabled" if blocked else "normal")
        for entry in self.entries.values():
            entry.config(state="disabled" if blocked else "normal")

    def run(self, task, callback):
        self.busy = True
        self.set_controls()
        def work():
            try:
                self.results.put((callback, None, task()))
            except Exception as exc:
                # Only our bounded, user-friendly transport errors are displayed.
                self.results.put((callback, str(exc) if isinstance(exc, (RuntimeError, ValueError)) else "Unexpected host error.", None))
        threading.Thread(target=work, daemon=True).start()

    def drain(self):
        try:
            while True:
                callback, error, value = self.results.get_nowait()
                self.busy = False
                callback(error, value)
                self.set_controls()
                if self.closing and not self.busy:
                    self.close()
                    if self.busy:
                        self.root.after(100, self.drain)
                    return
        except queue.Empty:
            pass
        self.root.after(100, self.drain)

    def start_share(self):
        if self.configuration_error:
            self.status.set(self.configuration_error)
            return
        if not self.consent.get():
            messagebox.showinfo("Permission required", "Confirm authorization before sharing.")
            return
        self.label = self.entries["Host label"].get().strip()
        email = self.entries["Account email"].get().strip()
        password = self.entries["Password"].get()
        self.entries["Password"].delete(0, "end")
        if not 1 <= len(self.label) <= 64 or not email or not password:
            self.status.set("Enter a host label, email and password.")
            return
        self.status.set("Signing in…")
        def task():
            client = CloudClient(CONFIG)
            client.sign_in(email, password)
            try:
                client.heartbeat(self.device, self.label, True, steam_status(),
                                 psutil.cpu_percent(interval=0.2), psutil.virtual_memory().percent)
            except Exception:
                try:
                    client.close()
                except Exception:
                    pass
                raise
            return client
        def done(error, client):
            if error:
                self.status.set(error)
                return
            self.client = client
            self.sharing = True
            self.status.set("Sharing status • Open the website on your other device.")
            self.schedule()
        self.run(task, done)

    def schedule(self):
        if self.sharing and not self.closing:
            self.job = self.root.after(15000, self.tick)

    def tick(self):
        self.job = None
        if not self.sharing or self.closing:
            return
        def task():
            self.client.heartbeat(self.device, self.label, True, steam_status(),
                                  psutil.cpu_percent(interval=0.2), psutil.virtual_memory().percent)
        def done(error, _):
            self.status.set("Sharing status • Updated" if not error else "Update failed • Retrying while the app is open.")
            self.schedule()
        self.run(task, done)

    def stop_share(self):
        if self.job is not None:
            self.root.after_cancel(self.job)
            self.job = None
        self.sharing = False
        client, self.client = self.client, None
        self.status.set("Stopping sharing…")
        def task():
            try:
                client.heartbeat(self.device, self.label, False)
            finally:
                client.close()
        def done(error, _):
            self.status.set("Not sharing" if not error else "Stopped locally. The website may show the last update until it expires.")
        self.run(task, done)

    def close(self):
        self.closing = True
        if self.busy:
            return
        if self.sharing:
            self.stop_share()
            return
        self.root.destroy()


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        # Offline check used by the build workflow. Never sign in or publish status.
        data = json.loads(CONFIG.read_text(encoding="utf-8"))
        if data != {"url": "", "publishableKey": ""}:
            load_config(CONFIG)
        steam_status()
        psutil.virtual_memory()
        sys.exit(0)
    root = tk.Tk()
    HostApp(root)
    root.mainloop()
