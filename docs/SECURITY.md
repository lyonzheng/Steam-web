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

**Current scaffold:** no host calls, no credentials, no game launch actions and no streaming functionality.
