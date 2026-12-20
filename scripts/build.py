#!/usr/bin/env python3
"""Genera il sito statico dell'hub dai file content/works/*.json."""
import html
import shutil
import json
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
WORKS_DIR = ROOT / "content" / "works"
SITE = ROOT / "site"

LABELS = {
    "it": {
        "title": "The Agentic Observatory",
        "sub": "Capisci un paper in trenta secondi. <strong>Migrazione legacy, software factory agentiche e ingegneria del software con AI, spiegati in parole semplici</strong>: che cosa fa ogni lavoro, perché è importante e dove leggerlo. Clicca solo se ti serve.",
        "search": "Cerca titolo, tema, autore, parola chiave",
        "all_themes": "Tutti i temi", "all_types": "Tutti i tipi",
        "fav": "Solo preferenze nel browser", "fav_card": "Salva preferenza nel browser", "fav_hint": "Seleziona prima i tuoi preferiti", "density_hint": "Visione mosaico disponibile su tablet o monitor", "why": "Perché è importante",
        "source": "Sorgente", "copy": "Copia link sorgente", "copied": "Link copiato", "featured": "In evidenza", "new": "Nuovo",
        "density": "Densità", "propose": "Proponi un lavoro",
        "foot": "Descrizioni originali dell’osservatorio. Ogni scheda rimanda alla sorgente.", "updated": "Aggiornamento",
        "contribute_title": "Proponi un lavoro con una pull request",
        "contribute": "Hai un paper, una ricerca o un caso aziendale da aggiungere? Apri una pull request sul repository GitHub: copia il modello in content/works/_template.json, crea un file JSON per il lavoro con descrizione e perché è importante in italiano e inglese, link alla sorgente e data. I controlli automatici verificano campi, duplicati e link. Dopo la revisione e il merge, la scheda compare qui. Se preferisci, apri una issue con il modulo Proponi un lavoro.",
        "privacy": "Niente cookie, niente tracciamento, nessun dato personale raccolto o conservato. Tema, lingua e cuori restano solo nel tuo browser.",
        "locale": "Lingua", "blog": "Blog dell’Autore", "podcast": "Ascolta il podcast", "theme": "Tema", "prev": "Precedente", "next": "Successiva", "page": "Pagina",
        "themes": {"migrazione-legacy": "Migrazione legacy", "software-factory": "Software factory", "ingegneria-ai": "Ingegneria AI"},
        "types": {"paper": "Paper", "ricerca": "Ricerca", "caso-aziendale": "Caso aziendale", "post-tecnico": "Post tecnico", "studio-indipendente": "Studio indipendente", "libro": "Libro"},
    },
    "en": {
        "title": "The Agentic Observatory",
        "sub": "Understand a paper in thirty seconds. <strong>Legacy migration, agentic software factories and AI software engineering, explained in plain words</strong>: what each work does, why it matters, and where to read it. Click only if it is useful to you.",
        "search": "Search title, theme, author, keyword",
        "all_themes": "All themes", "all_types": "All types",
        "fav": "Your browser preferences only", "fav_card": "Save preference in your browser", "fav_hint": "Select your favourites first", "density_hint": "Mosaic view available on tablet or monitor", "why": "Why it matters",
        "source": "Source", "copy": "Copy source link", "copied": "Link copied", "featured": "Featured", "new": "New",
        "density": "Density", "propose": "Propose a work",
        "foot": "Original observatory descriptions. Every card links to its source.", "updated": "Updated",
        "contribute_title": "Propose a work with a pull request",
        "contribute": "Do you have a paper, research work or company case to add? Open a pull request on the GitHub repository: copy the template in content/works/_template.json, create one JSON file for the work with description and why it matters in Italian and English, source link and date. Automated checks verify fields, duplicates and links. After review and merge, the card appears here. If you prefer, open an issue with the Propose a work form.",
        "privacy": "No cookies, no tracking, no personal data collected or stored. Theme, language and hearts stay only in your browser.",
        "locale": "Language", "blog": "Author blog", "podcast": "Listen to the podcast", "theme": "Theme", "prev": "Previous", "next": "Next", "page": "Page",
        "themes": {"migrazione-legacy": "Legacy migration", "software-factory": "Software factory", "ingegneria-ai": "AI engineering"},
        "types": {"paper": "Paper", "ricerca": "Research", "caso-aziendale": "Company case", "post-tecnico": "Technical post", "studio-indipendente": "Independent study", "libro": "Book"},
    },
}

CSS = """
:root{--bg:#f7f6f2;--surface:#fff;--surface2:#f1eee6;--text:#171713;--muted:#62605a;--line:#e3ded2;--legacy:#8a5a2b;--factory:#2f5d4c;--eng:#49496e;--accent:#171713;--on-accent:#fff;--shadow:0 10px 30px rgba(30,28,20,.08)}
html[data-theme="dark"]{--bg:#141412;--surface:#1e1e1b;--surface2:#292822;--text:#f2f0e9;--muted:#b8b4a8;--line:#38362f;--legacy:#d9a05b;--factory:#7fc7a8;--eng:#a9a9d6;--accent:#f2f0e9;--on-accent:#171713;--shadow:0 10px 30px rgba(0,0,0,.35)}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;background:var(--bg);color:var(--text)}
a{color:inherit}.wrap{max-width:1220px;margin:auto;padding:0 22px;position:relative;z-index:1}.parallax{position:fixed;inset:-18% -10% auto auto;width:min(72vw,820px);aspect-ratio:1;background:url(logo-tao.svg?v=__RELEASE__) center/contain no-repeat;opacity:.02;pointer-events:none;z-index:0;will-change:transform}html[data-theme="dark"] .parallax{opacity:.03;filter:invert(1)}@media(prefers-reduced-motion:reduce){.parallax{transform:none!important}}
header{padding:44px 0 18px}.brand{display:flex;gap:22px;align-items:center}.podcast-pill{margin-left:auto;align-self:flex-start;display:inline-flex;align-items:center;gap:9px;padding:11px 17px;border:1px solid var(--line);border-radius:999px;background:var(--surface);text-decoration:none;font-weight:750;font-size:15px;box-shadow:var(--shadow);white-space:nowrap;transition:transform .18s ease,border-color .18s ease}.podcast-pill:hover{transform:translateY(-2px);border-color:var(--accent)}.podcast-pill svg{width:23px;height:23px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;flex:0 0 auto}.podcast-pill .waves{stroke:#d92d20}.logo{width:112px;height:112px;border-radius:50%;object-fit:cover;flex:0 0 auto}@media(max-width:760px){header{padding:28px 0 16px}.brand{display:grid;grid-template-columns:auto minmax(0,1fr);grid-template-rows:auto auto;column-gap:14px;row-gap:18px;align-items:center}.logo{grid-column:1;grid-row:1;width:68px;height:68px;justify-self:start}.podcast-pill{grid-column:2;grid-row:1;justify-self:end;margin:0;padding:10px 14px;font-size:14px}.brand-text{grid-column:1/-1;grid-row:2;min-width:0}}@media(max-width:380px){.wrap{padding:0 16px}.logo{width:60px;height:60px}.podcast-pill{gap:7px;padding:9px 12px;font-size:13px}.podcast-pill svg{width:20px;height:20px}}.kicker{text-transform:uppercase;letter-spacing:.14em;font-size:12px;color:var(--muted);font-weight:700}
h1{font-size:clamp(34px,5vw,58px);line-height:1.02;letter-spacing:-.035em;margin:10px 0 14px;max-width:900px}
.sub{font-size:19px;line-height:1.55;color:var(--muted);max-width:820px;margin:0}.sitelinks{display:flex;gap:8px;flex-wrap:wrap;margin:16px 0 0}.sitelinks a{padding:9px 14px;border:1px solid var(--line);border-radius:999px;text-decoration:none;background:var(--surface);font-weight:700;font-size:14px}.sitelinks a:hover{border-color:var(--accent)}
.toolbar{position:sticky;top:0;z-index:10;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(14px);border-block:1px solid var(--line);padding:14px 0}
.controls{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
input,select,button{font:inherit;padding:11px 13px;border:1px solid var(--line);border-radius:999px;background:var(--surface);color:var(--text)}
input{flex:1;min-width:230px}
select{appearance:none;-webkit-appearance:none;padding-right:42px;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23777777' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 9l6 6 6-6'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 17px center;background-size:14px}
html[data-theme="dark"] select{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23aaaaaa' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 9l6 6 6-6'/%3E%3C/svg%3E")}button{cursor:pointer}button.on{background:var(--accent);color:var(--on-accent)}button:disabled{opacity:.38;cursor:default}#fav{width:46px;height:46px;padding:0;display:grid;place-items:center}#fav .icon{width:20px;height:20px;vertical-align:0}#density{width:46px;height:46px;padding:0;display:grid;place-items:center}#density .icon{width:18px;height:18px;vertical-align:0}.control-wrap{display:inline-grid}#theme-toggle{width:46px;height:46px;padding:0;display:grid;place-items:center}#theme-toggle .icon{width:19px;height:19px;vertical-align:0}
.lang{margin-left:auto;display:flex;gap:6px}.lang a{padding:11px 14px;border:1px solid var(--line);border-radius:999px;text-decoration:none;background:var(--surface)}
.lang a.on{background:var(--accent);color:var(--on-accent)}
.grid{display:grid;grid-template-columns:repeat(12,1fr);gap:18px;padding:26px 0 46px}
body.compact .grid{gap:12px}
.card{grid-column:span 4}
body.compact .card{grid-column:span 3}
@media(max-width:980px){.card{grid-column:span 6}body.compact .card{grid-column:span 4}}
.card{background:var(--surface);border:1px solid var(--line);border-radius:22px;padding:21px;display:flex;flex-direction:column;gap:11px;box-shadow:var(--shadow);transition:transform .18s ease,border-color .18s ease}
.card:hover{transform:translateY(-3px)}
.meta{display:flex;gap:7px;flex-wrap:wrap;font-size:11px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);font-weight:700}
.tag{border:1px solid var(--line);border-radius:999px;padding:4px 8px}
.theme-migrazione-legacy{color:var(--legacy)}.theme-software-factory{color:var(--factory)}.theme-ingegneria-ai{color:var(--eng)}
.badge{background:var(--accent);color:var(--on-accent);border-radius:999px;padding:4px 8px}.badge.new{background:#d92d20;color:#fff}
.card h2{font-size:21px;line-height:1.28;letter-spacing:-.015em;margin:0}
.card h2 a{text-decoration:none}.card h2 a:hover{text-decoration:underline;text-underline-offset:3px}.card h2 a:focus-visible{outline:2px solid var(--accent);outline-offset:3px;border-radius:4px}
.authors{color:var(--muted);font-size:14px;line-height:1.45}
.card p{margin:0;line-height:1.58}.sent{border-radius:6px;padding:0 .14em;margin:0 -.14em;-webkit-box-decoration-break:clone;box-decoration-break:clone;transition:background-color .35s ease}@media(hover:hover) and (pointer:fine){.sent:hover{background:rgba(176,132,52,.15)}.card>p .sent:hover,.card .evidence .sent:hover{background:rgba(176,132,52,.12)}html[data-theme="dark"] .sent:hover{background:rgba(232,196,124,.14)}html[data-theme="dark"] .card>p .sent:hover,html[data-theme="dark"] .card .evidence .sent:hover{background:rgba(232,196,124,.12)}}@media(prefers-reduced-motion:reduce){.sent{transition:none}}
.why{background:var(--surface2);border-radius:16px;padding:14px}.why b{display:block;margin-bottom:4px}
.evidence,.limits{font-size:13px;color:var(--muted);line-height:1.5}
.row{margin-top:auto;display:flex;justify-content:space-between;align-items:center;gap:12px;padding-top:4px}
.source{font-weight:750;text-decoration:none}.source:hover{text-decoration:underline}.sourcewrap{display:inline-flex;align-items:center;gap:8px}.copy{width:36px;height:36px;border-radius:999px;padding:0;display:grid;place-items:center;color:var(--muted)}.copy svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}.copy:hover{color:var(--text)}.copy.copied{color:#1a7f37;border-color:#1a7f37}html[data-theme="dark"] .copy.copied{color:#4cc38a;border-color:#4cc38a}
.heart{width:44px;height:44px;border-radius:999px;padding:0;display:grid;place-items:center;color:var(--muted)}.heart svg{width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:1.8}.heart.loved{color:#d92d20;border-color:#d92d20}.heart.loved svg{fill:#d92d20;stroke:#d92d20}.icon{width:16px;height:16px;vertical-align:-3px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.source .icon{width:14px;height:14px}
footer{border-top:1px solid var(--line);padding:26px 0 44px;color:var(--muted);line-height:1.6}.contribute{background:var(--surface);border:1px solid var(--line);border-radius:22px;padding:24px;margin:0 0 34px;box-shadow:var(--shadow)}.contribute h2{margin:0 0 10px;font-size:24px}.contribute p{margin:0 0 14px;line-height:1.6;color:var(--muted)}.contribute a{font-weight:750}.footgrid{display:flex;gap:18px;flex-wrap:wrap;justify-content:space-between;align-items:center}.footlang{display:flex;gap:6px;align-items:center}.footlang a{padding:8px 12px;border:1px solid var(--line);border-radius:999px;text-decoration:none;background:var(--surface)}.footlang a.on{background:var(--accent);color:var(--on-accent)}
.page-indicator{display:none;text-align:center;padding:22px 0 0}.page-indicator span{display:inline-block;padding:8px 18px;border:1px solid var(--line);border-radius:999px;background:var(--surface);font-weight:750;letter-spacing:.02em;box-shadow:var(--shadow)}.empty{grid-column:1/-1;text-align:center;color:var(--muted);padding:50px 0}.pager{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;align-items:center;padding:0 0 36px}.pager button{min-width:44px}.pager button.num{border-style:dotted;border-width:2px}.pager button.on{background:var(--accent);color:var(--on-accent)}.pager button:disabled{opacity:.45;cursor:default}
@media(max-width:640px){.wrap{padding:0 16px}header{padding-top:30px}.card,body.compact .card{grid-column:span 12}.lang{margin-left:0}input{min-width:100%}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

JS = r"""
const root=document.documentElement;
root.dataset.theme=localStorage.getItem('tao-theme')||'light';
const themeBtn=document.getElementById('theme-toggle');
const sun='<svg class="icon" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
const moon='<svg class="icon" viewBox="0 0 24 24"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
function paintTheme(){themeBtn.innerHTML=(root.dataset.theme==='dark'?sun:moon);themeBtn.classList.toggle('on',root.dataset.theme==='dark');themeBtn.setAttribute('aria-pressed',root.dataset.theme==='dark'?'true':'false');}
themeBtn.onclick=()=>{root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';localStorage.setItem('tao-theme',root.dataset.theme);paintTheme();};
paintTheme();
document.querySelectorAll('[data-lang-link]').forEach(a=>a.addEventListener('click',()=>localStorage.setItem('tao-lang',a.dataset.langLink)));
localStorage.setItem('tao-lang',document.documentElement.lang);
const loved=new Set(JSON.parse(localStorage.getItem('tao-loved')||localStorage.getItem('hub-loved')||'[]'));
let favOnly=false,page=1,works=[];const perPage=12;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function filtered(){
 const q=document.getElementById('q').value.trim().toLowerCase();
 const theme=document.getElementById('theme').value;
 const type=document.getElementById('type').value;
 // Ricerca e filtri su tutta la collezione caricata, mai solo sulla pagina.
 return works.filter(w=>(!q||q.split(/\s+/).every(t=>w.search.includes(t)))&&(theme==='all'||w.themes.includes(theme))&&(type==='all'||w.type===type)&&(!favOnly||loved.has(w.id)));
}
function sentences(text){
 // Ogni frase diventa un tratto evidenziabile al passaggio del
 // puntatore, per seguire la riga che si sta leggendo. La
 // segmentazione del browser rispetta decimali e abbreviazioni.
 // Caso eccezionale .NET e .net, anche in ASP.NET: il punto prima
 // di NET non chiude la frase, va protetto durante la segmentazione
 // e ripristinato subito dopo.
 const safe=text.replace(/\.(?=NET\b)/gi,'\uE000');
 let parts;
 try{parts=[...new Intl.Segmenter(document.documentElement.lang,{granularity:'sentence'}).segment(safe)].map(x=>x.segment);}
 catch(e){parts=safe.match(/[^.!?…]+(?:[.!?…]+["»”']?|$)/g)||[safe];}
 return parts.map(x=>'<span class="sent">'+esc(x.replace(/\uE000/g,'.'))+'</span>').join('');
}
function cardHtml(w){
 const tags=w.theme_labels.map((label,i)=>'<span class="tag theme-'+esc(w.themes[i])+'">'+esc(label)+'</span>').join('');
 const featured=(w.is_new?'<span class="badge new">'+esc(w.new_label)+'</span>':'')+(w.featured?'<span class="badge">'+esc(w.featured_label)+'</span>':'');
 const limits=w.limits?'<div class="limits">'+sentences(w.limits)+'</div>':'';
 return '<article class="card"><div class="meta">'+tags+'<span class="tag">'+esc(w.type_label)+'</span><span class="tag">'+esc(w.published)+'</span>'+featured+'</div><h2><a href="'+esc(w.source_url)+'" target="_blank" rel="noopener">'+esc(w.title)+'</a></h2><div class="authors">'+esc(w.authors)+'</div><p>'+sentences(w.description)+'</p><div class="why"><b>'+esc(w.why_label)+'</b>'+sentences(w.why)+'</div><div class="evidence">'+sentences(w.evidence)+'</div>'+limits+'<div class="row"><span class="sourcewrap"><a class="source" href="'+esc(w.source_url)+'" target="_blank" rel="noopener">'+esc(w.source_label)+' <svg class="icon" viewBox="0 0 24 24"><path d="M7 17L17 7M9 7h8v8"/></svg></a><button class="copy" data-url="'+esc(w.source_url)+'" data-copy="'+esc(w.copy_label)+'" data-copied="'+esc(w.copied_label)+'" title="'+esc(w.copy_label)+'" aria-label="'+esc(w.copy_label)+'"><svg viewBox="0 0 24 24"><rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/></svg></button></span><button class="heart'+(loved.has(w.id)?' loved':'')+'" data-id="'+esc(w.id)+'" title="'+esc(w.heart_label)+'" aria-label="'+esc(w.heart_label)+'"><svg viewBox="0 0 24 24"><path d="M12 20.7C6.4 17 3 13.6 3 9.9 3 7.2 5 5 7.6 5c1.7 0 3.4.9 4.4 2.4C13 5.9 14.7 5 16.4 5 19 5 21 7.2 21 9.9c0 3.7-3.4 7.1-9 10.8z"/></svg></button></div></article>';
}
function fillLastRow(grid){
 // Matrice sempre piena: le schede dell'ultima riga si allargano e
 // occupano tutte le 12 colonne, senza celle vuote, anche con filtri.
 const cards=[...grid.children];if(!cards.length)return;
 const compact=document.body.classList.contains('compact');
 const cols=innerWidth<=640?1:innerWidth<=980?(compact?3:2):(compact?4:3);
 const rem=cards.length%cols;if(!rem)return;
 const last=cards.slice(-rem);
 const base=Math.floor(12/rem);let extra=12-base*rem;
 last.forEach(c=>{const span=base+(extra-->0?1:0);c.style.gridColumn='span '+span;});
}
function paintControls(){
 // Preferiti solo icona cuore: cliccabile solo se esiste almeno un
 // preferito. Densita cliccabile solo dove la larghezza permette il
 // mosaico a piu colonne, sopra i 640px; sotto resta una colonna e
 // il pulsante non avrebbe effetto.
 const favBtn=document.getElementById('fav');
 if(favOnly&&!loved.size)favOnly=false;
 favBtn.disabled=!loved.size;
 favBtn.classList.toggle('on',favOnly);
 favBtn.setAttribute('aria-pressed',favOnly?'true':'false');
 favBtn.parentElement.title=loved.size?favBtn.dataset.label:favBtn.dataset.hint;
 const densityBtn=document.getElementById('density');
 densityBtn.disabled=innerWidth<=640;
 densityBtn.classList.toggle('on',document.body.classList.contains('compact')&&innerWidth>640);
 densityBtn.setAttribute('aria-pressed',document.body.classList.contains('compact')?'true':'false');
 densityBtn.parentElement.title=innerWidth<=640?densityBtn.dataset.hint:densityBtn.dataset.label;
}
function apply(){
 paintControls();
 const list=filtered();const pages=Math.max(1,Math.ceil(list.length/perPage));if(page>pages)page=pages;
 // Nel DOM entrano solo le schede della pagina corrente: il browser non
 // deve mai disegnare l'intera collezione, anche con migliaia di schede.
 const grid=document.getElementById('grid');
 grid.innerHTML=list.slice((page-1)*perPage,page*perPage).map(cardHtml).join('');
 fillLastRow(grid);
 document.getElementById('empty').style.display=list.length?'none':'block';
 const ind=document.getElementById('page-indicator');
 if(page>1){ind.style.display='block';ind.firstElementChild.textContent=document.getElementById('pager').dataset.page+' '+page;}else{ind.style.display='none';}
 document.querySelectorAll('.copy').forEach(btn=>btn.onclick=async()=>{
 const url=btn.dataset.url;
 try{await navigator.clipboard.writeText(url);}
 catch(e){const t=document.createElement('textarea');t.value=url;document.body.appendChild(t);t.select();document.execCommand('copy');t.remove();}
 const old=btn.innerHTML;btn.classList.add('copied');btn.title=btn.dataset.copied;btn.setAttribute('aria-label',btn.dataset.copied);
 btn.innerHTML='<svg viewBox="0 0 24 24"><path d="M20 6L9 17l-5-5"/></svg>';
 setTimeout(()=>{btn.classList.remove('copied');btn.title=btn.dataset.copy;btn.setAttribute('aria-label',btn.dataset.copy);btn.innerHTML=old;},1600);
});
 document.querySelectorAll('.heart').forEach(btn=>btn.onclick=()=>{const id=btn.dataset.id;loved.has(id)?loved.delete(id):loved.add(id);localStorage.setItem('tao-loved',JSON.stringify([...loved]));apply();});
 const pager=document.getElementById('pager');pager.innerHTML='';
 const mk=(label,go,disabled,on)=>{const b=document.createElement('button');b.innerHTML=label;b.disabled=!!disabled;if(on)b.className='on';b.onclick=()=>{page=go;apply();window.scrollTo({top:0,behavior:'smooth'});};pager.appendChild(b);};
 const chevL='<svg class="icon" viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg>';
 const chevR='<svg class="icon" viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg>';
 const firstI='<svg class="icon" viewBox="0 0 24 24"><path d="M11 5l-7 7 7 7M20 5l-7 7 7 7"/></svg>';
 const lastI='<svg class="icon" viewBox="0 0 24 24"><path d="M4 5l7 7-7 7M13 5l7 7-7 7"/></svg>';
 mk(firstI,1,page===1);pager.lastChild.title=pager.dataset.page+' 1';
 mk(chevL,page-1,page===1);pager.lastChild.title=pager.dataset.prev;
 const lo=Math.max(1,Math.min(page-2,pages-4)),hi=Math.min(pages,lo+4);
 if(lo>1){mk('1',1);pager.lastChild.className='num';const s=document.createElement('span');s.textContent='...';pager.appendChild(s);}
 for(let i=lo;i<=hi;i++){mk(String(i),i,false,i===page);pager.lastChild.classList.add('num');}
 if(hi<pages){const s=document.createElement('span');s.textContent='...';pager.appendChild(s);mk(String(pages),pages);pager.lastChild.className='num';}
 mk(chevR,page+1,page===pages);pager.lastChild.title=pager.dataset.next;
 mk(lastI,pages,page===pages);pager.lastChild.title=pager.dataset.page+' '+pages;
}
let timer;
document.getElementById('q').addEventListener('input',()=>{clearTimeout(timer);timer=setTimeout(()=>{page=1;apply();},120);});
['theme','type'].forEach(id=>document.getElementById(id).addEventListener('input',()=>{page=1;apply();}));
document.getElementById('fav').onclick=()=>{if(!loved.size)return;favOnly=!favOnly;page=1;apply();};
document.getElementById('density').onclick=()=>{if(innerWidth<=640)return;document.body.classList.toggle('compact');apply();};
let resizeTimer;addEventListener('resize',()=>{clearTimeout(resizeTimer);resizeTimer=setTimeout(apply,150);});
document.getElementById('year').textContent=new Date().getFullYear();
if(!matchMedia('(prefers-reduced-motion: reduce)').matches){const px=document.querySelector('.parallax');let ticking=false;addEventListener('scroll',()=>{if(!ticking){ticking=true;requestAnimationFrame(()=>{px.style.transform='translateY('+(scrollY*0.08)+'px)';ticking=false;});}},{passive:true});}
fetch('../assets/data-'+document.documentElement.lang+'.json?v=__RELEASE__').then(r=>r.json()).then(data=>{works=data;apply();}).catch(()=>{document.getElementById('empty').style.display='block';});
"""


def load_works():
    works = []
    for path in sorted(WORKS_DIR.glob("*.json")):
        if path.name.startswith("_"):
            continue
        works.append(json.loads(path.read_text(encoding="utf-8")))
    # Le ultime aggiunte sempre per prime, anche dentro ricerca e filtri,
    # che conservano questo ordine. A parità di inserimento conta la data
    # del lavoro, dalla più recente. L'evidenza resta solo un badge.
    def added_key(w):
        added = str(w.get("added", ""))
        return added if "T" in added else added + "T00:00:00"
    def published_key(w):
        published = str(w["published"])
        return published if len(published) > 4 else published + "-01-01"
    works.sort(key=lambda w: (added_key(w), published_key(w)), reverse=True)
    latest = added_key(works[0]) if works else ""
    for w in works:
        # Nuovo marca solo l'ultimo lotto inserito, con lo stesso added.
        w["is_new"] = added_key(w) == latest
    return works


def card(work, lang):
    L = LABELS[lang]
    themes = " ".join(work["themes"])
    theme_tags = "".join(
        f'<span class="tag theme-{t}">{html.escape(L["themes"].get(t, t))}</span>' for t in work["themes"]
    )
    featured = f'<span class="badge">{L["featured"]}</span>' if work.get("featured_score", 0) >= 80 else ""
    search = html.escape(" ".join([
        work["title"], work.get("authors", ""), work.get("organization", ""),
        work[f"description_{lang}"], work[f"why_{lang}"], " ".join(work.get("tags", [])),
    ]).lower(), quote=True)
    limits = work.get(f"limits_{lang}", "")
    limits_html = f'<div class="limits">{html.escape(limits)}</div>' if limits else ""
    return f"""
<article class="card" data-id="{html.escape(work['id'])}" data-themes="{html.escape(themes)}" data-type="{html.escape(work['type'])}" data-search="{search}">
  <div class="meta">{theme_tags}<span class="tag">{html.escape(L['types'].get(work['type'], work['type']))}</span><span class="tag">{html.escape(work['published'])}</span>{featured}</div>
  <h2><a href="{html.escape(work['source_url'], quote=True)}" target="_blank" rel="noopener">{html.escape(work['title'])}</a></h2>
  <div class="authors">{html.escape(work.get('authors',''))}</div>
  <p>{html.escape(work[f'description_{lang}'])}</p>
  <div class="why"><b>{L['why']}</b>{html.escape(work[f'why_{lang}'])}</div>
  <div class="evidence">{html.escape(work.get(f'evidence_{lang}',''))}</div>
  {limits_html}
  <div class="row"><a class="source" href="{html.escape(work['source_url'], quote=True)}" target="_blank" rel="noopener">{L['source']} ↗</a>
  <button class="heart" data-id="{html.escape(work['id'])}" title="{L['fav_card']}" aria-label="{L['fav_card']}">♥</button></div>
</article>"""


def page(works, lang, release):
    L = LABELS[lang]
    # Data di aggiornamento nel footer: ogni modifica pubblicata la
    # aggiorna, anche una correzione a schede esistenti senza nuovi
    # lotti. La build usa la data di pubblicazione (Europe/Rome),
    # mai anteriore all'ultimo lotto aggiunto.
    today = datetime.now(ZoneInfo("Europe/Rome")).date().isoformat()
    latest = max([today] + [str(w.get("added", ""))[:10] for w in works])
    year, month, day = (int(x) for x in latest.split("-"))
    months = {
        "it": ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno",
               "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"],
        "en": ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"],
    }
    updated = f"{day} {months[lang][month - 1]} {year}" 
    other = "en" if lang == "it" else "it"
    theme_options = "".join(f'<option value="{k}">{v}</option>' for k, v in L["themes"].items())
    type_options = "".join(f'<option value="{k}">{v}</option>' for k, v in L["types"].items())
    # Pillola podcast solo nella pagina italiana, su richiesta di Lorenzo:
    # il podcast e in italiano, nella pagina inglese non compare.
    podcast_pill = f"""<a class="podcast-pill" href="https://podcast.synthetici.com" target="_blank" rel="noopener" aria-label="{L['podcast']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 15v-2.5a8 8 0 0 1 16 0V15"/><rect x="2.8" y="14" width="4.2" height="6.5" rx="2"/><rect x="17" y="14" width="4.2" height="6.5" rx="2"/><path class="waves" d="M10 10.5v4M12.5 9v7M15 10.5v4"/></svg>{L['podcast']}</a>""" if lang == "it" else ""
    return f"""<!doctype html>
<html lang="{lang}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{L['title']} · {'Migrazione legacy, software factory agentiche, ingegneria del software con AI' if lang=='it' else 'Legacy migration, agentic software factories, AI software engineering'}</title>
<meta name="description" content="{html.escape(L['sub'].replace('<strong>','').replace('</strong>',''), quote=True)}">
<meta name="author" content="Lorenzo Toscano, Synthetici">
<meta name="robots" content="index, follow">
<link rel="canonical" href="https://tao.synthetici.com/{lang}/">
<link rel="alternate" hreflang="it" href="https://tao.synthetici.com/it/">
<link rel="alternate" hreflang="en" href="https://tao.synthetici.com/en/">
<link rel="alternate" hreflang="x-default" href="https://tao.synthetici.com/it/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="The Agentic Observatory">
<meta property="og:title" content="{L['title']}">
<meta property="og:description" content="{html.escape(L['sub'].replace('<strong>','').replace('</strong>',''), quote=True)}">
<meta property="og:url" content="https://tao.synthetici.com/{lang}/">
<meta property="og:image" content="https://tao.synthetici.com/assets/logo-tao.svg">
<meta property="og:locale" content="{'it_IT' if lang=='it' else 'en_US'}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{L['title']}">
<meta name="twitter:description" content="{html.escape(L['sub'].replace('<strong>','').replace('</strong>',''), quote=True)}">
<meta name="twitter:image" content="https://tao.synthetici.com/assets/logo-tao.svg">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"CollectionPage","name":"The Agentic Observatory","alternateName":"TAO","url":"https://tao.synthetici.com/{lang}/","inLanguage":"{lang}","description":"{html.escape(L['sub'].replace('<strong>','').replace('</strong>',''), quote=True)}","author":{{"@type":"Person","name":"Lorenzo Toscano","url":"https://blog.synthetici.com"}},"publisher":{{"@type":"Organization","name":"Synthetici","url":"https://synthetici.com"}},"about":["legacy codebase migration","agentic software factories","AI software engineering","software agents","evaluation","guardrails","observability"]}}</script>
<link rel="icon" type="image/svg+xml" href="../assets/logo-tao.svg?v={release}"><link rel="apple-touch-icon" href="../assets/logo-tao.svg?v={release}"><script>document.documentElement.dataset.theme=localStorage.getItem('tao-theme')||'light';</script><link rel="stylesheet" href="../assets/style.css?v={release}"></head>
<body>
<div class="parallax" aria-hidden="true"></div>
<header><div class="wrap"><div class="brand"><img class="logo" src="../assets/logo-tao.svg?v={release}" alt="TAO logo, enso brush circle"><div class="brand-text"><div class="kicker">Synthetici · TAO</div><h1>{L['title']}</h1><p class="sub">{L['sub']}</p></div>{podcast_pill}</div></div></header>
<div class="toolbar"><div class="wrap controls">
<input id="q" type="search" placeholder="{L['search']}" aria-label="{L['search']}">
<select id="theme" aria-label="{L['all_themes']}"><option value="all">{L['all_themes']}</option>{theme_options}</select>
<select id="type" aria-label="{L['all_types']}"><option value="all">{L['all_types']}</option>{type_options}</select>
<span class="control-wrap" title="{L['fav_hint']}"><button id="fav" aria-label="{L['fav']}" data-label="{L['fav']}" data-hint="{L['fav_hint']}" aria-pressed="false" disabled><svg class="icon" viewBox="0 0 24 24" style="color:#d92d20"><path d="M12 20.7C6.4 17 3 13.6 3 9.9 3 7.2 5 5 7.6 5c1.7 0 3.4.9 4.4 2.4C13 5.9 14.7 5 16.4 5 19 5 21 7.2 21 9.9c0 3.7-3.4 7.1-9 10.8z"/></svg></button></span><span class="control-wrap" title="{L['density']}"><button id="density" aria-label="{L['density']}" data-label="{L['density']}" data-hint="{L['density_hint']}"><svg class="icon" viewBox="0 0 24 24"><rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><rect x="13" y="13" width="8" height="8" rx="2"/></svg></button></span><button id="theme-toggle" aria-label="{L['theme']}" title="{L['theme']}" aria-pressed="false"></button>
<nav class="lang"><a data-lang-link="it" class="{'on' if lang=='it' else ''}" href="../it/">IT</a><a data-lang-link="en" class="{'on' if lang=='en' else ''}" href="../en/">EN</a></nav>
</div></div>
<main class="wrap">
<div class="page-indicator" id="page-indicator"><span></span></div>
<section class="grid" id="grid"></section><div class="empty" id="empty" style="display:none">—</div><nav class="pager" id="pager" data-prev="{L['prev']}" data-next="{L['next']}" data-page="{L['page']}" aria-label="{L['page']}"></nav>
<section class="contribute"><h2>{L['contribute_title']}</h2><p>{L['contribute']}</p><p><a href="https://github.com/ltoscano/synthetici-research-lab-tao" target="_blank" rel="noopener">GitHub · synthetici-research-lab-tao</a> · <a href="https://github.com/ltoscano/synthetici-research-lab-tao/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">CONTRIBUTING</a></p></section></main>
<footer><div class="wrap"><div class="footgrid"><div><p class="sitelinks" style="margin:0 0 14px"><a href="https://synthetici.com" target="_blank" rel="noopener">Synthetici</a><a href="https://blog.synthetici.com" target="_blank" rel="noopener">{L['blog']}</a></p>{L['foot']} {L['updated']}: {updated}.<br>{L['privacy']}<br>© <span id="year"></span> Lorenzo Toscano, Synthetici.com</div><nav class="footlang" aria-label="{L['locale']}"><span>{L['locale']}</span><a data-lang-link="it" class="{'on' if lang=='it' else ''}" href="../it/" hreflang="it">IT</a><a data-lang-link="en" class="{'on' if lang=='en' else ''}" href="../en/" hreflang="en">EN</a></nav></div></div></footer>
<script src="../assets/app.js?v={release}"></script>
</body></html>"""


def main():
    works = load_works()
    # Timestamp di rilascio in ogni riferimento ad asset e dati: a ogni
    # deploy browser e CDN devono ricaricare JS, CSS e JSON, senza
    # servire la copia vecchia dalla cache.
    release = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    (SITE / "assets").mkdir(parents=True, exist_ok=True)
    (SITE / "assets" / "style.css").write_text(CSS.replace("__RELEASE__", release), encoding="utf-8")
    (SITE / "assets" / "app.js").write_text(JS.replace("__RELEASE__", release), encoding="utf-8")
    logo = ROOT / "assets" / "logo-tao.svg"
    if logo.exists():
        shutil.copyfile(logo, SITE / "assets" / "logo-tao.svg")
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "works.json").write_text(json.dumps(works, ensure_ascii=False, indent=2), encoding="utf-8")
    for lang in ("it", "en"):
        L = LABELS[lang]
        data = [{
            "id": w["id"], "title": w["title"], "authors": w.get("authors", ""),
            "type": w["type"], "type_label": L["types"].get(w["type"], w["type"]),
            "themes": w["themes"], "theme_labels": [L["themes"].get(x, x) for x in w["themes"]],
            "published": w["published"], "source_url": w["source_url"],
            "description": w[f"description_{lang}"], "why": w[f"why_{lang}"],
            "why_label": L["why"], "source_label": L["source"], "copy_label": L["copy"], "copied_label": L["copied"], "heart_label": L["fav_card"],
            "evidence": w.get(f"evidence_{lang}", ""), "limits": w.get(f"limits_{lang}", ""),
            "featured": w.get("featured_score", 0) >= 80, "featured_label": L["featured"],
            "is_new": w.get("is_new", False), "new_label": L["new"], "added": w.get("added", ""),
            "search": " ".join([w["title"], w.get("authors", ""), w.get("organization", ""),
                                w[f"description_{lang}"], w[f"why_{lang}"],
                                " ".join(w.get("tags", []))]).lower(),
        } for w in works]
        (SITE / "assets" / f"data-{lang}.json").write_text(
            json.dumps(data, ensure_ascii=False), encoding="utf-8")
        out = SITE / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(page(works, lang, release), encoding="utf-8")
    (SITE / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: https://tao.synthetici.com/sitemap.xml\n",
        encoding="utf-8")
    (SITE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        '<url><loc>https://tao.synthetici.com/it/</loc>'
        '<xhtml:link rel="alternate" hreflang="it" href="https://tao.synthetici.com/it/"/>'
        '<xhtml:link rel="alternate" hreflang="en" href="https://tao.synthetici.com/en/"/></url>\n'
        '<url><loc>https://tao.synthetici.com/en/</loc>'
        '<xhtml:link rel="alternate" hreflang="it" href="https://tao.synthetici.com/it/"/>'
        '<xhtml:link rel="alternate" hreflang="en" href="https://tao.synthetici.com/en/"/></url>\n'
        '</urlset>\n', encoding="utf-8")
    llms = ["# The Agentic Observatory (TAO)", "",
            "> Understand a paper in thirty seconds. Click only if it is useful to you.",
            "",
            "A public observatory by Lorenzo Toscano, Synthetici, on legacy codebase "
            "migration, agentic software factories and AI software engineering. Every card "
            "has a detailed description based on examining the full work, not only the "
            "abstract, and why it matters in one memorable sentence. Cards are never removed. "
            "New works are loaded only if published within the last two years. Daily updates.",
            "", "## Pages", "",
            "- Italian: https://tao.synthetici.com/it/",
            "- English: https://tao.synthetici.com/en/",
            "- Synthetici: https://synthetici.com",
            "- Author blog: https://blog.synthetici.com",
            "- Podcast: https://podcast.synthetici.com",
            "- Repository: https://github.com/ltoscano/synthetici-research-lab-tao",
            "", "## Works", ""]
    for w in works:
        llms.append(f"- [{w['title']}]({w['source_url']}) ({w['published']}) "
                    f"{w['why_en']}")
    (SITE / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")
    (SITE / "index.html").write_text('<!doctype html><meta charset="utf-8"><script>location.replace((localStorage.getItem("tao-lang")||"it")+"/")</script><meta http-equiv="refresh" content="0; url=it/">', encoding="utf-8")
    print(f"Generate {len(works)} schede in italiano e inglese.")


if __name__ == "__main__":
    main()
