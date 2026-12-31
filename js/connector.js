'use strict';
const HOST_TIMEOUT_MS = 60000;
function validCloudConfig(config) {
  return config && /^https:\/\/[a-z0-9]+\.supabase\.co$/.test(config.url) &&
    /^sb_publishable_[A-Za-z0-9_-]+$/.test(config.publishableKey);
}
function isHostOnline(host, now = Date.now()) {
  const seen = Date.parse(host.last_seen);
  const age = now - seen;
  return host.sharing === true && Number.isFinite(seen) && age >= -10000 && age < HOST_TIMEOUT_MS;
}
if (typeof module !== 'undefined') module.exports = { validCloudConfig, isHostOnline };
if (typeof document !== 'undefined') (async () => {
  const el = id => document.getElementById(id);
  const info = el('host-info'), form = el('host-login'), controls = el('host-controls');
  const list = el('host-list'), status = document.querySelector('.status');
  const signIn = el('connect-host'), signOut = el('disconnect-host');
  let config, session = null, refreshAt = 0, timer = null, busy = false, generation = 0;
  function clearSession(message) {
    generation++;
    session = null;
    clearTimeout(timer);
    status.textContent = '● Host disconnected';
    list.replaceChildren();
    controls.hidden = true;
    form.hidden = !validCloudConfig(config);
    info.textContent = message;
  }
  async function request(path, { method = 'GET', body, access } = {}) {
    const headers = { apikey: config.publishableKey };
    if (access) headers.Authorization = 'Bearer ' + access;
    if (body !== undefined) headers['Content-Type'] = 'application/json';
    const response = await fetch(config.url + path, {
      method, headers, body: body === undefined ? undefined : JSON.stringify(body),
      cache: 'no-store', credentials: 'omit', redirect: 'error',
      signal: AbortSignal.timeout(10000)
    });
    if (!response.ok) {
      const error = new Error('Service request failed (' + response.status + ').');
      error.status = response.status;
      throw error;
    }
    return response.status === 204 ? null : response.json();
  }
  function acceptSession(data) {
    if (!data || !data.access_token || !data.refresh_token || !Number.isFinite(Number(data.expires_in)))
      throw new Error('Invalid session response.');
    session = data;
    refreshAt = Date.now() + Number(data.expires_in) * 1000 - 60000;
  }
  function renderHosts(hosts) {
    list.replaceChildren();
    let online = 0;
    for (const host of hosts) {
      const available = isHostOnline(host);
      if (available) online++;
      const card = document.createElement('article');
      card.className = 'host-card';
      const title = document.createElement('h3');
      title.textContent = host.label;
      const line = document.createElement('p');
      line.textContent = available ? 'Online · Status sharing enabled' : 'Offline or sharing stopped';
      if (available) line.className = 'host-online';
      card.append(title, line);
      if (available) {
        const hardware = document.createElement('p');
        hardware.textContent = 'CPU ' + host.cpu_percent + '% · RAM ' + host.ram_percent + '%';
        const steam = document.createElement('p');
        steam.textContent = 'Steam: ' + (host.steam_running ? 'running' : host.steam_installed ? 'installed' : 'not detected');
        card.append(hardware, steam);
      }
      list.append(card);
    }
    status.textContent = online ? '● ' + online + ' PC' + (online === 1 ? '' : 's') + ' online' : '● No PC online';
    info.textContent = hosts.length ? 'Devices registered to this account.' : 'No registered PCs. Open Steam Web Host on your PC and enable status sharing.';
  }
  async function poll(activeGeneration) {
    if (!session || activeGeneration !== generation) return;
    try {
      if (Date.now() >= refreshAt) {
        const data = await request('/auth/v1/token?grant_type=refresh_token', {
          method: 'POST', body: { refresh_token: session.refresh_token }
        });
        if (activeGeneration !== generation) return;
        acceptSession(data);
      }
      const hosts = await request('/rest/v1/steam_web_hosts?select=host_id,label,sharing,steam_installed,steam_running,cpu_percent,ram_percent,last_seen&order=last_seen.desc', { access: session.access_token });
      if (activeGeneration !== generation) return;
      if (!Array.isArray(hosts)) throw new Error('Invalid status response.');
      renderHosts(hosts);
    } catch (error) {
      if (activeGeneration !== generation) return;
      if (error.status === 401 || error.status === 400) {
        clearSession('Session expired. Please sign in again.');
        return;
      }
      list.replaceChildren();
      status.textContent = '● Status unavailable';
      info.textContent = 'Cannot verify host status right now. Retrying…';
    }
    if (activeGeneration === generation) timer = setTimeout(() => poll(activeGeneration), 15000);
  }
  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (busy || !validCloudConfig(config)) return;
    busy = true;
    signIn.disabled = true;
    const email = el('account-email').value.trim();
    const password = el('account-password').value;
    el('account-password').value = '';
    info.textContent = 'Signing in…';
    try {
      acceptSession(await request('/auth/v1/token?grant_type=password', { method: 'POST', body: { email, password } }));
      form.hidden = true;
      controls.hidden = false;
      await poll(++generation);
    } catch {
      clearSession('Sign-in failed. Check your account or service setup.');
    } finally {
      busy = false;
      signIn.disabled = false;
    }
  });
  signOut.addEventListener('click', async () => {
    const access = session?.access_token;
    clearSession('Signed out.');
    if (access) {
      try { await request('/auth/v1/logout?scope=local', { method: 'POST', access }); }
      catch { info.textContent = 'Signed out locally. Server sign-out could not be confirmed.'; }
    }
  });
  try {
    const response = await fetch('cloud-config.json', { cache: 'no-store' });
    if (!response.ok) throw new Error('Missing configuration');
    config = await response.json();
    if (!validCloudConfig(config)) throw new Error('Invalid configuration');
    form.hidden = false;
    info.textContent = 'Sign in with the authorized account used by your PC host.';
  } catch {
    info.textContent = 'Cloud connection is not configured yet. See the repository setup documentation.';
  }
})();
