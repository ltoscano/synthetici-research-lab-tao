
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
fetch('../assets/data-'+document.documentElement.lang+'.json?v=20261220144843').then(r=>r.json()).then(data=>{works=data;apply();}).catch(()=>{document.getElementById('empty').style.display='block';});
