"""HTTPS-only authentication and read-only presence transport."""
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path


def load_config(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        raise ValueError("Cloud configuration is missing or unreadable.") from None
    if not isinstance(data, dict):
        raise ValueError("Cloud configuration has an invalid format.")
    url = data.get("url", "")
    key = data.get("publishableKey", "")
    if not isinstance(url, str) or not re.fullmatch(r"https://[a-z0-9]+\.supabase\.co", url):
        raise ValueError("Configure the project's HTTPS Supabase URL first.")
    if not isinstance(key, str) or not re.fullmatch(r"sb_publishable_[A-Za-z0-9_-]+", key):
        raise ValueError("Use a Supabase publishable key, not a secret key.")
    return url, key


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class CloudClient:
    def __init__(self, config_path):
        self.url, self.key = load_config(config_path)
        self.opener = urllib.request.build_opener(NoRedirect())
        self.access = self.refresh = self.owner_id = None
        self.expires = 0

    def request(self, path, method="GET", body=None, headers=None):
        request_headers = {"apikey": self.key, "Accept": "application/json"}
        if self.access:
            request_headers["Authorization"] = "Bearer " + self.access
        if body is not None:
            request_headers["Content-Type"] = "application/json"
        request_headers.update(headers or {})
        req = urllib.request.Request(
            self.url + path, method=method, headers=request_headers,
            data=None if body is None else json.dumps(body).encode("utf-8"))
        try:
            with self.opener.open(req, timeout=10) as response:
                raw = response.read(1024 * 1024)
                return json.loads(raw) if raw else None
        except urllib.error.HTTPError as exc:
            raise RuntimeError(f"Service request failed (HTTP {exc.code}).") from None
        except (urllib.error.URLError, TimeoutError):
            raise RuntimeError("Could not reach the configured service.") from None

    def _session(self, data):
        self.access = data["access_token"]
        self.refresh = data["refresh_token"]
        self.owner_id = data["user"]["id"]
        self.expires = time.monotonic() + float(data["expires_in"])

    def sign_in(self, email, password):
        self._session(self.request("/auth/v1/token?grant_type=password", "POST",
                                   {"email": email, "password": password}))

    def ensure_session(self):
        if not self.refresh:
            raise RuntimeError("Sign in before sharing.")
        if time.monotonic() >= self.expires - 60:
            self._session(self.request("/auth/v1/token?grant_type=refresh_token", "POST",
                                       {"refresh_token": self.refresh}))

    def heartbeat(self, host_id, label, sharing, steam=None, cpu=None, ram=None):
        self.ensure_session()
        steam = steam or {}
        self.request("/rest/v1/steam_web_hosts?on_conflict=owner_id,host_id", "POST", {
            "owner_id": self.owner_id, "host_id": host_id, "label": label,
            "sharing": sharing, "steam_installed": bool(steam.get("installed", False)),
            "steam_running": bool(steam.get("running", False)),
            "cpu_percent": cpu, "ram_percent": ram,
        }, {"Prefer": "resolution=merge-duplicates,return=minimal"})

    def close(self):
        try:
            if self.access:
                self.request("/auth/v1/logout?scope=local", "POST")
        finally:
            self.access = self.refresh = self.owner_id = None
            self.expires = 0
