# Development checklist

Follow [AGENTS.md](AGENTS.md) for architecture, security, costs and implementation rules.

## V0.1 — Static library (implemented; verification pending)
- [ ] Browser-verify implemented library, covers, search, filters, sorting, details and favorites.
- [ ] Show honest disconnected/demo status; verify GitHub Pages deployment.

## V0.2 — Windows connector (loopback foundation implemented; untested)
- [ ] Verify loopback startup, console pairing, authenticated status and disconnect on Windows.
- [ ] Implement authorized local host service, pairing and online/offline status.
- [ ] Validate browser HTTPS and local-network compatibility.

## V0.3 — Steam integration
- [ ] Synchronize owned games, covers, descriptions, installation status and playtime.
- [ ] Implement explicitly authorized launching and session status.

## V0.4 — Streaming
- [ ] Evaluate Sunshine and Moonlight WebRTC Web compatibility and licensing.
- [ ] Implement and test LAN video/audio streaming with GPU encoding and WebRTC.

## V0.5 — Input
- [ ] Keyboard, mouse and Gamepad API controller support; release inputs on disconnect.

## V0.6 — Mobile
- [ ] Responsive phone/tablet streaming interface and touch controls.

## V0.7 — Settings
- [ ] Resolution, FPS and bitrate controls; save non-sensitive preferences locally.

## V1.0 — Remote access
- [ ] Secure authenticated remote networking, revocable pairing and encrypted sessions.
- [ ] Verify security, reliability, latency and any relay costs before release.

Target: $0/month LAN hosting, excluding electricity. No public credentials or unauthenticated host control. Check items only after verification.
