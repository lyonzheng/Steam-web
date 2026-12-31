# Steam Web Host — v0.2 preview

The host is a visible Windows desktop application, not an HTTP server. It makes outbound HTTPS requests to the configured presence service. There are no batch files, inbound network ports, game launch endpoints, remote inputs or streaming in this version.

## Configuration and normal use

1. The project owner must configure the authorized backend using [backend setup](../backend/README.md). This is a one-time project setup.
2. Download the Windows artifact from the [Build Windows host workflow](https://github.com/lyonzheng/Steam-web/actions/workflows/build-host.yml) once a build succeeds. Use SteamWebHost-Setup.exe to install the app, or extract SteamWebHost.exe and cloud-config.json together to use the portable version. The included cloud-config.json must match the public site's configuration.
3. Open Steam Web Host from the Start menu (or open the portable executable), enter your account email/password, and explicitly authorize sharing this PC's status. Only start it on a computer you are permitted to use.
4. On your phone or computer, open https://lyonzheng.github.io/Steam-web/ and sign in to the same authorized account. The site can show your PC's basic online state, CPU/RAM usage and Steam availability. It does not control the computer.
5. Stop sharing or close the app at any time. When a host stops responding, its status becomes offline after 60 seconds.

The setup includes an unchecked optional Windows sign-in startup task, only for an approved device. Selecting it opens the **visible** host window at your next Windows sign-in; it does not sign in to the account or share status automatically. Turn it off in Windows Startup Apps or rerun setup without the startup option; uninstall removes the shortcut. Both passwords and session tokens remain memory-only. Opening the app still requires fresh sign-in and explicit sharing consent. Installer compilation and real-device install/uninstall verification are tracked in the TODO list. A separate per-device approval design and actual cross-device verification are still pending.

The unsigned development executable and installer have no publisher signature. Use only builds obtained from the project's own repository, and respect Windows/device-owner security policies.

## Development

From the repository root, a developer can run the following in a terminal (not needed for packaged users):

```
python -m pip install -r host/requirements.txt
python host/main.py
python -m unittest discover -s host/tests -v
node tests/connector.test.js
```

The build workflow tests the browser with a mocked backend, packages the Windows UI with Python dependencies included, runs an offline frozen-app check, and compiles the installer. The normal user workflow is running setup or the portable .exe, not Python or a startup script.
