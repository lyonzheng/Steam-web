# Steam Web Stream

A planned self-hosted game streaming portal for games installed on your own Windows PC, with a static browser frontend suitable for GitHub Pages.

> **Status: v0.1 static library implemented; browser verification pending.** The current site is a static demo. It does not log into Steam, discover games, launch games, or stream gameplay.

## Architecture

```
Browser (GitHub Pages: HTML/CSS/JS)
    ↕ authenticated HTTPS signalling/control (future)
Windows host connector (runs on your gaming PC)
    ↕ local Steam installation / game launch
Steam client + installed games
    ↕ video/audio stream (future WebRTC integration)
Browser playback + keyboard/controller input
```

The frontend can be hosted statically, but live streaming requires an always-on PC-side component and a compatible video/audio streaming system. The Steam Web API is **not** a browser game streaming API. Do not put Steam API keys, private tokens or session credentials in GitHub Pages source.

## Getting started (static demo)

1. Clone the repository.
2. Open `index.html` in a browser, or serve it locally (`python -m http.server 8000`).
3. The UI includes eight sample titles, cover art with fallback, search, genre and status filters, sorting, grid/list views, details and locally saved favorites. Installation and playtime are fictional demo values. The **Connect host** and **Play** controls are intentionally disabled until a secure backend exists.
4. To publish via GitHub Pages, enable **Settings → Pages → Deploy from a branch → main / (root)**.

## Project layout

- `index.html` — static game-library interface.
- `css/style.css` — responsive design.
- `js/app.js` — demo library data and UI rendering.
- `host/README.md` — Windows connector design notes (no executable host code yet).
- `docs/ROADMAP.md` — staged plan and acceptance criteria.
- `docs/SECURITY.md` — authentication and network safeguards.
- `.gitignore` — excludes secrets and host artifacts.

## Proposed milestones

1. **v0.1** Static responsive library, sample data, no unsafe remote controls.
2. **v0.2** Local Windows connector with authenticated read-only status and installed-game discovery.
3. **v0.3** Explicit game launch with local host authorization.
4. **v0.4** Evaluate and integrate a maintained WebRTC-compatible streaming host and browser client (latency, codecs, audio, input).
5. **v0.5** Controller support, adaptive controls and network/session diagnostics.
6. **v1.0** Secure optional access from outside the LAN, with strong auth and tested transport protections.

## Important limitations

- Steam's APIs cannot automatically stream owned games to a web page.
- Game availability depends on installation, license conditions and host status.
- Games protected by anti-cheat, DRM or special launchers may not support remote sessions.
- WebRTC on remote networks may require STUN/TURN infrastructure, which could incur costs.
- Never expose unrestricted Windows commands or an unauthenticated host endpoint to the internet.

## License

No license has been chosen yet. All rights reserved until one is explicitly added.
