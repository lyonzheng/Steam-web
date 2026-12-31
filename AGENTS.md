# Steam Web — agent instructions

## Objective
Build a personal self-hosted cloud gaming platform like GeForce NOW, using the owner's Windows gaming PC to run Steam games they own. Keep the public frontend static on GitHub Pages (HTML/CSS/JS); a local background service is required for actual streaming. Target phones, laptops and tablets.

## Architecture and technology
Host: Steam, game execution, GPU encoding, local connector and streaming service. WebRTC carries low-latency video, audio and controls. Keep Steam integration separate from streaming.
Use Steam Web API for owned library where authorized; synchronize covers, descriptions, installed/uninstalled status, playtime, host online/offline status and active sessions; support authorized remote launching. Evaluate Sunshine for host streaming and [Moonlight WebRTC Web](https://github.com/OpenstreamCo/moonlight-webrtc-web) for browser client, PIN pairing and input. It is an early candidate, not a verified drop-in integration; validate compatibility, maintenance and licenses before adoption. Prefer existing streaming protocols over writing a new one. Use Gamepad API for controllers and LocalStorage for non-sensitive preferences.

## Roadmap (authoritative)
- V0.1: Static Steam-style game library.
- V0.2: Standalone visible Windows connector, account-based host discovery from the public website; no batch files or localhost dashboard. Use explicit consent and approved startup only.
- V0.3: Steam library synchronization and launching.
- V0.4: Live video and audio streaming.
- V0.5: Keyboard, mouse and controller support.
- V0.6: Mobile interface and touch controls.
- V0.7: Resolution, FPS and bitrate settings.
- V1.0: Authenticated remote streaming.

## Constraints
LAN first; target $0/month hosting (GitHub Pages, open-source streaming software and local connector; no dedicated cloud server for LAN). Electricity varies; remote relays may cost money. Host must be powered on and games installed to play. Steam has no official general-purpose browser streaming client. Internet streaming needs additional secure networking. Never embed Steam API credentials or pairing secrets in public frontend or repository. Require explicit host authorization, authenticated sessions, encrypted transport and revocable pairing; no unauthenticated remote launch or input. Validate HTTPS, CORS and browser local-network restrictions rather than disabling security. Do not expose host ports publicly by default.

## Agent workflow
Read TODO.md and existing code before changes. Follow phase order unless owner directs otherwise. Keep relative asset paths compatible with GitHub Pages. Clearly distinguish mock features from working integrations. Test each phase and update TODO.md and docs/ROADMAP.md with verified progress; do not mark untested features complete.

## V0.2 revised implementation
Use account-scoped HTTPS presence through an authorized Supabase project. Do not open inbound ports or expose local APIs. Keep cloud configuration empty until the owner configures it, never include elevated keys. Build a visible Windows executable; optional startup must be explicit, revocable and approved by the device owner. There is no remote game/input control in V0.2. Never bypass network, account or device restrictions.
