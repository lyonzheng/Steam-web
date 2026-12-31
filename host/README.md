# Steam Web Host — v0.2 preview

The host is a visible Windows desktop application, not an HTTP server. It makes outbound HTTPS requests to the configured presence service. There are no batch files, inbound network ports, game launch endpoints, remote inputs or streaming in this version.

## Configuration and normal use

1. The project owner must configure the authorized backend using [backend setup](../backend/README.md). This is a one-time project setup.
2. Download the Windows artifact from the [Build Windows host workflow](https://github.com/lyonzheng/Steam-web/actions/workflows/build-host.yml) once a build succeeds. Extract both files together. The included cloud-config.json must match the public site's configuration.
3. Open SteamWebHost.exe, enter your account email/password, and explicitly authorize sharing this PC's status. Only start it on a computer you are permitted to use.
4. On your phone or computer, open https://lyonzheng.github.io/Steam-web/ and sign in to the same authorized account. The site can show your PC's basic online state, CPU/RAM usage and Steam availability. It does not control the computer.
5. Stop sharing or close the app at any time. When a host stops responding, its status becomes offline after 60 seconds.

The packaged app is portable. A Windows installer, optional visible launch at Windows sign-in, secure saved-session support, per-device approval and actual cross-device verification are pending. The account's password and session tokens are never stored by this preview. The host does not start or share automatically at PC sign-in.

## Development

From the repository root, a developer can run the following in a terminal (not needed for packaged users):

```
python -m pip install -r host/requirements.txt
python host/main.py
python -m unittest discover -s host/tests -v
node tests/connector.test.js
```

The build workflow packages the Windows UI with Python dependencies included. The normal user workflow is opening the .exe, not running Python or a startup script.
