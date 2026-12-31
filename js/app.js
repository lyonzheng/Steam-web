'use strict';
// Placeholder data only. Do not store credentials in client-side JavaScript.
const demoGames = [
  { title: 'Sample Adventure', genre: 'Action · Demo', initial: 'A', start: '#225e90', end: '#183047' },
  { title: 'Sample Racing', genre: 'Racing · Demo', initial: 'R', start: '#8b4127', end: '#3f2033' },
  { title: 'Sample Strategy', genre: 'Strategy · Demo', initial: 'S', start: '#276e5e', end: '#183c48' },
  { title: 'Sample Sandbox', genre: 'Sandbox · Demo', initial: 'B', start: '#5b45a4', end: '#26304b' },
];
const grid = document.querySelector('#games');
const count = document.querySelector('#count');
const input = document.querySelector('#search');
function render(query = '') {
  const items = demoGames.filter(game => game.title.toLowerCase().includes(query.trim().toLowerCase()));
  grid.replaceChildren();
  count.textContent = `${items.length} demo ${items.length === 1 ? 'game' : 'games'}`;
  for (const game of items) {
    const card = document.createElement('article'); card.className = 'game';
    const art = document.createElement('div'); art.className = 'art'; art.textContent = game.initial;
    art.style.setProperty('--a', game.start); art.style.setProperty('--b', game.end); art.setAttribute('aria-hidden', 'true');
    const details = document.createElement('div'); details.className = 'game-details';
    const title = document.createElement('h3'); title.textContent = game.title;
    const sub = document.createElement('div'); sub.className = 'sub'; sub.textContent = game.genre;
    const button = document.createElement('button'); button.type = 'button'; button.disabled = true;
    button.textContent = 'Play — unavailable'; button.title = 'Streaming has not been implemented.';
    details.append(title, sub, button); card.append(art, details); grid.append(card);
  }
  if (items.length === 0) { const empty = document.createElement('p'); empty.textContent = 'No matching demo games.'; grid.append(empty); }
}
input.addEventListener('input', () => render(input.value));
render();
