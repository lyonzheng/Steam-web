# Development checklist

Follow [AGENTS.md](AGENTS.md) for architecture, security, costs and implementation rules.

## V0.1 — Static library (implemented; verification pending)
- [ ] Browser-verify implemented library, covers, search, filters, sorting, details and favorites.
- [ ] Show honest disconnected/demo status; verify GitHub Pages deployment.

## V0.2 — Cross-device Windows host (preview implemented)
- [x] Replace batch and localhost workflow with visible desktop app and public-site presence UI.
- [x] Add owner-scoped database schema, HTTPS client and expiring heartbeat status.
- [x] Python unit tests and JavaScript connector assertions pass locally.
- [x] CI mocked Chromium mobile/library/host-dashboard smoke tests passed (run 53031566880).
- [x] Apply the Supabase presence schema, disable public sign-ups, and commit the public client configuration.
- [x] Verify GitHub Pages serves the configured Supabase URL and publishable key.
- [x] Verify the Supabase Data API integration is installed and automatic table exposure is disabled.
- [x] Verify presence-table RLS and confirm anonymous reads are denied by the live Data API.
- [ ] Verify authenticated access to the presence table and two-account RLS isolation.
- [x] GitHub Actions Windows executable build and artifact upload succeeded (run 53023060635); Windows unit tests passed.
- [x] Verify the configured Windows build passed tests, installer compilation and artifact upload ([run 53036924322](https://github.com/lyonzheng/Steam-web/actions/runs/53036924322)).
- [ ] Test the packaged executable on a real Windows PC and verify Windows/iPhone discovery.
- [x] Installer compilation, offline packaged-app smoke test and artifact upload passed (run 53031566880).
- [ ] Verify approved optional visible sign-in startup, install/uninstall and removal on a real Windows PC.
- [x] Keep sharing credentials memory-only; require explicit sign-in and consent each time.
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
