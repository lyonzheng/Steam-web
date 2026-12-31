import json
import pathlib
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from cloud import CloudClient, load_config


class CloudTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.config = pathlib.Path(self.tmp.name) / "cloud-config.json"
        self.write_config("https://example.supabase.co", "sb_publishable_example")

    def write_config(self, url, key):
        self.config.write_text(json.dumps({"url":url,"publishableKey":key}))

    def test_public_config_only(self):
        self.assertEqual(load_config(self.config)[0], "https://example.supabase.co")
        for url, key in [
            ("http://example.supabase.co", "sb_publishable_example"),
            ("https://example.supabase.co.evil.invalid", "sb_publishable_example"),
            ("https://example.supabase.co", "sb_secret_example"),
        ]:
            self.write_config(url, key)
            with self.assertRaises(ValueError):
                load_config(self.config)

    def test_malformed_missing_and_non_string_config(self):
        for data in [None, [], {"url": 45}, {"url": "https://example.supabase.co", "publishableKey": []}]:
            self.config.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                load_config(self.config)
        self.config.write_text("not JSON")
        with self.assertRaises(ValueError):
            load_config(self.config)
        self.config.unlink()
        with self.assertRaises(ValueError):
            load_config(self.config)

    def test_session_and_scoped_payload(self):
        client = CloudClient(self.config)
        fake = {"access_token":"access", "refresh_token":"refresh", "user":{"id":"user"},"expires_in":3600}
        with patch.object(client, "request", side_effect=[fake, None, None, None]) as req:
            client.sign_in("example@example.invalid", "test")
            client.heartbeat("device", "PC", True, {"installed":True}, 8, 20)
            payload = req.call_args.args[2]
            self.assertEqual(payload["owner_id"], "user")
            self.assertEqual(payload["host_id"], "device")
            self.assertTrue(payload["sharing"])
            self.assertNotIn("password", payload)
            self.assertNotIn("last_seen", payload)
            client.heartbeat("device", "PC", False)
            stopped = req.call_args.args[2]
            self.assertFalse(stopped["sharing"])
            self.assertIsNone(stopped["cpu_percent"])
            client.close()
            self.assertIsNone(client.access)

    def test_refresh_before_expiry(self):
        client = CloudClient(self.config)
        client.refresh = "old"
        fake = {"access_token":"new_access", "refresh_token":"new_refresh", "user":{"id":"user"},"expires_in":3600}
        with patch.object(client, "request", return_value=fake) as req:
            client.ensure_session()
            self.assertEqual(req.call_args.args[0], "/auth/v1/token?grant_type=refresh_token")
            self.assertEqual(client.refresh, "new_refresh")

    def test_unauthenticated_heartbeat_rejected(self):
        client = CloudClient(self.config)
        with self.assertRaises(RuntimeError):
            client.heartbeat("device","PC",True)
