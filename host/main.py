"""Read-only loopback development host. No LAN listener or launch endpoints."""
import secrets
import time
import threading
import platform
from pathlib import Path
import psutil
import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Annotated
from pydantic import StringConstraints

ROOT = Path(__file__).resolve().parent.parent
ORIGIN = "http://127.0.0.1:8765"
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
lock = threading.Lock()
started = time.monotonic()
code = secrets.token_urlsafe(24)
expires = started + 300
token = None
session_expiry = 0
attempts = 0

@app.middleware("http")
async def guard(request: Request, call_next):
    if request.headers.get("host") != "127.0.0.1:8765":
        raise_response = __import__("starlette.responses", fromlist=["JSONResponse"]).JSONResponse
        return raise_response({"detail":"Invalid host"}, status_code=403)
    origin = request.headers.get("origin")
    if origin and origin != ORIGIN or request.method == "POST" and origin != ORIGIN:
        from starlette.responses import JSONResponse
        return JSONResponse({"detail":"Invalid origin"}, status_code=403)
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    return response

class Pair(BaseModel):
    code: Annotated[str, StringConstraints(max_length=100)]

@app.get("/api/health")
def health():
    return {"version":"0.2-dev"}

@app.post("/api/pair")
def pair(body: Pair):
    global attempts, token, session_expiry, code
    with lock:
        if not code or time.monotonic() > expires or attempts >= 5:
            raise HTTPException(403, "Restart host to generate a new code")
        attempts += 1
        if not secrets.compare_digest(body.code.encode(), code.encode()):
            raise HTTPException(403, "Invalid code")
        code = None
        token = secrets.token_urlsafe(32)
        session_expiry = time.monotonic() + 3600
        return {"token":token}

def authorize(request):
    if not token or time.monotonic() >= session_expiry or not secrets.compare_digest(request.headers.get("authorization","").encode(), ("Bearer "+token).encode()):
        raise HTTPException(401, "Session invalid")

def steam_status():
    installed = False
    if platform.system() == "Windows":
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as key:
                path = winreg.QueryValueEx(key,"SteamPath")[0]
                installed = (Path(path) / "steam.exe").is_file()
        except OSError:
            pass
    running = False
    for proc in psutil.process_iter(["name"]):
        try:
            if (proc.info["name"] or "").lower() == "steam.exe":
                running = True
                break
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    return {"installed":installed,"running":running}

@app.get("/api/status")
def status(request: Request):
    with lock:
        authorize(request)
    return {"version":"0.2-dev","online":True,"uptime_seconds":int(time.monotonic()-started),"cpu_percent":psutil.cpu_percent(),"ram_percent":psutil.virtual_memory().percent,"steam":steam_status(),"streaming":False}

@app.post("/api/disconnect")
def disconnect(request: Request):
    global token
    with lock:
        authorize(request)
        token = None
    return {"disconnected":True}

@app.get("/")
def index():
    return FileResponse(ROOT / "index.html")

@app.get("/{folder}/{name}")
def assets(folder: str, name: str):
    if (folder,name) not in {("css","style.css"),("js","app.js"),("js","connector.js")}:
        raise HTTPException(404)
    return FileResponse(ROOT / folder / name)

if __name__ == "__main__":
    print("Open "+ORIGIN+" on this PC. Pairing code (expires in 5 minutes): "+code, flush=True)
    uvicorn.run(app, host="127.0.0.1", port=8765, access_log=False)
