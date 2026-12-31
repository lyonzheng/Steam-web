# Development checklist

Follow [AGENTS.md](AGENTS.md) for architecture, security, costs and implementation rules.

## V0.1 — Static library (implemented; verification pending)
- [ ] Browser-verify implemented library, covers, search, filters, sorting, details and favorites.
- [ ] Show honest disconnected/demo status; verify GitHub Pages deployment.

## V0.2 — Cross-device Windows host (preview implemented)
- [x] Replace batch and localhost workflow with visible desktop app and public-site presence UI.
- [x] Add owner-scoped database schema, HTTPS client and expiring heartbeat status.
- [x] Python unit tests and JavaScript connector assertions pass locally.
- [ ] Run the mocked Chromium smoke test (browser executable unavailable in the development environment).
- [ ] Verify owner-supplied backend configuration and two-account RLS isolation.
- [x] GitHub Actions Windows executable build and artifact upload succeeded (run 53023060635); Windows unit tests passed.
- [ ] Test the packaged executable on a real Windows PC and verify Windows/iPhone discovery.
- [ ] Add approved, reversible visible Windows sign-in startup and installer; securely handle session persistence.
- [ ] Review and implement separate device approval/revocation before future control features.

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
