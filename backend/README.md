# Owner configuration

The preview uses an authorized Supabase project for account-scoped host presence. It does not require any server running on the gaming PC other than the visible desktop host, and does not listen on a local or public port. No video, input, game launches, Steam credentials, PC IP addresses or computer file paths are sent.

The public site and PC host must use the same project. The repository initially has empty cloud-config.json fields, so hosting is unavailable until configured.

## One-time setup by the authorized project owner

1. In an authorized Supabase project, review backend/schema.sql and apply it through the SQL editor. It creates a dedicated host-presence table, turns on row-level security, restricts every operation to the signed-in owner, and disables anonymous table privileges.
2. Enable email/password authentication, create/confirm the intended authorized account using the provider dashboard, and disable public sign-ups if this project is personal. Use a dedicated password, not a Steam or Windows password.
3. Set the project URL and its **publishable** key in the root cloud-config.json. These two values are public configuration. Never use an elevated secret or service-role key. The root website and the Windows download must use identical configuration. Do not commit any account credentials.
4. Commit the config and deploy GitHub Pages. Build the host with the GitHub Actions workflow and download the Windows artifact and run its installer or portable app. No paid service is required by the design, but provider quotas and billing terms should be reviewed by the account owner.
5. Sign in to the host, explicitly enable sharing, then sign in on the public site from the second device.

Official docs: [API keys](https://supabase.com/docs/guides/getting-started/api-keys), [row-level security](https://supabase.com/docs/guides/database/postgres/row-level-security), [password authentication](https://supabase.com/docs/guides/auth/passwords).

## Required verification before marking v0.2 complete

- Apply schema in a test project. Verify anonymous requests cannot read or write host rows and that two separate accounts cannot see or change each other's rows.
- Run the packaged Windows executable; confirm statuses are accurate, and verify explicit sharing consent.
- Open the HTTPS GitHub Pages site from Windows and an iPhone using an authorized account. Verify discovery and expiration.
- Stop sharing, close the host, and simulate network loss. No status should remain online beyond the 60-second freshness window.
- Verify that sign-out does not keep refreshing sessions and that the host has no listening port.
- Review the provider account, privacy and network requirements; never use this project to bypass device, account or network restrictions.

The host setup does not save account credentials. Optional startup opens the app visibly but does not authorize sharing. This preview uses same-account authentication, not distinct peer device approval. Presence is informational only; the account owner can modify their own presence records. A separate reviewed device authorization and streaming design is required before control endpoints exist.
