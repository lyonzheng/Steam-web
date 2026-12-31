# Steam Web Stream

A planned self-hosted game streaming portal for games installed on your own Windows PC, with a static browser frontend suitable for GitHub Pages.

> **Status: v0.2 cross-device presence preview.** The library is still sample data. The Windows host and public website support account-scoped status once an authorized backend is configured. The portable Windows package, installer and mocked browser smoke tests have passed in CI. GitHub Pages serves the Supabase configuration. The Windows build with that configuration passed unit tests, mocked browser tests, the packaged-app smoke test, and installer compilation ([run 53036924322](https://github.com/lyonzheng/Steam-web/actions/runs/53036924322)). Real-device execution, cross-device discovery, and two-account isolation testing are pending. No game launching or streaming.

## Architecture

```
Browser (GitHub Pages: HTML/CSS/JS)
    ↕ authenticated HTTPS read-only presence
Account-scoped Supabase presence service
    ↕ authenticated outbound HTTPS
Visible Windows host desktop application
    ↕ Steam availability and CPU/RAM status
```

The frontend can be hosted statically, but live streaming requires an always-on PC-side component and a compatible video/audio streaming system. The Steam Web API is **not** a browser game streaming API. Do not put Steam API keys, private tokens or session credentials in GitHub Pages source.

## Getting started (static demo)

1. Clone the repository.
2. Open `index.html` in a browser, or serve it locally (`python -m http.server 8000`).
3. The UI includes eight sample titles, cover art with fallback, search, genre and status filters, sorting, grid/list views, details and locally saved favorites. Installation and playtime are fictional demo values. Play remains disabled. See [backend setup](backend/README.md) and [Windows host](host/README.md) for cross-device status; no localhost dashboard or batch files are required. The optional installer startup setting opens a visible window and never authorizes sharing by itself.
4. To publish via GitHub Pages, enable **Settings → Pages → Deploy from a branch → main / (root)**.

## Project layout

- `index.html` — static game-library interface.
- `css/style.css` — responsive design.
- `js/app.js` — demo library data and UI rendering.
- `host/README.md` — Windows host application and packaging instructions.
- `backend/schema.sql` — authenticated presence schema and row-level security.
- `cloud-config.json` — public Supabase URL and publishable key.
- `docs/ROADMAP.md` — staged plan and acceptance criteria.
- `docs/SECURITY.md` — authentication and network safeguards.
- `.gitignore` — excludes secrets and host artifacts.

## Proposed milestones

1. **v0.1** Static responsive library, sample data, no unsafe remote controls.
2. **v0.2** Standalone visible Windows host, authenticated cross-device read-only presence and optional approved startup.
3. **v0.3** Steam library synchronization and explicit game launch with local host authorization.
4. **v0.4** Evaluate and integrate a maintained WebRTC-compatible video/audio streaming host and browser client.
5. **v0.5** Keyboard, mouse and controller support.
6. **v0.6** Mobile interface and touch controls.
7. **v0.7** Resolution, FPS and bitrate settings.
8. **v1.0** Secure optional access from outside the LAN, with strong auth and tested transport protections.

## Important limitations

- Steam's APIs cannot automatically stream owned games to a web page.
- Game availability depends on installation, license conditions and host status.
- Games protected by anti-cheat, DRM or special launchers may not support remote sessions.
- WebRTC on remote networks may require STUN/TURN infrastructure, which could incur costs.
- Never expose unrestricted Windows commands or an unauthenticated host endpoint to the internet.

## License

No license has been chosen yet. All rights reserved until one is explicitly added.
