# Windows host connector — planned

No host binary or service is included in v0.1.

## Responsibilities
- Determine whether the Windows host and local Steam installation are available.
- List locally installed games from an explicitly authorized installation.
- Expose tightly scoped, authenticated status and launch controls.
- Integrate with a tested streaming host; avoid custom codec or low-level capture implementations unless required.
- Handle one-time pairing, session expiry, explicit disconnect and revocation.

## Non-goals
- Collect Steam passwords, cookies or API secrets in a public frontend.
- Bypass Steam DRM, licensing or anti-cheat restrictions.
- Provide arbitrary shell commands or unauthenticated access to Windows.

## Future interface sketch (NOT IMPLEMENTED)

`GET /api/status` → `{ "connected": true, "streaming": false }`

`GET /api/games` → `{ "games": [{ "id": "local-id", "name": "Installed title", "installed": true }] }`

`POST /api/games/{id}/launch` → requires authenticated and authorized session, explicit user intent and CSRF/origin protections.

Endpoints, URL schemes, pairing and identity will be finalized after the streaming transport evaluation. **Do not expose this sketch as an open HTTP service.**
