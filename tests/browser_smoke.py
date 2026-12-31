"""Local Chromium smoke test with mocked cloud requests; no live service required."""
import json
import threading
import http.server
from pathlib import Path
from datetime import datetime, timezone, timedelta
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)
    def log_message(self, *args):
        pass

server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/"
try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width":390,"height":844})
        page.route("https://cdn.cloudflare.steamstatic.com/**", lambda route: route.abort())
        page.route("**/cloud-config.json", lambda route: route.fulfill(json={"url":"","publishableKey":""}))
        page.goto(url)
        expect(page.locator("#host-info")).to_contain_text("not configured")
        expect(page.locator("#host-login")).to_be_hidden()
        expect(page.locator(".game")).to_have_count(8)
        page.locator("#search").fill("Portal")
        expect(page.locator(".game")).to_have_count(1)
        expect(page.locator(".game h3")).to_have_text("Portal 2")
        page.get_by_role("button", name="Details").click()
        expect(page.locator("#detail")).to_be_visible()
        expect(page.get_by_role("button", name="Play unavailable", exact=False)).to_be_disabled()
        page.locator("#close").click()
        page.get_by_role("button", name="Favorite Portal 2").click()
        page.locator("#search").fill("")
        page.locator('[data-filter="favorite"]').click()
        expect(page.locator(".game")).to_have_count(1)
        page.locator('[data-filter="all"]').click()
        page.locator("#genre").select_option("Strategy")
        expect(page.locator(".game")).to_have_count(2)
        page.locator("#genre").select_option("")
        page.locator("#sort").select_option("reverse")
        expect(page.locator(".game h3").first).to_have_text("Terraria")
        page.locator("#view").click()
        expect(page.locator("#games")).to_have_class("grid list")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.unroute("**/cloud-config.json")
        cfg = {"url":"https://example.supabase.co","publishableKey":"sb_publishable_test"}
        page.route("**/cloud-config.json", lambda route: route.fulfill(json=cfg))
        def api(route):
            path = route.request.url
            headers = {"Access-Control-Allow-Origin":"*", "Access-Control-Allow-Headers":"apikey,authorization,content-type","Access-Control-Allow-Methods":"GET,POST,OPTIONS"}
            if route.request.method == "OPTIONS":
                route.fulfill(status=204,headers=headers)
            elif "/token?" in path:
                route.fulfill(json={"access_token":"mock-access","refresh_token":"mock-refresh","expires_in":3600},headers=headers)
            elif "/steam_web_hosts?" in path:
                now = datetime.now(timezone.utc)
                rows = [
                    {"host_id":"1","label":"Gaming PC","sharing":True,"steam_installed":True,"steam_running":True,"cpu_percent":12,"ram_percent":37,"last_seen":now.isoformat()},
                    {"host_id":"2","label":"Old PC","sharing":True,"steam_installed":True,"steam_running":False,"cpu_percent":55,"ram_percent":80,"last_seen":(now-timedelta(minutes=2)).isoformat()},
                ]
                route.fulfill(json=rows, headers=headers)
            elif "/logout?" in path:
                route.fulfill(status=204,headers=headers)
            else:
                route.abort()
        page.route("https://example.supabase.co/**",api)
        page.reload()
        expect(page.locator("#host-login")).to_be_visible()
        page.locator('[data-filter="favorite"]').click()
        expect(page.locator(".game")).to_have_count(1)
        expect(page.locator(".game h3")).to_have_text("Portal 2")
        page.locator("#account-email").fill("test@example.invalid")
        page.locator("#account-password").fill("fake-password")
        page.locator("#connect-host").click()
        expect(page.locator(".host-card")).to_have_count(2)
        expect(page.locator(".status")).to_contain_text("1 PC online")
        expect(page.locator(".host-card").nth(0)).to_contain_text("CPU 12%")
        expect(page.locator(".host-card").nth(1)).to_contain_text("Offline")
        expect(page.locator(".host-card").nth(1)).not_to_contain_text("CPU")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.locator("#disconnect-host").click()
        expect(page.locator("#host-login")).to_be_visible()
        expect(page.locator(".host-card")).to_have_count(0)
        browser.close()
    print("Chromium mobile smoke test passed (mocked backend)")
finally:
    server.shutdown()
