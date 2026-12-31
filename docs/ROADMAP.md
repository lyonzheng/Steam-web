# Roadmap

## v0.1 — static frontend scaffold (current)
- [x] Mobile-friendly library layout, search, sample entries
- [x] Disabled host pairing and game launch actions
- [x] Architecture and security documentation
- [ ] Deploy to GitHub Pages

## v0.2 — host discovery
- [ ] Select Windows host implementation language and installer format
- [ ] Implement read-only installed game discovery
- [ ] Implement authenticated local status API
- [ ] Pairing and revocation flow; no exposed secrets

## v0.3 — authorized game launching
- [ ] Launch only explicitly approved installed titles
- [ ] Show game state and errors; prevent arbitrary command execution

## v0.4 — gameplay streaming proof of concept
- [ ] Evaluate browser-compatible open-source streaming host/client options and licensing
- [ ] Establish protected signaling, WebRTC video/audio and latency measurements
- [ ] Deliver keyboard/mouse input with deliberate focus and explicit exit controls

## v0.5 / v1.0 — polish and optional remote access
- [ ] Controller input, touch UX and bitrate/quality settings
- [ ] Network troubleshooting, authentication review and session management
- [ ] Test remote access without directly exposing an unprotected host port
