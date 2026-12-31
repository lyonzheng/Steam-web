# Security model

The static site is public code. Any key placed in HTML, JavaScript, a GitHub Pages config file or a public GitHub Actions variable should be treated as public.

## Requirements before enabling host actions

1. Authenticate and authorize all host control and streaming sessions; use pairing with user confirmation on the host PC.
2. Use HTTPS and an authenticated, encrypted streaming transport; no direct public exposure of raw Windows control interfaces.
3. Protect sensitive actions from CSRF, unwanted cross-origin requests, replay and brute-force pairing attempts.
4. Keep host endpoints narrowly scoped to approved installed games; do not accept arbitrary executable paths, CLI arguments or shell commands from the browser.
5. Enforce session expiry, disconnect, token rotation and revocation. Never persist session credentials in the repository.
6. Default to LAN-only access. For remote connectivity, evaluate a trusted VPN or similarly protected tunnel and WebRTC NAT traversal/TURN needs.
7. Keep host-side logs limited and avoid exposing private installed-game paths or personal Steam account data publicly.
8. Verify library and streaming integrations with licensing, anti-cheat, DRM and platform terms.

**V0.2 preview:** The Windows app has no inbound network socket. After local explicit consent it publishes limited presence to a dedicated authorized Supabase project. Both clients authenticate to the same owner's account, and table policies restrict rows to that account. Authorization is not a separate device-pairing mechanism; statuses are informational and never authorize control. The database assigns timestamps. Clients stop treating old status as online after 60 seconds. Passwords and session tokens are memory-only; closing or stopping sharing clears the host session and attempts server sign-out. If disconnected unexpectedly, the heartbeat ages out. Backend policy isolation and live deployments must be tested before completion. No remote launch, input, streaming, restriction bypass, or hidden background operation.

The Windows installer optionally adds a visible Windows sign-in shortcut; it is off by default, requires the device owner's approval, and is removed on uninstall. It never starts status sharing or signs in automatically. Do not disable operating-system or network restrictions to install or use it.
