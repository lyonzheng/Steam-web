"""Exercise the deployed presence API with two dedicated test accounts."""

import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen
from uuid import uuid4


def main():
    config = json.loads(
        (Path(__file__).resolve().parents[1] / "cloud-config.json").read_text(
            encoding="utf-8"
        )
    )
    url = config["url"].rstrip("/")
    key = config["publishableKey"]
    target = urlsplit(url)
    if url != "https://foupfffgmwbulsrhsqze.supabase.co" or target.path:
        raise SystemExit("Unexpected test project URL.")
    if not key.startswith("sb_publishable_"):
        raise SystemExit("The test requires a publishable key.")

    credentials = [
        (os.getenv(f"{account}_EMAIL"), os.getenv(f"{account}_PASSWORD"))
        for account in ("OWNER", "OTHER")
    ]
    if not all(email and password for email, password in credentials):
        raise SystemExit("Configure the four Steam Web test account secrets first.")

    def request(method, path, token=None, data=None):
        headers = {"apikey": key, "Accept": "application/json"}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        if data is not None:
            headers["Content-Type"] = "application/json"
        if method == "PATCH":
            headers["Prefer"] = "return=representation"
        body = None if data is None else json.dumps(data).encode()
        try:
            with urlopen(Request(url + path, body, headers, method=method), timeout=15) as response:
                raw = response.read()
                return response.status, json.loads(raw) if raw else None
        except HTTPError as error:
            error.close()
            return error.code, None

    def sign_in(email, password):
        status, result = request(
            "POST", "/auth/v1/token?grant_type=password",
            data={"email": email, "password": password},
        )
        if status != 200:
            raise SystemExit(f"Test account sign-in returned HTTP {status}.")
        return result["access_token"], result["user"]["id"]

    def expect(condition, message):
        if not condition:
            raise SystemExit(message)

    owner_token, owner_id = sign_in(*credentials[0])
    other_token, other_id = sign_in(*credentials[1])
    expect(owner_id != other_id, "Use two distinct test accounts.")

    table = "/rest/v1/steam_web_hosts"
    host = {"host_id": str(uuid4()), "label": "GitHub Actions connection test", "sharing": True}
    row = table + "?" + urlencode({"host_id": f"eq.{host['host_id']}"})
    try:
        status, _ = request("POST", table, owner_token, host)
        expect(status == 201, f"Publishing the test host returned HTTP {status}.")

        status, hosts = request("GET", row, owner_token)
        expect(
            status == 200 and len(hosts) == 1 and hosts[0]["owner_id"] == owner_id
            and hosts[0]["sharing"] is True,
            "The owner could not discover the published host.",
        )
        status, hosts = request("GET", row, other_token)
        expect(status == 200 and hosts == [], "The second account could read the host.")

        status, changed = request("PATCH", row, other_token, {"sharing": False})
        expect(status == 200 and changed == [], "The second account could update the host.")

        status, _ = request("GET", row)
        expect(status in (401, 403), "The API did not reject the anonymous read.")
        print("Live owner discovery and account isolation passed.")
    finally:
        status, _ = request("DELETE", row, owner_token)
        expect(status == 204, f"Test host cleanup returned HTTP {status}.")


if __name__ == "__main__":
    main()
