'use strict';
const games=[
[620,'Portal 2','Puzzle',true,18,'Solve physics puzzles in a science-fiction laboratory.'],
[413150,'Stardew Valley','Simulation',true,42,'Build a farm and explore a small rural community.'],
[105600,'Terraria','Sandbox',true,25,'Explore, craft and build in a 2D world.'],
[367520,'Hollow Knight','Adventure',false,0,'Explore a vast underground kingdom.'],
[1293830,'Forza Horizon 4','Racing',false,0,'Explore an open-world driving festival.'],
[427520,'Factorio','Strategy',true,12,'Design and automate a growing factory.'],
[294100,'RimWorld','Strategy',false,0,'Manage a colony and its resources.'],
[255710,'Cities: Skylines','Simulation',true,8,'Plan and manage a growing city.']
].map(([id,title,genre,installed,hours,description])=>({id,title,genre,installed,hours,description}));
const $=id=>document.getElementById(id);
let favorites=new Set(),filter='all',list=false;
try{const saved=JSON.parse(localStorage.getItem('steam-web-favorites')||'[]');if(Array.isArray(saved))favorites=new Set(saved);}catch{}
function save(){try{localStorage.setItem('steam-web-favorites',JSON.stringify([...favorites]));}catch{}}
function el(tag,cls,text){const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;}
function art(g){const a=el('div','art',g.title);const img=el('img');img.alt='';img.loading='lazy';img.src='https://cdn.cloudflare.steamstatic.com/steam/apps/'+g.id+'/library_600x900.jpg';img.addEventListener('error',()=>img.remove());a.append(img);return a;}
function button(text,fn){const b=el('button','',text);b.type='button';b.addEventListener('click',fn);return b;}
function detail(g){const d=$('detail-content');const title=el('h2','',g.title);title.id='detail-title';const play=el('button','','Play unavailable · streaming not implemented');play.disabled=true;d.replaceChildren(art(g),title,el('p','meta',g.genre+' · Sample entry'),el('p','',g.description),el('p','meta',(g.installed?'Installed':'Not installed')+' · '+g.hours+' hours (demo)'),play);$('detail').showModal();}
function selectGames(query,genre,mode,sort){return games.filter(g=>g.title.toLowerCase().includes(query.trim().toLowerCase())&&(!genre||g.genre===genre)&&(mode==='all'||mode==='favorite'&&favorites.has(g.id)||mode==='installed'&&g.installed||mode==='uninstalled'&&!g.installed)).sort((a,b)=>sort==='hours'?b.hours-a.hours||a.title.localeCompare(b.title):sort==='reverse'?b.title.localeCompare(a.title):a.title.localeCompare(b.title));}
function render(){const items=selectGames($('search').value,$('genre').value,filter,$('sort').value);$('count').textContent=items.length+' / '+games.length+' demo games';const grid=$('games');grid.classList.toggle('list',list);grid.replaceChildren();for(const g of items){const card=el('article','game'),info=el('div','info'),actions=el('div','actions');const fav=button(favorites.has(g.id)?'★':'☆',()=>{favorites.has(g.id)?favorites.delete(g.id):favorites.add(g.id);save();render();});fav.setAttribute('aria-label','Favorite '+g.title);fav.setAttribute('aria-pressed',String(favorites.has(g.id)));actions.append(button('Details',()=>detail(g)),fav);info.append(el('h3','',g.title),el('p','meta',g.genre+' · '+(g.installed?'Installed':'Not installed')+' (demo)'),actions);card.append(art(g),info);grid.append(card);}if(!items.length)grid.append(el('p','','No matching games.'));}
for(const genre of [...new Set(games.map(g=>g.genre))].sort()){const o=el('option','',genre);o.value=genre;$('genre').append(o);}
for(const b of document.querySelectorAll('[data-filter]'))b.addEventListener('click',()=>{filter=b.dataset.filter;for(const other of document.querySelectorAll('[data-filter]'))other.setAttribute('aria-pressed',String(other===b));render();});
$('search').addEventListener('input',render);$('genre').addEventListener('change',render);$('sort').addEventListener('change',render);$('view').addEventListener('click',()=>{list=!list;$('view').textContent=list?'Grid view':'List view';$('view').setAttribute('aria-pressed',String(list));render();});$('close').addEventListener('click',()=>$('detail').close());render();
// Update the footer using the visitor's calendar year.
(() => { const refresh = () => document.querySelectorAll('[data-copyright-year]').forEach(el => { el.textContent = String(new Date().getFullYear()); }); refresh(); window.addEventListener('focus', refresh); setInterval(refresh, 60000); })();
