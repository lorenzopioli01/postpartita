"""HTML pages (no external assets: everything works offline)."""

CSS = r'''
@font-face{font-family:"Plex";src:url(/fonts/plex-400.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Plex";src:url(/fonts/plex-500.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:"Plex";src:url(/fonts/plex-600.woff2) format("woff2");font-weight:600 800;font-display:swap}
:root{--bg:#171b22;--s1:#1f242d;--s2:#2b333f;--s3:#3a4452;--line:#2c3440;--line2:#38414e;--inp:#191e26;
 --tx:#e7eaee;--tx2:#b6bec8;--mu:#8f99a6;--acc:#d3a54a;--acc2:#e0b763;--acc-ink:#1c1505;--link:#8fb4d9;
 --good:#6fb269;--bad:#e0574f;--warnc:#e8b53e;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--tx);font:15px/1.5 "Plex",-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-font-smoothing:antialiased;-webkit-tap-highlight-color:transparent}
a{color:var(--link);text-decoration:none} a:hover{text-decoration:underline}
:focus-visible{outline:2px solid var(--acc);outline-offset:2px;border-radius:4px}
.i{width:1.15em;height:1.15em;flex:none;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;vertical-align:-.2em}
nav{position:sticky;top:0;z-index:30;display:flex;align-items:center;gap:2px;height:58px;padding:0 28px;background:rgba(23,27,34,.94);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
nav .logo{display:inline-flex;align-items:center;gap:10px;margin-right:28px;font-weight:600;font-size:17px;letter-spacing:-.01em;color:var(--tx);white-space:nowrap}
nav a.l{display:flex;align-items:center;gap:8px;align-self:stretch;padding:0 14px;color:var(--mu);font-weight:500;border-bottom:2px solid transparent;margin-bottom:-1px;transition:color .15s}
nav a.l:hover{color:var(--tx);text-decoration:none} nav a.l.on{color:var(--tx);border-bottom-color:var(--acc)} nav a.l.on .i{color:var(--acc)}
.mtop{display:none}
.upd{max-width:1200px;margin:16px auto 0;padding:0 28px} .upd[hidden]{display:none}
.upd .in{display:flex;align-items:center;gap:12px 16px;flex-wrap:wrap;background:rgba(211,165,74,.1);border:1px solid rgba(211,165,74,.45);border-radius:10px;padding:11px 14px}
.upd .tx{flex:1 1 260px} .upd .tx b{color:var(--acc)} .upd .bar{height:6px;background:var(--s2);border-radius:3px;overflow:hidden;margin-top:6px;max-width:320px} .upd .bar div{height:100%;background:var(--acc)}
.upd a.x{color:var(--mu);cursor:pointer} @media(max-width:640px){.upd{padding:0 12px;margin-top:12px}}
.hl[hidden]{display:none} .hl{display:flex;gap:18px;align-items:center;margin-bottom:18px}
.hl svg.mb{width:150px;height:150px;flex:none;border-radius:6px}
.hl .t{flex:1;min-width:0} .hl .k{color:var(--mu);font-size:13px;margin-bottom:2px}
.hl .m{font-size:22px;font-weight:600;letter-spacing:-.01em;display:flex;align-items:center;gap:10px;margin:2px 0 4px}
@media(max-width:640px){.hl svg.mb{width:112px;height:112px} .hl .m{font-size:19px}}
.news{position:fixed;inset:0;background:rgba(10,12,16,.72);z-index:60;display:flex;align-items:center;justify-content:center;padding:16px}
.news .box{background:var(--s1);border:1px solid var(--line2);border-radius:14px;max-width:520px;width:100%;padding:24px;max-height:90vh;overflow:auto}
.news h2{font-size:20px;margin:0 0 4px} .news ul{padding-left:20px;margin:14px 0 20px} .news li{margin:8px 0}
.datarow{display:flex;gap:8px 10px;flex-wrap:wrap;align-items:center;border-top:1px solid var(--line);margin-top:14px;padding-top:14px}
.wrap{max-width:1200px;margin:0 auto;padding:32px 28px 72px}
.card{background:var(--s1);border:1px solid var(--line);border-radius:12px;padding:18px 20px}
h1{font-size:28px;font-weight:600;letter-spacing:-.02em;line-height:1.2;margin:0 0 6px}
h2{font-size:15px;font-weight:600;color:var(--tx);margin:0 0 14px;letter-spacing:0;text-transform:none}
h1+p.muted,h1+.muted{margin-top:0;max-width:72ch}
.muted{color:var(--mu)} .small{font-size:13px}
b,strong{font-weight:600}
.btn{background:var(--acc);color:var(--acc-ink);border:1px solid transparent;border-radius:8px;padding:10px 16px;font:inherit;font-weight:600;line-height:1.25;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:8px;transition:background .15s,border-color .15s}
.btn:hover{background:var(--acc2);text-decoration:none} .btn:active{transform:translateY(1px)}
.btn.big{font-size:16px;padding:13px 22px}
.btn.gray{background:var(--s2);color:var(--tx);border-color:var(--line2)} .btn.gray:hover{background:var(--s3)}
.btn.sm{padding:7px 12px;font-size:13.5px}
.btn:disabled{opacity:.45;cursor:default}
option,optgroup{background:var(--s1);color:var(--tx)}
input,select,textarea{background:var(--inp);color:var(--tx);border:1px solid var(--line2);border-radius:8px;padding:9px 12px;font:inherit;transition:border-color .15s}
input:focus,select:focus,textarea:focus{outline:none;border-color:var(--acc)}
input[type=checkbox]{accent-color:var(--acc);width:16px;height:16px;vertical-align:-3px;margin:0 6px 0 0}
textarea{width:100%;min-height:44px;resize:vertical}
.fg{width:1.25em;height:1.25em;vertical-align:-.28em;margin-right:1px}
.ic{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;color:#fff;font-weight:700;flex:none;line-height:1}
.ic .i{width:64%;height:64%;stroke-width:2.4;vertical-align:0}
.err{background:rgba(224,87,79,.1);border:1px solid rgba(224,87,79,.45);color:#f3b9b4;border-radius:10px;padding:11px 14px;margin-bottom:16px}
.warn{background:rgba(232,181,62,.09);border:1px solid rgba(232,181,62,.4);color:#f1d79a;border-radius:10px;padding:11px 14px;margin-bottom:16px}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}
.pill{display:inline-block;border-radius:6px;padding:2px 8px;font-weight:600;font-size:12.5px;letter-spacing:.01em}
.win{background:rgba(111,178,105,.16);color:#8fd18a} .loss{background:rgba(224,87,79,.16);color:#f08a83} .draw{background:rgba(143,153,166,.16);color:#b6bec8}
.tag{display:inline-block;background:rgba(211,165,74,.12);border-radius:5px;padding:1px 7px;font-size:12px;color:var(--acc);font-weight:500}
.tacbox{margin-top:8px;padding:9px 12px;background:var(--s2);border-radius:8px;border-left:3px solid var(--acc)}
.tacbox .th{display:flex;align-items:center;gap:6px;font-size:13px;font-weight:600;color:var(--acc);margin-bottom:2px}
.tacbox.bad{border-left-color:var(--bad)} .tacbox.bad .th{color:#f08a83}
.tacbox.miss{border-left-color:var(--warnc)} .tacbox.miss .th{color:var(--warnc)}
.tacbox.good{border-left-color:var(--good)} .tacbox.good .th{color:#8fd18a}
.boardwrap>svg,.bw>svg,.obw>svg{flex:1 1 0;min-width:0;width:auto!important}
.num{font-variant-numeric:tabular-nums}
.phead{display:flex;align-items:flex-end;justify-content:space-between;gap:16px 24px;flex-wrap:wrap;margin-bottom:24px}
.phead h1{margin:0 0 4px}
.sw{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:7px;vertical-align:0;box-shadow:inset 0 0 0 1px rgba(255,255,255,.35)}
.sw.w{background:#ece8de} .sw.b{background:#12151a}
.acc-b{display:inline-block;min-width:46px;text-align:center;border-radius:6px;padding:3px 8px;font-weight:600;font-size:13px;font-variant-numeric:tabular-nums}
#tbl tr{transition:background .12s} #tbl tbody tr:hover{background:#232934}
#tbl td{padding:11px 8px!important;vertical-align:middle}
.stack>*+*{margin-top:16px}
.btn.cont{width:100%;margin-top:12px}
.ct td:first-child{white-space:nowrap;padding-right:10px}
#tbl .pl div{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:280px} .mdate{display:none} .ct th{font-weight:500;color:var(--mu)}
.st{display:inline-flex;width:18px;height:18px;border-radius:50%;align-items:center;justify-content:center;flex:none}
.st .i{width:12px;height:12px;stroke-width:2.8;vertical-align:0} .st.ok{background:var(--good);color:#10200e}
.st.sv{box-shadow:inset 0 0 0 1.5px var(--good);color:var(--good)} .st.ko{background:rgba(224,87,79,.2);color:#f08a83}
.st.nw{color:var(--mu)} .st.nw .i{width:17px;height:17px;stroke-width:1.5}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
@media(max-width:640px){
 body{overflow-x:hidden;padding-bottom:calc(64px + env(safe-area-inset-bottom))}
 .mtop{display:flex;align-items:center;gap:10px;padding:14px 16px 0;font-weight:600;font-size:16px;letter-spacing:-.01em}
 nav{position:fixed;top:auto;bottom:0;left:0;right:0;height:auto;padding:0 4px env(safe-area-inset-bottom);gap:0;justify-content:space-around;border-bottom:0;border-top:1px solid var(--line);background:rgba(23,27,34,.97)}
 nav .logo{display:none}
 nav a.l{flex:1;flex-direction:column;justify-content:center;gap:3px;height:62px;padding:0;font-size:11px;border-bottom:0;margin:0;border-top:2px solid transparent;margin-top:-1px}
 nav a.l .i{width:22px;height:22px} nav a.l.on{color:var(--tx);border-top-color:var(--acc)}
 .wrap{padding:16px 12px 32px}
 h1{font-size:22px}
 .card{padding:14px;border-radius:10px}
 #tbl td:nth-child(1),#tbl td:nth-child(2),#tbl td:nth-child(4),#tbl td:nth-child(5),#tbl td:nth-child(6){display:none}
 #tbl .pl div{max-width:calc(100vw - 130px)} #tbl .pl .mdate{display:block;margin-top:5px;font-size:12px} #tbl .mdate .pill{font-size:11.5px;padding:1px 6px;margin-right:4px}
 #tbl td{padding:10px 4px!important}
 #tbl .todo{display:none} #tbl td:last-child{width:1%;white-space:nowrap}
 #imp{min-height:46px;font-size:14px}
 .btn.big{font-size:15px;padding:12px 18px}
 [style*="grid-template-columns:1fr 1fr"]{grid-template-columns:1fr!important}
 .ctrl{flex-wrap:wrap}
 .ctrl button{width:auto!important;min-width:44px;padding:9px 12px!important}
 .frm{grid-template-columns:1fr!important}
 .ogrid{grid-template-columns:1fr!important}
 .card:has(table.ot){overflow-x:auto}
 .bar .lb{width:96px} .bar .v{width:96px;font-size:13px}
}
'''

ICONS = {
 "bolt": '<path d="M13 3 5 14h6l-1 7 8-11h-6z"/>',
 "refresh": '<path d="M20 11a8 8 0 1 0-2.3 5.7"/><path d="M20 4v7h-7"/>',
 "sliders": '<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>',
 "pawn": '<circle cx="12" cy="6.5" r="2.8"/><path d="M9.5 10.5h5M10.6 10.5 9.3 16.5h5.4l-1.3-6M6.5 20.5h11l-1-4h-9z"/>',
 "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
 "x": '<path d="M6 6l12 12M18 6 6 18"/>',
 "prev": '<path d="M15 6l-6 6 6 6"/>', "next": '<path d="m9 6 6 6-6 6"/>',
 "first": '<path d="M17 6l-6 6 6 6M7 6v12"/>', "last": '<path d="m7 6 6 6-6 6M17 6v12"/>',
 "back": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
 "flip": '<path d="M7 20V4M4 7l3-3 3 3M17 4v16M14 17l3 3 3-3"/>',
 "sound": '<path d="M4 9.5h3.5L12 6v12l-4.5-3.5H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>',
 "mute": '<path d="M4 9.5h3.5L12 6v12l-4.5-3.5H4z"/><path d="m16 10 4 4M20 10l-4 4"/>',
 "evalbar": '<rect x="8.5" y="3.5" width="7" height="17" rx="1.5"/><path d="M9.5 12h5v7.5h-5z" fill="currentColor" stroke="none"/>',
 "list": '<path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/>',
 "chart": '<path d="M4 20h16M7 16v-5M12 16V6M17 16v-8"/>',
 "book": '<path d="M12 6.5C10 5 7 4.5 4 5v13c3-.5 6 0 8 1.5 2-1.5 5-2 8-1.5V5c-3-.5-6 0-8 1.5zM12 6.5v13"/>',
 "target": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><path d="M12 12h.01"/>',
 "bulb": '<path d="M9.5 18h5M10.5 21h3M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 "eye": '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
 "undo": '<path d="M9 14 4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/>',
 "puzzle": '<path d="M5 9h3a2 2 0 1 1 4 0h3v3a2 2 0 1 1 0 4v4H5z"/><path d="M15 9V5H5v4"/>',
 "alert": '<path d="M12 4 2.8 19.5h18.4z"/><path d="M12 10v4.5M12 17.2h.01"/>',
 "search": '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>',
 "clock": '<circle cx="12" cy="13" r="7.5"/><path d="M12 9.5V13l2.5 1.5M10 3h4"/>',
 "hand": '<path d="M8 13V6a1.5 1.5 0 0 1 3 0v5M11 10.5V4.5a1.5 1.5 0 0 1 3 0V11M14 11V6.5a1.5 1.5 0 0 1 3 0V14c0 3.6-2.4 6.5-6 6.5-2.4 0-4-1.1-5.2-3L4 14a1.5 1.5 0 0 1 2.5-1.6L8 14"/>',
 "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 "pencil": '<path d="M4 20h4L19 9l-4-4L4 16zM13.5 6.5l4 4"/>',
 "cpu": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9.5 9.5h5v5h-5zM9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
 "thumb": '<path d="M7.5 10.5V19H4.5v-8.5zM7.5 10.5 11 4c1.3 0 2.1 1 1.8 2.3L12.3 9.5H18a2 2 0 0 1 2 2.3l-1.1 5.6A2 2 0 0 1 17 19H7.5"/>',
 "circle": '<circle cx="12" cy="12" r="7"/>',
 "play": '<path d="M8 5.5v13l10-6.5z"/>',
 "upload": '<path d="M12 15V4M7.5 8.5 12 4l4.5 4.5M5 15v4h14v-4"/>',
}


def icon_svg(name: str) -> str:
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def with_icons(text: str) -> str:
    import re as _re
    return _re.sub(r"\{\{i:([a-z]+)\}\}", lambda m: icon_svg(m.group(1)), text)


COMMON_JS = r"""
// ------------------------------------------------------------------ updates
async function ppUpdate(force){const box=document.getElementById('upd');if(!box)return null;
 let u;try{u=await fetch('/api/update'+(force?'?force=1':'')).then(r=>r.json())}catch(e){return null}
 let dis='';try{dis=sessionStorage.getItem('pp_upd_later')||''}catch(e){}
 if(u.job&&['download','install'].includes(u.job.state)){ppUpdWatch();return u}
 if(!u.available||(!force&&dis===u.latest)){box.hidden=true;return u}
 const e=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 box.innerHTML=`<div class="in"><div class="tx">È disponibile <b>PostPartita ${e(u.latest)}</b> (hai la ${e(u.current)}). Le tue partite e analisi restano dove sono.</div>
  ${u.can_install?`<button class="btn sm" onclick="ppUpdInstall()">Aggiorna ora</button>`:u.page?`<a class="btn sm" href="${e(u.page)}" target="_blank" rel="noopener">Scarica la nuova versione</a>`:''}
  <a class="x small" onclick="try{sessionStorage.setItem('pp_upd_later','${e(u.latest)}')}catch(e){};document.getElementById('upd').hidden=true">Più tardi</a></div>`;
 box.hidden=false;return u}
async function ppUpdInstall(){const r=await fetch('/api/update/install',{method:'POST',body:'{}'}).then(r=>r.json());
 if(r.state==='error'){document.querySelector('#upd .tx').innerHTML='Aggiornamento non riuscito: '+String(r.error).replace(/</g,'&lt;');return}ppUpdWatch()}
function ppUpdWatch(){const box=document.getElementById('upd');box.hidden=false;
 const tick=async()=>{let u;try{u=await fetch('/api/update').then(r=>r.json())}catch(e){return}const j=u.job||{};
  if(j.state==='download'){box.innerHTML=`<div class="in"><div class="tx">Scarico l'aggiornamento… ${j.progress||0}%<div class="bar"><div style="width:${j.progress||0}%"></div></div></div></div>`;setTimeout(tick,700)}
  else if(j.state==='install'){box.innerHTML=`<div class="in"><div class="tx">Installo l'aggiornamento: PostPartita si chiude e si riapre da sola tra qualche secondo.</div></div>`}
  else if(j.state==='error'){box.innerHTML=`<div class="in"><div class="tx">Aggiornamento non riuscito: ${String(j.error).replace(/</g,'&lt;')}. Riprova più tardi.</div></div>`}};
 tick()}
setTimeout(()=>ppUpdate(false),1200);
(async()=>{let v;try{v=await fetch('/api/ping').then(r=>r.json())}catch(e){return}
 let seen=null;try{seen=localStorage.getItem('pp_seen_version')}catch(e){return}
 try{localStorage.setItem('pp_seen_version',v.version)}catch(e){}
 if(!seen||seen===v.version||!v.news||!v.news.length)return;
 const e=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const d=document.createElement('div');d.className='news';d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');
 d.innerHTML=`<div class="box"><h2>Novità di PostPartita ${e(v.version)}</h2><div class="muted small">Aggiornamento completato: le tue partite e analisi sono al loro posto.</div>
  <ul>${v.news.map(x=>`<li>${e(x)}</li>`).join('')}</ul><button class="btn" id="newsok">Ottimo, andiamo</button></div>`;
 document.body.appendChild(d);const close=()=>d.remove();d.querySelector('#newsok').onclick=close;d.onclick=ev=>{if(ev.target===d)close()};
 document.addEventListener('keydown',function k(ev){if(ev.key==='Escape'){close();document.removeEventListener('keydown',k)}});
 d.querySelector('#newsok').focus()})();

const CLS={brilliant:['!!','#1baca6','Brillante'],great:['!','#5c8bb0','Grande mossa'],best:['★','#81b64c','Migliore'],
excellent:['{{i:thumb}}','#96bc4b','Eccellente'],good:['✓','#97af8b','Buona'],book:['{{i:book}}','#a88865','Teoria'],
inaccuracy:['?!','#f7c045','Imprecisione'],mistake:['?','#e58f2a','Errore'],miss:['✗','#ee6b55','Occasione persa'],
blunder:['??','#ca3431','Errore grave']};
const ORDER=['brilliant','great','best','excellent','good','book','inaccuracy','mistake','miss','blunder'];
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function icon(k,size=22){const [s,c,l]=CLS[k];const fs=Math.round(size*(s.length>1&&/^[!?]+$/.test(s)?.5:.58));
 return `<span class="ic" title="${l}" style="background:${c};width:${size}px;height:${size}px;font-size:${fs}px">${s}</span>`}
const pimg=(c,p)=>`<img class="fg" src="/pieces/${c}${p}.svg" alt="${p}">`;
const fig=s=>String(s||'').replace(/[KQRBN]/g,p=>pimg('w',p));
const RES={win:['V','win','Vittoria'],loss:['S','loss','Sconfitta'],draw:['P','draw','Patta']};
const fmtDate=t=>t?new Date(t*1000).toLocaleDateString('it-IT',{day:'2-digit',month:'short',year:'numeric'}):'';
const TC={bullet:'Bullet',blitz:'Blitz',rapid:'Rapid',classical:'Classica',daily:'Giornaliera',correspondence:'Corrisp.',ultraBullet:'UltraBullet'};
function paintBar(bar,wp,es,flipped){if(!bar)return;const w=bar.querySelector('.w'),l=bar.querySelector('.lbl');
 bar.style.flexDirection=flipped?'column-reverse':'column';w.style.height=wp+'%';w.style.marginTop=flipped?'0':'auto';w.style.marginBottom=flipped?'auto':'0';
 l.textContent=String(es).replace('+','');const wa=wp>=50;l.style.color=wa?'#1f242d':'#ece8de';
 l.style.top=(wa!==flipped)?'auto':'4px';l.style.bottom=(wa!==flipped)?'4px':'auto'}
const accColor=a=>a==null?'#8f99a6':a>=90?'#1baca6':a>=80?'#81b64c':a>=70?'#c3c94b':a>=60?'#f7c045':'#ca3431';
"""


LOGO_SVG = ('<svg class="lg" viewBox="0 0 32 32" width="26" height="26" aria-hidden="true">'
            '<defs><clipPath id="lgc"><circle cx="13" cy="13" r="8.5"/></clipPath></defs>'
            '<g clip-path="url(#lgc)"><rect x="4" y="4" width="18" height="18" fill="#f0d9b5"/>'
            '<rect x="4" y="4" width="4.5" height="4.5" fill="#b58863"/><rect x="13" y="4" width="4.5" height="4.5" fill="#b58863"/>'
            '<rect x="8.5" y="8.5" width="4.5" height="4.5" fill="#b58863"/><rect x="17.5" y="8.5" width="4.5" height="4.5" fill="#b58863"/>'
            '<rect x="4" y="13" width="4.5" height="4.5" fill="#b58863"/><rect x="13" y="13" width="4.5" height="4.5" fill="#b58863"/>'
            '<rect x="8.5" y="17.5" width="4.5" height="4.5" fill="#b58863"/><rect x="17.5" y="17.5" width="4.5" height="4.5" fill="#b58863"/></g>'
            '<circle cx="13" cy="13" r="9.5" fill="none" stroke="#f2b84b" stroke-width="3"/>'
            '<line x1="20.5" y1="20.5" x2="28" y2="28" stroke="#f2b84b" stroke-width="4" stroke-linecap="round"/></svg>')
FAVICON = "data:image/svg+xml," + __import__("urllib.parse").parse.quote(LOGO_SVG.replace('class="lg" ', 'xmlns="http://www.w3.org/2000/svg" '))


def _page(title: str, active: str, body: str, script: str) -> str:
    def nav(href, label, key, ic):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a class="l{" on" if key == active else ""}" href="{href}"{cur}>{{{{i:{ic}}}}}<span>{label}</span></a>'
    return with_icons(f"""<!DOCTYPE html><html lang="it"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><link rel="icon" href="{FAVICON}">
<style>{CSS}</style></head><body>
<header class="mtop">{LOGO_SVG} PostPartita</header>
<nav><a class="logo" href="/" style="text-decoration:none">{LOGO_SVG} PostPartita</a>{nav('/', 'Partite', 'home', 'list')}{nav('/stats', 'Statistiche', 'stats', 'chart')}{nav('/aperture', 'Aperture', 'openings', 'book')}{nav('/gioca', 'Gioca', 'play', 'pawn')}{nav('/puzzle', 'Puzzle', 'puzzle', 'puzzle')}{nav('/prepara', 'Prepara', 'prep', 'target')}</nav>
<div id="upd" class="upd" hidden></div>
{body}
<script>{COMMON_JS}</script><script>{script}</script></body></html>""")


SOUND_JS = r"""
// ---- sounds (synthesised with Web Audio: no audio files needed)
let AC=null,muted=(()=>{try{return localStorage.getItem('pp_mute')==='1'}catch(e){return false}})();
function setSndBtn(){const b=document.getElementById('snd');if(b)b.innerHTML=muted?'{{i:mute}}':'{{i:sound}}'}
function toggleSound(){muted=!muted;try{localStorage.setItem('pp_mute',muted?'1':'0')}catch(e){}setSndBtn();if(!muted&&window.onSoundOn)onSoundOn()}
function ac(){if(!AC){const C=window.AudioContext||window.webkitAudioContext;if(!C)return null;AC=new C()}if(AC.state==='suspended')AC.resume();return AC}
function knock(t,vol,freq){const c=AC,T=c.currentTime+t,n=Math.floor(c.sampleRate*.05),buf=c.createBuffer(1,n,c.sampleRate),d=buf.getChannelData(0);
 for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/n,5);
 const src=c.createBufferSource();src.buffer=buf;const bp=c.createBiquadFilter();bp.type='bandpass';bp.frequency.value=freq;bp.Q.value=1.4;
 const g=c.createGain();g.gain.value=vol;src.connect(bp);bp.connect(g);g.connect(c.destination);src.start(T);
 const o=c.createOscillator();o.type='sine';o.frequency.setValueAtTime(freq/7,T);o.frequency.exponentialRampToValueAtTime(freq/12,T+.08);
 const og=c.createGain();og.gain.setValueAtTime(vol*.5,T);og.gain.exponentialRampToValueAtTime(.001,T+.09);o.connect(og);og.connect(c.destination);o.start(T);o.stop(T+.1)}
function tone(t,f,dur,vol,type){const c=AC,T=c.currentTime+t,o=c.createOscillator();o.type=type||'sine';o.frequency.value=f;
 const g=c.createGain();g.gain.setValueAtTime(.0001,T);g.gain.exponentialRampToValueAtTime(vol,T+.012);g.gain.exponentialRampToValueAtTime(.0001,T+dur);
 o.connect(g);g.connect(c.destination);o.start(T);o.stop(T+dur+.02)}
function playMove(m){if(muted||!m||!ac())return;const s=m.san;
 if(s.includes('#')){knock(0,.9,1800);[523,659,784].forEach(f=>tone(.09,f,.7,.09))}
 else if(s.startsWith('O-O')){knock(0,.75,1700);knock(.12,.75,1600)}
 else if(s.includes('=')){knock(0,.75,1800);tone(.05,880,.2,.08,'triangle');tone(.15,1320,.3,.07,'triangle')}
 else if(s.includes('x')){knock(0,1.1,2600);knock(.03,.6,1300)}
 else knock(0,.75,1800);
 if(s.includes('+')){tone(.05,1046,.15,.07,'triangle');tone(.11,1397,.22,.06,'triangle')}
 if(m.cls==='brilliant')[1046,1318,1568,2093].forEach((f,i)=>tone(.18+i*.07,f,.3,.05));
 else if(m.cls==='great')[880,1175].forEach((f,i)=>tone(.18+i*.08,f,.25,.05));
 else if(m.cls==='blunder'){tone(.16,196,.4,.08,'triangle');tone(.3,147,.5,.08,'triangle')}}
function wrongSound(){if(muted||!ac())return;tone(0,233,.16,.08,'triangle');tone(.1,175,.28,.08,'triangle')}
function doneSound(){if(muted||!ac())return;[523,659,784,1046].forEach((f,i)=>tone(i*.09,f,.35,.06))}
"""

# =================================================================== HOME

HOME_BODY = r"""
<div class="wrap">
 <div id="msg"></div>
 <div class="phead">
  <div><h1>Le tue partite</h1><div class="muted" id="who"></div></div>
  <a class="btn big" href="/analyze?last=1">{{i:bolt}} Analizza l'ultima partita</a>
 </div>
 <div class="card hl" id="hl" hidden></div>
 <div class="card" id="setup" style="display:none;margin-bottom:18px">
  <h2>Impostazioni</h2>
  <div style="display:flex;gap:12px;flex-wrap:wrap;align-items:flex-end">
   <label>chess.com<br><input id="cc" placeholder="nome utente"></label>
   <label>Lichess<br><input id="li" placeholder="nome utente"></label>
   <label>Profondità<br><select id="dp"><option>10</option><option>12</option><option>14</option><option>16</option><option>18</option><option>20</option></select></label>
   <label>Velocità<br><select id="mt"><option value="0.15">Veloce</option><option value="0.3">Normale</option><option value="0.8">Accurata</option><option value="2">Molto accurata</option></select></label>
   <button class="btn" onclick="saveCfg()">Salva</button>
  </div>
  <p class="muted small">Velocità = tempo massimo che Stockfish dedica a ogni posizione. Normale: circa 15–30 secondi a partita.</p>
  <div class="datarow"><span class="muted small" id="verline">PostPartita</span>
   <button class="btn gray sm" onclick="checkUpd()">{{i:refresh}} Controlla aggiornamenti</button>
   <a class="btn gray sm" href="/api/backup" download>{{i:upload}} Esporta i miei dati</a>
   <button class="btn gray sm" onclick="$('rsfile').click()">{{i:undo}} Ripristina da file…</button>
   <input type="file" id="rsfile" accept=".zip" style="display:none" onchange="restore(this)">
   <span class="small" id="datamsg"></span></div>
 </div>
 <div class="card" style="margin-bottom:18px">
  <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:flex-start">
   <textarea id="imp" placeholder="Incolla il link della partita o un PGN" rows="1" style="flex:1;min-width:260px"></textarea>
   <button class="btn" onclick="imp()">Analizza</button>
  </div>
 </div>
 <div class="card">
  <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:10px">
   <h2 style="margin:0">Partite recenti</h2>
   <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">
    <span class="muted small" id="q"></span>
    <button class="btn gray sm" onclick="load(true)">{{i:refresh}} Aggiorna</button>
    <button class="btn gray sm" onclick="batch()">Analizza le ultime 20</button>
    <button class="btn gray sm" onclick="document.getElementById('setup').style.display='block'">{{i:sliders}} Impostazioni</button>
   </div>
  </div>
  <table id="tbl"><tbody><tr><td class="muted">Caricamento…</td></tr></tbody></table>
 </div>
 <div class="card" style="margin-top:18px" id="bmcard">
  <h2>Pulsante rapido nel browser</h2>
  <p>Trascina questo pulsante nella barra dei preferiti: <a id="bm" class="btn sm" href="#">Analizza partita</a></p>
  <p class="muted small">Quando sei su una partita di chess.com o Lichess, cliccalo: la partita si apre qui già analizzata. Funziona finché PostPartita è in esecuzione sul tuo computer.</p>
 </div>
</div>
"""

HOME_JS = r"""
/*BOOT*/
let polling=null;
const $=id=>document.getElementById(id);
$('bm').href=`javascript:location.href='http://localhost:${location.port||80}/analyze?url='+encodeURIComponent(location.href)`;
$('bm').onclick=e=>{e.preventDefault();alert('Trascinalo nella barra dei preferiti, non cliccarlo qui.')};
if(window.BOOT_ERROR) $('msg').innerHTML=`<div class="err">${esc(window.BOOT_ERROR)}</div>`;
async function load(refresh){
 if(refresh) $('tbl').innerHTML='<tbody><tr><td class="muted">Scarico le partite da chess.com e Lichess…</td></tr></tbody>';
 const r=await fetch('/api/games'+(refresh?'?refresh=1':'')).then(r=>r.json());
 const c=r.config; $('cc').value=c.chesscom; $('li').value=c.lichess; $('dp').value=c.depth; $('mt').value=String(c.max_time??0.3);
 const who=[c.chesscom&&`chess.com: <b>${esc(c.chesscom)}</b>`,c.lichess&&`Lichess: <b>${esc(c.lichess)}</b>`].filter(Boolean).join(' · ');
 $('who').innerHTML=who||'Imposta i tuoi nomi utente per iniziare';
 if(!c.chesscom&&!c.lichess) $('setup').style.display='block';
 if(c.platform==='android') $('bmcard').innerHTML='<h2>Dal telefono</h2><p>Apri una partita nell’app di chess.com o di Lichess, tocca <b>Condividi</b> e scegli <b>PostPartita</b>: la partita si apre qui già analizzata.</p>';
 let m=window.BOOT_ERROR?`<div class="err">${esc(window.BOOT_ERROR)}</div>`:'';
 if(!r.stockfish) m+=`<div class="warn">Stockfish non trovato sul computer: installalo (vedi README) e riavvia PostPartita.</div>`;
 for(const [s,e] of Object.entries(r.errors||{})) m+=`<div class="err">${esc(s)}: ${esc(e)}</div>`;
 $('msg').innerHTML=m;
 render(r.games);
 const busy=r.queue>0||r.games.some(g=>g.status==='queued'||g.status==='running');
 $('q').textContent=busy?`Analisi in corso… (${r.queue} in coda)`:'';
 clearTimeout(polling); if(busy) polling=setTimeout(()=>load(false),2500);
 if(!r.games.length&&!refresh&&(c.chesscom||c.lichess)) load(true);
}
function render(gs){
 if(!gs.length){$('tbl').innerHTML='<tbody><tr><td class="muted">Nessuna partita. Premi “Aggiorna”.</td></tr></tbody>';return}
 $('tbl').innerHTML='<tbody>'+gs.map(g=>{
  const me=g.my_color, res=RES[g.my_result];
  const nm=(n,c,e)=>`<span style="${me===c?'font-weight:700;color:#fff':''}">${esc(n)}</span> <span class="muted small">${e?'('+e+')':''}</span>`;
  let act;
  if(g.status==='done'&&g.my_acc!=null){const c=accColor(g.my_acc);act=`<span class="acc-b" title="La tua precisione" style="background:${c}24;color:${c}">${g.my_acc}</span>`}
  else if(g.status==='done') act='<span class="muted">✓</span>';
  else if(g.status==='running'||g.status==='queued') act='<span class="muted small">in analisi…</span>';
  else act='<span class="muted small todo">Da analizzare</span>';
  const bl=g.my_counts?(g.my_counts.blunder?`<span title="errori gravi">${icon('blunder',16)} ${g.my_counts.blunder}</span>`:''):'';
  return `<tr style="border-top:1px solid #2b333f;cursor:pointer" onclick="if(event.target.tagName!=='A')location='/game/'+encodeURIComponent('${g.id}')">
   <td style="padding:9px 6px;white-space:nowrap" class="muted small">${fmtDate(g.end_time)}</td>
   <td style="padding:9px 6px" class="small">${g.site==='lichess'?'Lichess':g.site==='chess.com'?'chess.com':g.site==='stockfish'?'Stockfish':'PGN'}</td>
   <td class="pl"><div><span class="sw w"></span>${nm(g.white,'white',g.white_elo)}</div><div><span class="sw b"></span>${nm(g.black,'black',g.black_elo)}</div><div class="mdate muted small">${res?`<span class="pill ${res[1]}">${res[2]}</span> `:''}${fmtDate(g.end_time)}${g.opening?' · '+esc(g.opening.slice(0,30)):''}</div></td>
   <td style="padding:9px 6px">${res?`<span class="pill ${res[1]}">${res[2]}</span>`:esc(g.result)}</td>
   <td style="padding:9px 6px" class="small muted">${esc(TC[g.time_class]||(/^[a-z]/i.test(g.time_class||'')?g.time_class:''))}${(TC[g.time_class]||/^[a-z]/i.test(g.time_class||''))&&g.opening?'<br>':''}${esc((g.opening||'').slice(0,46))}</td>
   <td style="padding:9px 6px" class="small">${bl}</td>
   <td style="padding:9px 6px;text-align:right">${act}</td></tr>`}).join('')+'</tbody>';
}
fetch('/api/ping').then(r=>r.json()).then(v=>{const el=$('verline');if(el)el.textContent='Versione '+v.version}).catch(()=>{});
async function checkUpd(){$('datamsg').innerHTML='<span class="muted">Controllo…</span>';const u=await ppUpdate(true);
 $('datamsg').innerHTML=!u?'<span class="muted">Non riesco a controllare adesso.</span>':u.available?'':u.error&&!u.latest?`<span class="muted">Non riesco a controllare: ${esc(u.error)}</span>`:'<span class="muted">Hai già l’ultima versione.</span>'}
async function restore(inp){const f=inp.files[0];inp.value='';if(!f)return;
 if(!confirm('Ripristinare i dati da «'+f.name+'»? Le partite, le analisi e le impostazioni attuali verranno sostituite (prima ne salvo una copia).'))return;
 $('datamsg').innerHTML='<span class="muted">Ripristino…</span>';
 const r=await fetch('/api/restore',{method:'POST',body:f}).then(r=>r.json()).catch(()=>({error:'invio non riuscito'}));
 if(r.error){$('datamsg').innerHTML=`<span style="color:#f08a83">${esc(r.error)}</span>`;return}
 $('datamsg').innerHTML=`<span style="color:#8fd18a">Ripristinati ${r.analyses} partite analizzate e i tuoi progressi.</span>`;setTimeout(()=>location.reload(),1500)}
async function saveCfg(){
 const b=document.querySelector('#setup .btn');b.disabled=true;
 const r=await fetch('/api/config',{method:'POST',body:JSON.stringify({chesscom:$('cc').value,lichess:$('li').value,depth:+$('dp').value,max_time:+$('mt').value})}).then(r=>r.json()).catch(()=>({error:'salvataggio non riuscito'}));
 b.disabled=false;
 if(r.error){$('datamsg').innerHTML=`<span style="color:#f08a83">${esc(r.error)}</span>`;return}
 $('datamsg').textContent='';$('setup').style.display='none'; load(true); loadHL();
}
for(const id of ['cc','li'])$(id).addEventListener('keydown',e=>{if(e.key==='Enter')saveCfg()});
function miniBoard(fen,uci,flip,cls){const PM={};let s='';const XY=q=>{const f=q.charCodeAt(0)-97,r=+q[1]-1;return flip?[(7-f)*60,r*60]:[f*60,(7-r)*60]};
 for(let r=0;r<8;r++)for(let f=0;f<8;f++)s+=`<rect x="${f*60}" y="${r*60}" width="60" height="60" fill="${(r+f)%2?'#7f97aa':'#e6e1d3'}"/>`;
 const col=CLS[cls]?CLS[cls][1]:'#d3a54a';
 for(const q of [uci.slice(0,2),uci.slice(2,4)]){const [x,y]=XY(q);s+=`<rect x="${x}" y="${y}" width="60" height="60" fill="${col}" opacity=".45"/>`}
 fen.split(' ')[0].split('/').forEach((row,ri)=>{let fi=0;for(const ch of row){if(/\d/.test(ch)){fi+=+ch;continue}
  const q='abcdefgh'[fi]+(8-ri),[x,y]=XY(q);s+=`<image href="/pieces/${(ch===ch.toUpperCase()?'w':'b')+ch.toUpperCase()}.svg" x="${x}" y="${y}" width="60" height="60"/>`;fi++}});
 const [x1,y1]=XY(uci.slice(0,2)),[x2,y2]=XY(uci.slice(2,4)),ax=x1+30,ay=y1+30,bx=x2+30,by=y2+30,L=Math.hypot(bx-ax,by-ay),ux=(bx-ax)/L,uy=(by-ay)/L,ex=bx-ux*18,ey=by-uy*18;
 s+=`<g opacity=".9"><line x1="${ax}" y1="${ay}" x2="${ex}" y2="${ey}" stroke="${col}" stroke-width="12" stroke-linecap="round"/><polygon points="${bx},${by} ${ex-uy*18},${ey+ux*18} ${ex+uy*18},${ey-ux*18}" fill="${col}"/></g>`;
 return `<svg class="mb" viewBox="0 0 480 480" aria-hidden="true">${s}</svg>`}
async function loadHL(){const el=$('hl');let r;try{r=await fetch('/api/highlight').then(r=>r.json())}catch(e){return}
 const m=r.move;if(!m){el.hidden=true;return}
 const no=m.color==='white'?`${m.move_no}.`:`${m.move_no}…`;
 el.innerHTML=`${miniBoard(m.fen,m.uci,m.color==='black',m.cls)}<div class="t"><div class="k">La tua mossa più bella</div>
  <div class="m">${icon(m.cls,24)}<span>${no}${fig(esc(m.san))}</span></div>
  <div class="muted small">${CLS[m.cls][2]} contro ${esc(m.opponent||'?')}${m.date?' · '+fmtDate(m.date):''}</div>
  <a class="btn sm" style="margin-top:12px" href="/game/${encodeURIComponent(m.game_id)}#ply=${m.ply}">{{i:play}} Rivedila</a></div>`;
 el.hidden=false}
fetch('/api/ping').then(r=>r.json()).then(v=>{if(v.desktop){const c=$('bmcard');if(c)c.style.display='none'}}).catch(()=>{});
loadHL();
async function batch(){
 const r=await fetch('/api/analyze_batch',{method:'POST',body:JSON.stringify({n:20})}).then(r=>r.json());
 $('q').textContent=r.queued?`${r.queued} partite in coda`:'Tutte le partite recenti sono già analizzate'; load(false);
}
async function imp(){
 const t=$('imp').value.trim(); if(!t) return;
 const r=await fetch('/api/import',{method:'POST',body:JSON.stringify({text:t})}).then(r=>r.json());
 if(r.error){$('msg').innerHTML=`<div class="err">${esc(r.error)}</div>`;return}
 location='/game/'+encodeURIComponent(r.id);
}
load(false);
"""

HOME_HTML = _page("PostPartita", "home", HOME_BODY, HOME_JS)

# =================================================================== GAME

GAME_BODY = r"""
<style>
.gl{display:grid;grid-template-columns:minmax(0,560px) minmax(0,1fr);gap:20px;align-items:start}
@media(max-width:960px){.gl{grid-template-columns:1fr}}
.boardwrap{display:flex;gap:8px}
.evalbar{width:26px;border-radius:4px;overflow:hidden;background:#2a313c;position:relative;display:flex;flex-direction:column}
.evalbar .w{background:#ece8de;transition:height .25s;margin-top:auto}
.evalbar .lbl{position:absolute;left:0;right:0;text-align:center;font-size:10px;font-weight:700}
#board{width:100%;display:block;border-radius:4px;user-select:none;touch-action:none;cursor:pointer}
.ctrl{display:flex;gap:6px;margin-top:10px;justify-content:center}
.ctrl button{background:#2b333f;color:#e7eaee;border:0;border-radius:6px;padding:9px 0;width:64px;font-size:17px;cursor:pointer}
.ctrl button:hover{background:#3a4452}
.players{display:flex;justify-content:space-between;align-items:center;margin:6px 0;font-weight:600}
.acc{display:flex;gap:12px} .acc .card{flex:1;text-align:center;padding:12px}
.acc b{display:block;font-size:30px;line-height:1.1}
.info{min-height:96px}
.info .t{display:flex;align-items:center;gap:10px;font-size:17px;font-weight:700}
.moves{max-height:340px;overflow:auto} .moves td{padding:3px 6px} .moves td.n{color:#8f99a6;width:34px}
.mv{cursor:pointer;border-radius:4px;padding:2px 6px;display:inline-flex;align-items:center;gap:5px}
.mv:hover{background:#2b333f} .mv.on{background:#3a4452;color:#fff}
.km{display:flex;gap:10px;align-items:flex-start;padding:8px;border-radius:6px;cursor:pointer;border-left:4px solid}
.km:hover{background:#262d38}
.ct th,.ct td{padding:3px 6px;text-align:center} .ct th.l{text-align:left;font-weight:500;color:#b6bec8}
#graph{width:100%;height:110px;display:block;border-radius:6px;cursor:pointer}
.prog{height:10px;background:#2b333f;border-radius:5px;overflow:hidden} .prog div{height:100%;background:var(--acc);transition:width .3s}
</style>
<div class="wrap" id="root"><div class="card"><h1>Analisi in corso…</h1><p class="muted" id="pmsg">Stockfish sta guardando la partita.</p><div class="prog"><div id="pbar" style="width:0%"></div></div></div></div>
"""

GAME_JS = r"""
const gid=decodeURIComponent(location.pathname.slice(6));
let G,A,ply=0,flip=false,V=null,LEG={fen:null,moves:{}},LEGP=null,sel=null,drag=null,pdown=false;
async function poll(){
 const r=await fetch('/api/analysis/'+encodeURIComponent(gid)).then(r=>r.json());
 const st=r.status||{};
 if(!r.game){document.getElementById('root').innerHTML='<div class="err">Partita non trovata. <a href="/">Torna alle partite</a></div>';return}
 if(st.state==='error'){document.getElementById('root').innerHTML=`<div class="err">Errore durante l'analisi: ${esc(st.error)}</div><a class="btn" href="/">Torna alle partite</a>`;return}
 if(r.analysis&&st.state!=='running'&&st.state!=='queued'){G=r.game;A=r.analysis;init();return}
 const p=Math.round((st.progress||0)*100);
 document.getElementById('pbar').style.width=p+'%';
 document.getElementById('pmsg').textContent=st.state==='queued'?'In coda…':`Stockfish sta analizzando… ${p}%`;
 setTimeout(poll,600);
}
function init(){
 flip=G.my_color==='black';
 const me=G.my_color, res=RES[G.my_result];
 const sw=A.summary.white, sb=A.summary.black;
 const rows=ORDER.map(k=>`<tr><th class="l">${CLS[k][2]}</th><td style="color:${CLS[k][1]};font-weight:700">${sw.counts[k]}</td><td>${icon(k,20)}</td><td style="color:${CLS[k][1]};font-weight:700">${sb.counts[k]}</td></tr>`).join('');
 const site=G.site==='lichess'?'Lichess':G.site==='chess.com'?'chess.com':'';
 document.getElementById('root').innerHTML=`
 <div style="display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:10px;margin-bottom:14px">
  <div><h1>${esc(G.white)} – ${esc(G.black)} ${res?`<span class="pill ${res[1]}" style="vertical-align:middle">${res[2]}</span>`:''}</h1>
  <div class="muted">${esc(G.opening||'')} · ${esc(TC[G.time_class]||G.time_class||'')} · ${fmtDate(G.end_time)} ${G.url?`· <a href="${esc(G.url)}" target="_blank" rel="noopener">apri su ${site||'sito'}</a>`:''}</div></div>
  <div style="display:flex;gap:8px"><a class="btn gray sm" href="/">{{i:back}} Partite</a><button class="btn gray sm" onclick="reanalyse()">{{i:refresh}} Rianalizza</button></div>
 </div>
 <div class="gl">
  <div>
   <div class="players" id="ptop"></div>
   <div class="boardwrap"><div class="evalbar" id="eb"><div class="w" id="ebw"></div><div class="lbl" id="ebl"></div></div><svg id="board" viewBox="0 0 480 480"></svg></div>
   <div class="players" id="pbot"></div>
   <div class="ctrl"><button onclick="go(0)" title="Inizio">{{i:first}}</button><button onclick="step(-1)" title="Indietro">{{i:prev}}</button><button onclick="step(1)" title="Avanti">{{i:next}}</button><button onclick="go(A.moves.length)" title="Fine">{{i:last}}</button><button onclick="flip=!flip;draw()" title="Gira la scacchiera">{{i:flip}}</button><button id="snd" onclick="toggleSound()" title="Suoni"></button></div>
   <button class="btn cont" id="contbtn" onclick="continueHere()">{{i:play}} Continua da qui contro Stockfish</button>
   <div class="card" id="varbox" style="margin-top:14px;display:none"></div>
   <div class="card info" style="margin-top:14px" id="info"></div>
  </div>
  <div>
   <div class="acc"><div class="card" ${me==='white'?'style="outline:1.5px solid var(--acc)"':''}><span class="muted small">${esc(G.white)}</span><b style="color:${accColor(sw.accuracy)}">${sw.accuracy??'–'}</b><span class="muted small">accuratezza</span></div>
   <div class="card" ${me==='black'?'style="outline:1.5px solid var(--acc)"':''}><span class="muted small">${esc(G.black)}</span><b style="color:${accColor(sb.accuracy)}">${sb.accuracy??'–'}</b><span class="muted small">accuratezza</span></div></div>
   <div class="card" style="margin-top:14px"><svg id="graph" viewBox="0 0 1000 110" preserveAspectRatio="none"></svg></div>
   <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:14px">
    <div class="card"><h2>Riepilogo</h2><table class="ct"><thead><tr><th></th><th class="small">Bianco</th><th></th><th class="small">Nero</th></tr></thead><tbody>${rows}</tbody></table></div>
    <div class="card"><h2>Momenti chiave</h2><div id="keys" style="max-height:360px;overflow:auto"></div></div>
   </div>
   <div class="card" style="margin-top:14px"><h2>Mosse</h2><div class="moves"><table id="ml"></table></div></div>
  </div>
 </div>`;
 const pl=(c)=>`<span>${c==='white'?'○':'●'} ${esc(c==='white'?G.white:G.black)} <span class="muted small">${esc((c==='white'?G.white_elo:G.black_elo)||'')}</span></span><span class="muted small" id="clk-${c}"></span>`;
 window.PL=pl;
 // key moments
 document.getElementById('keys').innerHTML=A.key.length?A.key.map(i=>{const m=A.moves[i];const mine=m.color===me;
  return `<div class="km" style="border-left-color:${CLS[m.cls][1]}" onclick="go(${i+1})">${icon(m.cls,24)}<div><b>${Math.ceil(m.ply/2)}${m.color==='white'?'.':'...'} ${fig(m.san)}</b> <span class="muted small">${mine?'tu':'avversario'}</span>${(m.tactic||m.missed||m.found)?` <span class="tag">${esc((m.tactic||m.missed||m.found).label)}</span>`:''}<div class="small muted">${esc(m.explain)}</div></div></div>`}).join(''):'<p class="muted">Partita tranquilla, nessun momento decisivo.</p>';
 // move list
 let h='';for(let i=0;i<A.moves.length;i+=2){const w=A.moves[i],b=A.moves[i+1];
  const cell=(m,k)=>m?`<span class="mv" id="mv${k}" onclick="go(${k})">${icon(m.cls,16)} ${fig(m.san)}</span>`:'';
  h+=`<tr><td class="n">${i/2+1}.</td><td>${cell(w,i+1)}</td><td>${cell(b,i+2)}</td></tr>`}
 document.getElementById('ml').innerHTML=h;
 drawGraph();
 document.getElementById('graph').onclick=e=>{const r=e.currentTarget.getBoundingClientRect();go(Math.round((e.clientX-r.left)/r.width*A.moves.length))};
 document.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')step(-1);else if(e.key==='ArrowRight')step(1);else if(e.key==='Home')go(0);else if(e.key==='End')go(A.moves.length);else if(e.key==='Escape')exitVar()});
 bindBoard();
 const first=A.key.find(i=>A.moves[i].color===me);
 go(+(new URLSearchParams(location.hash.slice(1)).get('ply')||0));setSndBtn();
}
function go(p){const prev=V?-1:ply;V=null;sel=null;drag=null;ply=Math.max(0,Math.min(A.moves.length,p));draw();if(ply!==prev&&ply>0)playMove(A.moves[ply-1])}
function step(d){if(!V){go(ply+d);return}const n=V.idx+d;if(n<0){exitVar();return}if(n>V.moves.length)return;V.idx=n;sel=null;draw();if(n>0)playMove(V.moves[n-1]);else if(V.base>0)playMove(A.moves[V.base-1])}
const bp=()=>V?V.base:ply;
function curFen(){return V&&V.idx>0?V.moves[V.idx-1].fen:A.fens[bp()]}
function curMove(){if(V&&V.idx>0)return V.moves[V.idx-1];const b=bp();return b?A.moves[b-1]:null}
// ---- try your own moves
async function post(u,b){return fetch(u,{method:'POST',body:JSON.stringify(b)}).then(r=>r.json())}
function ensureLegal(){const f=curFen();if(LEG.fen===f)return Promise.resolve();if(LEGP&&LEGP.fen===f)return LEGP.p;
 const p=post('/api/legal',{fen:f}).then(r=>{if(curFen()===f)LEG={fen:f,moves:r.moves||{}}});LEGP={fen:f,p};return p}
function sqAt(e){const b=document.getElementById('board').getBoundingClientRect();const fx=Math.floor((e.clientX-b.left)/b.width*8),ry=Math.floor((e.clientY-b.top)/b.height*8);
 if(fx<0||fx>7||ry<0||ry>7)return null;return 'abcdefgh'[flip?7-fx:fx]+(flip?ry+1:8-ry)}
function svgPt(e){const b=document.getElementById('board').getBoundingClientRect();return [(e.clientX-b.left)/b.width*480,(e.clientY-b.top)/b.height*480]}
function pick(from,to){const l=(LEG.moves[from]||[]).filter(u=>u.slice(2,4)===to);return l.find(u=>u.length===5&&u[4]==='q')||l[0]||null}
function bindBoard(){const bd=document.getElementById('board');
 bd.addEventListener('pointerdown',async e=>{e.preventDefault();pdown=true;ac();const sq=sqAt(e);if(!sq)return;if(LEG.fen!==curFen())await ensureLegal();
  if(sel&&sq!==sel){const u=pick(sel,sq);if(u){sel=null;tryMove(u);return}}
  const was=sel;
  if(LEG.moves[sq]){sel=sq;if(pdown){drag={from:sq,was,moved:false,pt:svgPt(e)};try{bd.setPointerCapture(e.pointerId)}catch(_){}}}else sel=null;
  draw()});
 bd.addEventListener('pointermove',e=>{if(!drag||!pdown)return;drag.moved=true;drag.pt=svgPt(e);draw()});
 bd.addEventListener('pointerup',e=>{pdown=false;if(!drag)return;const d=drag;drag=null;
  if(d.moved){const sq=sqAt(e);const u=sq&&sq!==d.from?pick(d.from,sq):null;if(u){sel=null;tryMove(u);return}}
  else if(d.was===d.from)sel=null;
  draw()});
}
async function tryMove(u){
 if(!V){const nx=A.moves[ply];if(nx&&nx.uci===u){go(ply+1);return}V={base:ply,moves:[],idx:0}}
 else if(V.idx===0){const nx=A.moves[V.base];if(nx&&nx.uci===u){go(V.base+1);return}}
 const before=curFen();const r=await post('/api/play',{fen:before,uci:u});if(r.error)return;
 V.moves=V.moves.slice(0,V.idx);const mv={fen:r.fen,san:r.san,uci:u,color:r.color,num:r.num,pending:true};
 V.moves.push(mv);V.idx=V.moves.length;LEG={fen:r.fen,moves:r.legal||{}};playMove(mv);draw();
 const ev=await post('/api/eval',{fen:r.fen,prev:before,uci:u});
 if(ev.error){mv.pending=false;mv.cls=null;mv.explain=ev.error}else Object.assign(mv,ev,{pending:false});
 if(curMove()===mv){draw();if(['brilliant','blunder'].includes(mv.cls))playMove({san:'',cls:mv.cls})}else renderVar();
}
function continueHere(){
 if(A.fens[0].split(' ')[0]!=='rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR'){alert('Questa partita non parte dalla posizione iniziale: non posso continuarla in Gioca.');return}
 const ucis=A.moves.slice(0,bp()).map(m=>m.uci).concat(V?V.moves.slice(0,V.idx).map(m=>m.uci):[]);
 const fen=curFen(),stm=fen.split(' ')[1]==='w'?'white':'black',n=+fen.split(' ')[5];
 const mine=G&&G.my_color;const col=mine||stm;
 const who=G?`${G.white} – ${G.black}`:'la partita';
 const title=`${who}, ${V&&V.idx>0?'tua variante, ':''}mossa ${n}${stm==='black'?' (muove il nero)':''}`;
 location.href='/gioca#'+new URLSearchParams({from:ucis.join(','),c:col,t:title}).toString()}
function exitVar(){if(!V)return;const b=V.base;V=null;sel=null;drag=null;ply=b;draw()}
function setVar(k){V.idx=k;sel=null;draw();if(k>0)playMove(V.moves[k-1])}
function renderVar(){const box=document.getElementById('varbox');if(!box)return;if(!V){box.style.display='none';return}box.style.display='block';
 const from=V.base?`dopo ${Math.ceil(V.base/2)}${V.base%2?'.':'...'} ${fig(A.moves[V.base-1].san)}`:'dalla posizione iniziale';
 const items=V.moves.map((mv,k)=>{const n=mv.color==='white'?`${mv.num}.`:(k===0?`${mv.num}...`:'');
  return `${n?`<span class="muted small">${n}</span> `:''}<span class="mv${V.idx===k+1?' on':''}" onclick="setVar(${k+1})">${mv.cls?icon(mv.cls,16):''} ${fig(mv.san)}</span>`}).join(' ');
 box.innerHTML=`<div style="display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:8px"><h2 style="margin:0">Variante ${from}</h2><button class="btn gray sm" onclick="exitVar()">{{i:x}} Torna alla partita</button></div><div style="line-height:2">${items||'<span class="muted small">Muovi un pezzo sulla scacchiera.</span>'}</div>`}
function varInfo(info,m){const head=`${m.num}${m.color==='white'?'.':'...'} ${fig(m.san)}`;
 if(m.pending){info.innerHTML=`<div class="t"><span>${head}</span><span class="muted small" style="margin-left:auto">Stockfish sta valutando…</span></div>`;return}
 if(!m.cls){info.innerHTML=`<div class="t"><span>${head}</span></div><p class="muted">${esc(m.explain||'')}</p>`;return}
 const [sym,col,lab]=CLS[m.cls];
 info.innerHTML=`<div class="t">${icon(m.cls,28)}<span>${head}</span><span style="color:${col}">${lab}</span><span class="muted small" style="margin-left:auto">${esc(m.eval_str)}</span></div>
 <p style="margin:8px 0 4px">${esc(m.explain)}</p>
 <div class="muted small">Mossa di prova${m.next_line?` · Stockfish ora gioca: <b style="color:#e7eaee">${fig(esc(m.next_line))}</b>`:''}</div>`}
window.onSoundOn=()=>{const m=curMove();if(m)playMove(m)};
function tacHtml(m){const r=[];if(m.tactic)r.push(['bad','{{i:alert}}','Concedi: '+m.tactic.label+(m.tactic.punished?', e l’avversario l’ha sfruttato':''),m.tactic.text]);
 if(m.missed)r.push(['miss','{{i:search}}','Ti è sfuggito: '+m.missed.label,m.missed.text]);if(m.found)r.push(['good','{{i:target}}','Trovato: '+m.found.label,m.found.text]);
 return r.map(x=>`<div class="tacbox ${x[0]}"><div class="th">${x[1]}${esc(x[2])}</div><div>${esc(x[3])}</div></div>`).join('')}
function sqXY(s){const f=s.charCodeAt(0)-97,r=+s[1]-1;return flip?[(7-f)*60,r*60]:[f*60,(7-r)*60]}
function draw(){
 const fen=curFen().split(' ')[0],m=curMove(),PM={};
 let s='';
 for(let r=0;r<8;r++)for(let f=0;f<8;f++){const light=(r+f)%2===0;s+=`<rect x="${f*60}" y="${r*60}" width="60" height="60" fill="${light?'#e6e1d3':'#7f97aa'}"/>`}
 for(let i=0;i<8;i++){const file='abcdefgh'[flip?7-i:i],rank=flip?i+1:8-i;
  s+=`<text x="${i*60+52}" y="476" font-size="11" font-weight="700" fill="${i%2?'#e6e1d3':'#7f97aa'}">${file}</text><text x="3" y="${i*60+13}" font-size="11" font-weight="700" fill="${i%2?'#7f97aa':'#e6e1d3'}">${rank}</text>`}
 if(m){const col=m.cls?CLS[m.cls][1]:'#e9c46a';for(const sq of [m.uci.slice(0,2),m.uci.slice(2,4)]){const [x,y]=sqXY(sq);s+=`<rect x="${x}" y="${y}" width="60" height="60" fill="${col}" opacity=".45"/>`}}
 if(sel){const [x,y]=sqXY(sel);s+=`<rect x="${x}" y="${y}" width="60" height="60" fill="#e9c46a" opacity=".7"/>`}
 const rows=fen.split('/');
 rows.forEach((row,ri)=>{let fi=0;for(const ch of row){if(/\d/.test(ch)){fi+=+ch;continue}
  const sq='abcdefgh'[fi]+(8-ri),[x,y]=sqXY(sq),white=ch===ch.toUpperCase();PM[sq]=(white?'w':'b')+ch.toUpperCase();
  if(drag&&drag.moved&&sq===drag.from){fi++;continue}
  s+=`<image href="/pieces/${white?'w':'b'}${ch.toUpperCase()}.svg" x="${x}" y="${y}" width="60" height="60"/>`;fi++}});
 if(sel&&LEG.fen===curFen()){for(const t of new Set((LEG.moves[sel]||[]).map(u=>u.slice(2,4)))){const [x,y]=sqXY(t);
  s+=PM[t]?`<circle cx="${x+30}" cy="${y+30}" r="26" fill="none" stroke="rgba(0,0,0,.2)" stroke-width="6"/>`:`<circle cx="${x+30}" cy="${y+30}" r="10" fill="rgba(0,0,0,.2)"/>`}}
 if(drag&&drag.moved&&PM[drag.from])s+=`<image href="/pieces/${PM[drag.from]}.svg" x="${drag.pt[0]-33}" y="${drag.pt[1]-33}" width="66" height="66"/>`;
 if(m&&m.best_uci&&m.best_uci!==m.uci&&['good','inaccuracy','mistake','miss','blunder'].includes(m.cls)){
  const [x1,y1]=sqXY(m.best_uci.slice(0,2)),[x2,y2]=sqXY(m.best_uci.slice(2,4));
  const ax=x1+30,ay=y1+30,bx=x2+30,by=y2+30,L=Math.hypot(bx-ax,by-ay),ux=(bx-ax)/L,uy=(by-ay)/L;
  const ex=bx-ux*16,ey=by-uy*16;
  s+=`<g opacity=".82"><line x1="${ax}" y1="${ay}" x2="${ex}" y2="${ey}" stroke="#81b64c" stroke-width="11" stroke-linecap="round"/><polygon points="${bx},${by} ${ex-uy*16},${ey+ux*16} ${ex+uy*16},${ey-ux*16}" fill="#81b64c"/></g>`}
 if(m&&m.cls){const [x,y]=sqXY(m.uci.slice(2,4));const [sym,col]=CLS[m.cls];
  s+=`<circle cx="${x+52}" cy="${y+8}" r="12" fill="${col}" stroke="#fff" stroke-width="1.5"/><text x="${x+52}" y="${y+12.5}" text-anchor="middle" font-size="${sym.length>1&&/^[!?]+$/.test(sym)?11:12}" font-weight="800" fill="#fff">${sym}</text>`}
 document.getElementById('board').innerHTML=s;
 // eval bar
 let wp=m?m.wp_white:A.start_wp,es=m?m.eval_str:'0.0';if(wp==null){wp=window._lastWp??50;es='…'}window._lastWp=wp;
 const eb=document.getElementById('eb');eb.style.flexDirection=flip?'column-reverse':'column';
 const w=document.getElementById('ebw');w.style.height=wp+'%';w.style.marginTop=flip?'0':'auto';w.style.marginBottom=flip?'auto':'0';
 const l=document.getElementById('ebl');l.textContent=es.replace('+','');
 const whiteAhead=wp>=50;l.style.color=whiteAhead?'#1f242d':'#ece8de';
 l.style.top=(whiteAhead!==flip)?'auto':'4px';l.style.bottom=(whiteAhead!==flip)?'4px':'auto';
 // players + clocks
 const top=flip?'white':'black',bot=flip?'black':'white';
 document.getElementById('ptop').innerHTML=PL(top);document.getElementById('pbot').innerHTML=PL(bot);
 for(const c of ['white','black']){let last=null;for(let i=bp()-1;i>=0;i--)if(A.moves[i].color===c&&A.moves[i].clock!=null){last=A.moves[i].clock;break}
  const el=document.getElementById('clk-'+c);if(el&&last!=null){const t=Math.round(last);el.textContent=`${Math.floor(t/60)}:${String(t%60).padStart(2,'0')}`}}
 // info
 const info=document.getElementById('info');
 if(V&&V.idx>0) varInfo(info,m);
 else if(!m) info.innerHTML='<div class="muted">Posizione iniziale. Usa le frecce ← → oppure clicca su una mossa o sul grafico. Puoi anche muovere i pezzi per provare le tue idee.</div>';
 else{const [sym,col,lab]=CLS[m.cls];const mine=m.color===G.my_color;
  info.innerHTML=`<div class="t">${icon(m.cls,28)}<span>${Math.ceil(m.ply/2)}${m.color==='white'?'.':'...'} ${fig(m.san)}</span><span style="color:${col}">${lab}</span><span class="muted small" style="margin-left:auto">${esc(m.eval_str)}</span></div>
  <p style="margin:8px 0 4px">${esc(m.explain)}</p>${tacHtml(m)}
  <div class="muted small" style="margin-top:6px">${mine?'La tua mossa':'Mossa dell’avversario'}${m.spent!=null?` · pensata ${m.spent<60?Math.round(m.spent)+' s':Math.floor(m.spent/60)+' min '+Math.round(m.spent%60)+' s'}`:''}${m.pressure?' · <span style="color:#f7c045">poco tempo</span>':''}</div>`}
 document.querySelectorAll('.mv.on').forEach(e=>e.classList.remove('on'));
 const cur=document.getElementById('mv'+bp());if(cur){cur.classList.add('on');const box=cur.closest('.moves');
  const top=cur.offsetTop-box.offsetTop;if(top<box.scrollTop||top>box.scrollTop+box.clientHeight-30)box.scrollTop=top-box.clientHeight/2}
 drawGraph();renderVar();ensureLegal();
}
function drawGraph(){
 const n=A.moves.length,W=1000,H=110;const wp=[A.start_wp,...A.moves.map(m=>m.wp_white)];
 const xs=wp.map((_,i)=>n?i*W/n:0),ys=wp.map(v=>H-(v/100)*H);
 let pts=xs.map((x,i)=>`${x.toFixed(1)},${ys[i].toFixed(1)}`).join(' ');
 let s=`<rect width="${W}" height="${H}" fill="#2a313c"/><polygon points="0,${H} ${pts} ${W},${H}" fill="#ece8de"/><line x1="0" y1="${H/2}" x2="${W}" y2="${H/2}" stroke="#8f99a6" stroke-dasharray="4 4"/>`;
 s+=`<line x1="${xs[bp()]}" y1="0" x2="${xs[bp()]}" y2="${H}" stroke="#d3a54a" stroke-width="2"/>`;
 A.moves.forEach((m,i)=>{if(['brilliant','great','miss','mistake','blunder'].includes(m.cls))s+=`<circle cx="${xs[i+1]}" cy="${ys[i+1]}" r="${m.cls==='mistake'?5:7}" fill="${CLS[m.cls][1]}" stroke="#1f242d" stroke-width="2"/>`});
 document.getElementById('graph').innerHTML=s;
}
async function reanalyse(){await fetch('/api/analyze',{method:'POST',body:JSON.stringify({id:gid,force:true})});location.reload()}
poll();
"""

GAME_HTML = _page("Analisi partita · PostPartita", "", GAME_BODY, SOUND_JS + GAME_JS)

# =================================================================== STATS

STATS_BODY = r"""
<style>
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
.cards .card{text-align:center} .cards b{display:block;font-size:28px;line-height:1.15}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px} @media(max-width:900px){.g2{grid-template-columns:1fr}}
.bar{display:flex;align-items:center;gap:10px;margin:7px 0} .bar .lb{width:130px;flex:none} .bar .tr{flex:1;background:#2b333f;border-radius:5px;height:20px;overflow:hidden}
.bar .fl{height:100%;border-radius:5px} .bar .v{width:120px;flex:none;text-align:right;font-variant-numeric:tabular-nums}
.ins li{margin:8px 0;padding-left:4px} .ins{margin:0;padding-left:20px}
.ot th,.ot td{padding:7px 6px;text-align:right;border-top:1px solid #2b333f} .ot th{color:#8f99a6;font-weight:600;font-size:13px;border-top:0} .ot td:first-child,.ot th:first-child{text-align:left}
</style>
<div class="wrap" id="root"><div class="card muted">Calcolo le statistiche…</div></div>
"""

STATS_JS = r"""
const PH={opening:'Apertura',middlegame:'Mediogioco',endgame:'Finale'};
const PC={pedone:pimg('w','P')+' Pedone',cavallo:pimg('w','N')+' Cavallo',alfiere:pimg('w','B')+' Alfiere',torre:pimg('w','R')+' Torre',donna:pimg('w','Q')+' Donna',re:pimg('w','K')+' Re'};
const n1=x=>x==null?'–':String(x).replace('.',',');
function bar(label,val,max,color,txt){const w=max?Math.max(2,100*(val||0)/max):0;
 return `<div class="bar"><span class="lb">${label}</span><div class="tr"><div class="fl" style="width:${w}%;background:${color}"></div></div><span class="v">${txt}</span></div>`}
async function main(){
 const s=await fetch('/api/stats').then(r=>r.json());const root=document.getElementById('root');
 if(!s.games){root.innerHTML=`<div class="card"><h1>Ancora niente statistiche</h1><p class="muted">Analizza qualche partita: dalla pagina <a href="/">Partite</a> premi “Analizza le ultime 20”.</p></div>`;return}
 const rec=s.record;
 let h=`<h1 style="margin-bottom:14px">Le tue statistiche <span class="muted" style="font-size:16px;font-weight:400">su ${s.games} partite analizzate</span></h1>
 <div class="cards">
  <div class="card"><b style="color:${accColor(s.acc)}">${n1(s.acc)}</b><span class="muted small">accuratezza media</span></div>
  <div class="card"><b>${n1(s.opp_acc)}</b><span class="muted small">accuratezza avversari</span></div>
  <div class="card"><b>${s.score}%</b><span class="muted small">punti · ${rec.win}V ${rec.draw}P ${rec.loss}S</span></div>
  <div class="card"><b style="color:#ca3431">${n1(s.blunders_per_game)}</b><span class="muted small">errori gravi a partita</span></div>
  <div class="card"><b style="color:#ee6b55">${n1(s.misses_per_game)}</b><span class="muted small">occasioni perse a partita</span></div>
 </div>
 <div class="card" style="margin-top:16px;border-left:3px solid var(--acc)"><h2>Cosa dicono i numeri</h2><ul class="ins">${s.insights.map(t=>`<li>${esc(t)}</li>`).join('')}</ul></div>
 ${(()=>{const T=s.tactics||{rows:[]};if(!T.rows.length)return '';
  const mx=Math.max(...T.rows.map(r=>r.allowed+r.missed+r.found),1);
  return `<div class="card" style="margin-top:16px"><h2>Tattiche</h2>
  <p class="muted small" style="margin-top:0">Per ogni tema: quante volte l’hai <b style="color:#ee6b55">concesso</b> all’avversario con un tuo errore, quante volte ti è <b style="color:#f7c045">sfuggito</b> quando era la mossa migliore, quante volte l’hai <b style="color:#81b64c">trovato</b> dopo un errore avversario.</p>
  <div style="overflow-x:auto"><table class="ot"><thead><tr><th>Tema</th><th>Concesso</th><th>di cui sfruttato</th><th>Sfuggito</th><th>Trovato</th><th>% trovati</th></tr></thead><tbody>
  ${T.rows.map(r=>`<tr><td>${esc(r.label)}</td><td style="color:#ee6b55">${r.allowed}</td><td>${r.punished}</td><td style="color:#f7c045">${r.missed}</td><td style="color:#81b64c">${r.found}</td><td style="font-weight:700;color:${r.found_rate==null?'#8f99a6':r.found_rate>=60?'#81b64c':r.found_rate>=35?'#f7c045':'#ca3431'}">${r.found_rate==null?'–':r.found_rate+'%'}</td></tr>`).join('')}
  </tbody></table></div><div style="margin-top:12px"><a class="btn sm" href="/puzzle">{{i:puzzle}} Allenati con i puzzle dai tuoi errori</a></div></div>`})()}
 <div class="card" style="margin-top:16px"><h2>Accuratezza partita per partita</h2><svg id="trend" viewBox="0 0 1000 200" style="width:100%;height:200px"></svg>
  <div class="muted small">Ogni punto è una partita (verde vittoria, rosso sconfitta, grigio patta); la linea è la media mobile su 5 partite. Clicca un punto per aprirla.</div></div>
 <div class="card" style="margin-top:16px"><h2>Aperture</h2><table class="ot"><thead><tr><th>Apertura</th><th>Colore</th><th>Partite</th><th>Punti</th><th>Accuratezza</th><th>Errori gravi / partita</th></tr></thead><tbody>
 ${s.openings.slice(0,15).map(o=>`<tr><td>${esc(o.opening)}</td><td>${o.color==='white'?'○ Bianco':'● Nero'}</td><td>${o.games}</td><td>${o.score}%</td><td style="color:${accColor(o.acc)};font-weight:700">${n1(o.acc)}</td><td>${n1(o.blunders_per_game)}</td></tr>`).join('')}</tbody></table></div>
 <div class="g2">
  <div class="card"><h2>Fasi della partita</h2>${s.phases.map(p=>bar(PH[p.phase],p.acc,100,accColor(p.acc),`${n1(p.acc)} acc.`)).join('')}
   <div style="height:8px"></div>${(()=>{const mx=Math.max(...s.phases.map(p=>p.errors_per_100||0));return s.phases.map(p=>bar(PH[p.phase],p.errors_per_100,mx,'#e58f2a',`${n1(p.errors_per_100)} err./100`)).join('')})()}
   <p class="muted small">Errori = errori, errori gravi e occasioni perse, ogni 100 mosse.</p></div>
  <div class="card"><h2>Pressione del tempo</h2>${(()=>{const p=s.pressure;if(!p.moves_pressure&&!p.moves_calm)return '<p class="muted">Nessun dato sul tempo (servono partite con l’orologio).</p>';
   const mx=Math.max(p.err_pressure||0,p.err_calm||0);
   return bar('Tempo normale',p.err_calm,mx,'#81b64c',`${n1(p.err_calm)} err./100`)+bar('Poco tempo',p.err_pressure,mx,'#ca3431',`${n1(p.err_pressure)} err./100`)+
   `<p class="muted small">“Poco tempo” = meno di 20 secondi o del 10% del tempo iniziale (${p.moves_pressure} mosse).</p>`+
   (s.speed.errors_with_clock?`<p>Il <b>${Math.round(s.speed.share_fast_errors||0)}%</b> dei tuoi errori è giocato in meno di 3 secondi (contro il ${Math.round(s.speed.share_fast_moves||0)}% di tutte le mosse). Tempo medio sugli errori: <b>${n1(s.speed.avg_time_errors)} s</b>, sulle altre mosse: ${n1(s.speed.avg_time_all)} s.</p>`:'')})()}</div>
  <div class="card"><h2>Quando sbagli (numero di mossa)</h2>${(()=>{const mx=Math.max(...s.move_hist.map(b=>b.rate||0));return s.move_hist.map(b=>bar('Mosse '+b.range,b.rate,mx,'#f7c045',`${n1(b.rate)}/100 · ${b.errors}`)).join('')})()}
   <p class="muted small">Errori ogni 100 mosse giocate in quella parte della partita (e numero totale).</p></div>
  <div class="card"><h2>Con quale pezzo sbagli</h2>${s.pieces.length?(()=>{const mx=Math.max(...s.pieces.map(p=>p.share||0));return s.pieces.map(p=>bar(PC[p.piece]||p.piece,p.share,mx,'#ee6b55',`${Math.round(p.share)}% · ${p.errors}`)).join('')})():'<p class="muted">Nessun errore registrato. Notevole!</p>'}</div>
  <div class="card"><h2>Per cadenza</h2><table class="ot"><thead><tr><th>Cadenza</th><th>Partite</th><th>Punti</th><th>Accuratezza</th></tr></thead><tbody>${s.time_classes.map(t=>`<tr><td>${esc(TC[t.time_class]||t.time_class)}</td><td>${t.games}</td><td>${t.score}%</td><td style="color:${accColor(t.acc)};font-weight:700">${n1(t.acc)}</td></tr>`).join('')}</tbody></table></div>
  <div class="card"><h2>Bianco o Nero</h2>${['white','black'].filter(c=>s.colors[c]).map(c=>bar(c==='white'?'○ Bianco':'● Nero',s.colors[c].acc,100,accColor(s.colors[c].acc),`${n1(s.colors[c].acc)} · ${s.colors[c].score}% punti`)).join('')}
   <p class="muted small">Accuratezza media nelle vittorie: <b>${n1(s.acc_wins)}</b> · nelle sconfitte: <b>${n1(s.acc_losses)}</b></p></div>
 </div>`;
 root.innerHTML=h;
 const T=s.trend,W=1000,H=200,n=T.length;const accs=T.map(t=>t.acc).filter(a=>a!=null);
 const lo=Math.max(0,Math.floor((Math.min(...accs)-5)/10)*10),hi=100;
 const x=i=>n>1?30+i*(W-50)/(n-1):W/2,y=a=>H-10-((Math.max(lo,a??lo)-lo)/(hi-lo))*(H-20);
 let g='';for(let v=lo;v<=hi;v+=10){g+=`<line x1="0" x2="${W}" y1="${y(v)}" y2="${y(v)}" stroke="#2b333f"/><text x="2" y="${y(v)-3}" font-size="11" fill="#8f99a6">${v}</text>`}
 const ma=T.map((_,i)=>{const w=T.slice(Math.max(0,i-4),i+1).map(t=>t.acc).filter(a=>a!=null);return w.length?w.reduce((a,b)=>a+b)/w.length:null});
 g+=`<polyline fill="none" stroke="#8fb4d9" stroke-width="2.5" points="${ma.map((v,i)=>v==null?'':`${x(i)},${y(v)}`).join(' ')}"/>`;
 T.forEach((t,i)=>{const c=t.res==='win'?'#81b64c':t.res==='loss'?'#ca3431':'#8f99a6';
  g+=`<a href="/game/${encodeURIComponent(t.id)}"><circle cx="${x(i)}" cy="${y(t.acc)}" r="5" fill="${c}"><title>${esc(t.label)} · ${t.acc}</title></circle></a>`});
 document.getElementById('trend').innerHTML=g;
}
main();
"""

STATS_HTML = _page("Statistiche · PostPartita", "stats", STATS_BODY, STATS_JS)

# =================================================================== OPENINGS

OPEN_BODY = r"""
<style>
.ogrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px}
.ocard{background:#1f242d;border-radius:10px;padding:14px 16px;cursor:pointer;border:2px solid transparent;display:flex;flex-direction:column;gap:6px}
.ocard:hover{border-color:#3a4452}
.ocard h3{margin:0;font-size:17px} .badge{display:inline-block;background:#ca3431;color:#fff;border-radius:6px;font-size:11px;font-weight:700;padding:2px 7px;margin-left:6px;vertical-align:middle}
.pbar{height:6px;background:#2b333f;border-radius:3px;overflow:hidden;margin-top:auto} .pbar div{height:100%;background:var(--acc)}
.obw{display:flex;gap:8px} .obw .evalbar{width:26px;border-radius:4px;overflow:hidden;background:#2a313c;position:relative;display:flex;flex-direction:column;flex:none}
.obw .evalbar .w{background:#ece8de;transition:height .25s} .obw .evalbar .lbl{position:absolute;left:0;right:0;text-align:center;font-size:10px;font-weight:700}
.ol{display:grid;grid-template-columns:minmax(0,560px) minmax(0,1fr);gap:20px;align-items:start} @media(max-width:960px){.ol{grid-template-columns:1fr}}
#oboard{width:100%;display:block;border-radius:4px;user-select:none;touch-action:none;cursor:pointer}
.ctrl{display:flex;gap:6px;margin-top:10px;justify-content:center;flex-wrap:wrap}
.ctrl button{background:#2b333f;color:#e7eaee;border:0;border-radius:6px;padding:9px 14px;font-size:16px;cursor:pointer;font-family:inherit}
.ctrl button:hover{background:#3a4452}
.tabs{display:flex;gap:6px;flex-wrap:wrap;margin:12px 0}
.tab{background:#2b333f;color:#e7eaee;border:0;border-radius:18px;padding:7px 14px;cursor:pointer;font:inherit;font-size:14px}
.tab.on{background:var(--acc);color:var(--acc-ink);font-weight:700}
.mode{display:inline-flex;background:#2b333f;border-radius:8px;overflow:hidden}
.mode button{background:none;border:0;color:#b6bec8;padding:8px 16px;font:inherit;font-weight:700;cursor:pointer}
.mode button.on{background:var(--acc);color:var(--acc-ink)}
.mlist{line-height:2.1} .mlist .mv{cursor:pointer;border-radius:4px;padding:2px 6px} .mlist .mv:hover{background:#2b333f} .mlist .mv.on{background:#3a4452;color:#fff}
.mlist .fut{color:#5b6573}
.note{font-size:16px;min-height:60px}
.mrow{display:flex;gap:10px;align-items:center;padding:8px 6px;border-top:1px solid #2b333f}
.erow{display:block;padding:7px 6px;border-top:1px solid #2b333f;color:#e7eaee;text-decoration:none} .erow:hover{background:#262d38;text-decoration:none}
details.card>summary{cursor:pointer;list-style:none} details.card>summary::-webkit-details-marker{display:none} details.card>summary:before{content:'▸ ';color:var(--acc)} details.card[open]>summary:before{content:'▾ '}
</style>
<div class="wrap" id="root"><div class="card muted">Caricamento…</div></div>
"""

OPEN_JS = r"""
const $=id=>document.getElementById(id);
let sideSel=null,LIB=null,O=null,L=0,mode='study',i=0,flipB=false,errs=0,errHere=0,busy=false,done=false,msg='',hint=null,flash=null;
let LEG={fen:null,moves:{}},sel=null,drag=null,pdown=false,PROG={},TOK=0,oEval=(()=>{try{return localStorage.getItem('pp_evalbar')!=='0'}catch(e){return true}})(),EVC={};
const SIDE={white:'col Bianco',black:'col Nero'};
async function post(u,b){return fetch(u,{method:'POST',body:JSON.stringify(b)}).then(r=>r.json())}
window.onhashchange=route;
async function route(){const m=location.hash.match(/^#\/o\/([\w-]+)(?:\/([\w-]+))?/);
 if(m){await openOpening(m[1],m[2]||0)}else{O=null;await catalog()}}
// ------------------------------------------------------------------ catalog
async function catalog(){
 LIB=await fetch('/api/openings').then(r=>r.json());const root=$('root');
 const weak=new Set(LIB.weak);
 const card=o=>{const n=o.lines.length,l=o.lines.filter(x=>x.learned).length;
  const my=o.mine?`<div class="small" style="color:#b6bec8">Le tue partite: ${o.mine.games} · ${o.mine.score}% punti${o.mine.acc!=null?` · acc. ${String(o.mine.acc).replace('.',',')}`:''}</div>`:'';
  return `<div class="ocard" onclick="location.hash='#/o/${o.id}'"><h3>${esc(o.name)}${weak.has(o.id)?'<span class="badge">da migliorare</span>':''}</h3>
  <div class="muted small">${esc(o.en)} · ${o.side==='white'?'○ Bianco':'● Nero'}</div><div class="small" style="color:#b6bec8">${esc(o.summary)}</div>${my}
  <div class="small muted">${l}/${n} line${n===1?'a':'e'} imparat${n===1?'a':'e'}</div><div class="pbar"><div style="width:${100*l/n}%"></div></div></div>`};
 let h=`<h1 style="margin-bottom:4px">Aperture</h1><p class="muted" style="margin-top:0">Studia le linee principali, poi allenati: giochi tu le tue mosse, l'app risponde e ti corregge.</p>`;
 // for you
 let fy='';
 if(!LIB.games) fy='<p class="muted">Analizza qualche partita per avere consigli basati sul tuo gioco.</p>';
 else{
  const w=LIB.weak.map(id=>LIB.items.concat(LIB.encyclopedia).find(o=>o.id===id)).filter(Boolean);
  fy+=w.length?`<p>Aperture in cui vai peggio: ${w.map(o=>`<a href="#/o/${o.id}"><b>${esc(o.name)}</b></a> (${o.mine.score}% punti in ${o.mine.games} partite)`).join(', ')}.</p>`
   :'<p class="muted">Nessuna apertura particolarmente debole tra quelle della libreria. Ottimo!</p>';
  if(LIB.mistakes.length){fy+=`<h2 style="margin-top:16px">I tuoi errori in apertura</h2><div>`+LIB.mistakes.map(m=>
   `<a class="mrow" href="/game/${encodeURIComponent(m.game)}#ply=${m.ply}" style="color:inherit;text-decoration:none">${icon(m.cls,22)}
   <div style="flex:1">Mossa ${m.move_no}: hai giocato <b>${fig(m.san)}</b>${m.best?`, meglio <b>${fig(m.best)}</b>`:''}<div class="muted small">${esc(m.label)} · ${esc(m.opening||'')} · ${fmtDate(m.end_time)}</div></div><span class="muted small">Apri</span></a>`).join('')+`</div>`}
 }
 h+=`<div class="card" style="margin-bottom:18px;border-left:3px solid var(--acc)"><h2>Per te</h2>${fy}</div>`;
 for(const [g,label] of LIB.groups){const os=LIB.items.filter(o=>o.group===g);if(!os.length)continue;
  h+=`<h2 style="margin:22px 0 10px">${label}</h2><div class="ogrid">${os.map(card).join('')}</div>`}
 const E=LIB.encyclopedia,tot=E.reduce((a,f)=>a+f.count,0),LRN=new Set(LIB.learned||[]);
 h+=`<h2 style="margin:30px 0 6px">Enciclopedia: tutte le aperture</h2><p class="muted" style="margin-top:0">${E.length} famiglie e ${tot.toLocaleString('it-IT')} varianti con nome, dal database aperto di Lichess. Cerca per nome (anche in italiano: gambetto, difesa, siciliana…) o per codice ECO.</p>
 <div class="card"><input id="esearch" placeholder="Cerca: Najdorf, Marshall, B90, gambetto di re…" style="width:100%" oninput="encSearch(this.value)"><div id="eres"></div></div>`;
 for(const [g,label] of LIB.eco_groups){const fs=E.filter(f=>f.group==='eco-'+g);if(!fs.length)continue;
  h+=`<details class="card" style="margin-top:10px"><summary><b>${esc(label)}</b> <span class="muted small">${fs.length} famiglie · ${fs.reduce((a,f)=>a+f.count,0)} varianti</span></summary>`+
   fs.map(f=>{const l=f.lines.filter(x=>LRN.has(x[0])).length;return `<a class="erow" href="#/o/${f.id}">${esc(f.name)} <span class="muted small">${f.eco} · ${f.count} variant${f.count===1?'e':'i'}${l?` · ✓ ${l}`:''}${f.mine?` · le tue partite: ${f.mine.games}, ${f.mine.score}% punti`:''}</span></a>`}).join('')+`</details>`}
 root.innerHTML=h;
}
const IT2EN=[[/gambett[oi] di re/g,"king's gambit"],[/gambett[oi] di donna/g,"queen's gambit"],[/partita di re/g,"king's pawn"],[/gambett[oi]/g,'gambit'],[/contro-?gambetto/g,'countergambit'],[/difesa/g,'defense'],[/partita/g,'game'],[/apertura/g,'opening'],[/attacco/g,'attack'],[/variante/g,'variation'],
 [/siciliana/g,'sicilian'],[/francese/g,'french'],[/spagnola/g,'ruy lopez'],[/italiana/g,'italian'],[/inglese/g,'english'],[/olandese/g,'dutch'],[/scozzese/g,'scotch'],[/viennese/g,'vienna'],
 [/scandinava/g,'scandinavian'],[/slava/g,'slav'],[/est-?indiana/g,"king's indian"],[/ovest-?indiana/g,"queen's indian"],[/indiana/g,'indian'],[/di re/g,"king's"],[/di donna/g,"queen's"],[/danese/g,'danish'],[/trappola/g,'trap'],[/russa/g,'russian']];
function encSearch(q){const box=$('eres');q=q.trim().toLowerCase();if(q.length<2){box.innerHTML='';return}
 let qe=q;for(const [a,b] of IT2EN)qe=qe.replace(a,b);
 const words=qe.split(/\s+/).filter(Boolean),res=[];
 for(const f of LIB.encyclopedia){for(const l of f.lines){const t=`${f.name}: ${l[1]} ${l[2]}`.toLowerCase().replace(/’/g,"'");
   if(words.every(w=>t.includes(w)))res.push([f,l,(f.name.toLowerCase().includes(qe)?0:t.includes(qe)?1:2)])}}
 res.sort((a,b)=>a[2]-b[2]);const total=res.length;res.length=Math.min(total,80);
 box.innerHTML=res.length?`<div class="muted small" style="margin:10px 0 4px">${total} varianti trovate${total>80?' (prime 80)':''}</div>`+res.map(([f,l])=>`<a class="erow" href="#/o/${f.id}/${l[0]}">${esc(f.name)}${l[1]!=='Linea principale'?`: <b>${esc(l[1])}</b>`:''} <span class="muted small">${l[2]}</span></a>`).join('')
  :'<div class="muted small" style="margin-top:10px">Nessuna variante trovata.</div>'}
// ------------------------------------------------------------------ opening view
async function openOpening(id,lineRef){
 if(!O||O.id!==id){O=await fetch('/api/openings/'+id).then(r=>r.json());PROG=O.progress||{};mode='study';sideSel=null}
 let k=/^\d+$/.test(String(lineRef))?+lineRef:O.lines.findIndex(l=>l.id===lineRef);
 L=Math.max(0,Math.min(k<0?0:k,O.lines.length-1));reset();layout();window.scrollTo(0,0);
}
const mySide=()=>sideSel||O.side;
const line=()=>O.lines[L];
const toMove=()=>i%2===0?'white':'black';
function reset(){i=0;errs=0;errHere=0;busy=false;done=false;hint=null;flash=null;sel=null;drag=null;flipB=mySide()==='black';
 msg=mode==='train'?`Giochi ${SIDE[mySide()]}. Fai le mosse della linea: l'app risponde con quelle dell'avversario.`:'';
 const t=++TOK;if(mode==='train'&&mySide()==='black'){busy=true;setTimeout(()=>{if(t!==TOK)return;busy=false;autoMove()},700)}}
function setMode(m){mode=m;reset();layout()}
function layout(){
 const tabs=O.lines.length>12
  ?`<select style="max-width:100%;min-width:260px" onchange="location.hash='#/o/${O.id}/'+this.value">${O.lines.map((l,k)=>`<option value="${k}"${k===L?' selected':''}>${(PROG[l.id]||{}).learned?'✓ ':''}${esc(l.name)} · ${l.sans.length} semimosse</option>`).join('')}</select> <span class="muted small">${O.lines.length} varianti</span>`
  :O.lines.map((l,k)=>`<button class="tab${k===L?' on':''}" onclick="location.hash='#/o/${O.id}/${k}'">${(PROG[l.id]||{}).learned?'✓ ':''}${esc(l.name)}</button>`).join('');
 $('root').innerHTML=`<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap">
  <div><a href="#" class="small">← Tutte le aperture</a><h1 style="margin-top:6px">${esc(O.name)} <span class="muted" style="font-size:15px;font-weight:400">${esc(O.en)} · ${O.side==='white'?'○ Bianco':'● Nero'}</span></h1>
  <div class="muted" style="max-width:720px">${esc(O.summary)}</div></div>
  <div style="display:flex;gap:8px;flex-wrap:wrap"><a class="btn gray sm" href="/gioca#o=${O.id}&l=${L}">{{i:pawn}} Gioca contro Stockfish</a><select onchange="sideSel=this.value;reset();layout()" title="Il colore che studi"><option value="white"${mySide()==='white'?' selected':''}>○ Col Bianco</option><option value="black"${mySide()==='black'?' selected':''}>● Col Nero</option></select><div class="mode"><button class="${mode==='study'?'on':''}" onclick="setMode('study')">{{i:book}} Studia</button><button class="${mode==='train'?'on':''}" onclick="setMode('train')">{{i:target}} Allenati</button></div></div></div>
 <div class="tabs">${tabs}</div>
 <div class="ol"><div><div class="obw"><div class="evalbar" id="oeb"><div class="w"></div><div class="lbl"></div></div><svg id="oboard" viewBox="0 0 480 480"></svg></div><div class="ctrl" id="octrl"></div></div>
  <div><div class="card"><div class="note" id="onote"></div></div><div class="card" style="margin-top:14px"><h2>Mosse</h2><div class="mlist" id="olist"></div></div></div></div>`;
 bindBoard();draw();
}
function note(k){return (line().notes||{})[String(k)]||''}
function lastNote(k){for(;k>0;k--)if(note(k))return note(k);return ''}
function mvLabel(k){const n=Math.ceil(k/2);return `${n}${k%2?'.':'...'} ${fig(line().sans[k-1])}`}
function draw(){
 const ln=line(),n=ln.sans.length,fen=ln.fens[i];
 // board
 const fp=fen.split(' ')[0],PM={};let s='';
 const XY=q=>{const f=q.charCodeAt(0)-97,r=+q[1]-1;return flipB?[(7-f)*60,r*60]:[f*60,(7-r)*60]};
 for(let r=0;r<8;r++)for(let f=0;f<8;f++)s+=`<rect x="${f*60}" y="${r*60}" width="60" height="60" fill="${(r+f)%2?'#7f97aa':'#e6e1d3'}"/>`;
 for(let k=0;k<8;k++){const file='abcdefgh'[flipB?7-k:k],rank=flipB?k+1:8-k;
  s+=`<text x="${k*60+52}" y="476" font-size="11" font-weight="700" fill="${k%2?'#e6e1d3':'#7f97aa'}">${file}</text><text x="3" y="${k*60+13}" font-size="11" font-weight="700" fill="${k%2?'#7f97aa':'#e6e1d3'}">${rank}</text>`}
 if(i>0)for(const q of [ln.ucis[i-1].slice(0,2),ln.ucis[i-1].slice(2,4)]){const [x,y]=XY(q);s+=`<rect x="${x}" y="${y}" width="60" height="60" fill="#e9c46a" opacity=".5"/>`}
 if(flash){const [x,y]=XY(flash);s+=`<rect x="${x}" y="${y}" width="60" height="60" fill="#ca3431" opacity=".55"/>`}
 if(sel){const [x,y]=XY(sel);s+=`<rect x="${x}" y="${y}" width="60" height="60" fill="#e9c46a" opacity=".75"/>`}
 fp.split('/').forEach((row,ri)=>{let fi=0;for(const ch of row){if(/\d/.test(ch)){fi+=+ch;continue}
  const q='abcdefgh'[fi]+(8-ri),[x,y]=XY(q),w=ch===ch.toUpperCase();PM[q]=(w?'w':'b')+ch.toUpperCase();
  if(!(drag&&drag.moved&&q===drag.from))s+=`<image href="/pieces/${PM[q]}.svg" x="${x}" y="${y}" width="60" height="60"/>`;fi++}});
 if(sel&&LEG.fen===fen)for(const t of new Set((LEG.moves[sel]||[]).map(u=>u.slice(2,4)))){const [x,y]=XY(t);
  s+=PM[t]?`<circle cx="${x+30}" cy="${y+30}" r="26" fill="none" stroke="rgba(0,0,0,.2)" stroke-width="6"/>`:`<circle cx="${x+30}" cy="${y+30}" r="10" fill="rgba(0,0,0,.2)"/>`}
 const arrow=(u,col)=>{const [x1,y1]=XY(u.slice(0,2)),[x2,y2]=XY(u.slice(2,4));const ax=x1+30,ay=y1+30,bx=x2+30,by=y2+30,Ln=Math.hypot(bx-ax,by-ay),ux=(bx-ax)/Ln,uy=(by-ay)/Ln,ex=bx-ux*16,ey=by-uy*16;
  return `<g opacity=".8"><line x1="${ax}" y1="${ay}" x2="${ex}" y2="${ey}" stroke="${col}" stroke-width="11" stroke-linecap="round"/><polygon points="${bx},${by} ${ex-uy*16},${ey+ux*16} ${ex+uy*16},${ey-ux*16}" fill="${col}"/></g>`};
 if(mode==='study'&&i<n&&!hint)s+=arrow(ln.ucis[i],'#81b64c');
 if(hint)s+=arrow(hint,'#5c8bb0');
 if(drag&&drag.moved&&PM[drag.from])s+=`<image href="/pieces/${PM[drag.from]}.svg" x="${drag.pt[0]-33}" y="${drag.pt[1]-33}" width="66" height="66"/>`;
 $('oboard').innerHTML=s;
 // controls
 $('octrl').innerHTML=mode==='study'
  ?`<button onclick="stepTo(0)" title="Inizio">{{i:first}}</button><button onclick="stepTo(i-1)" title="Indietro">{{i:prev}}</button><button onclick="stepTo(i+1)" title="Avanti">{{i:next}}</button><button onclick="stepTo(${n})" title="Fine">{{i:last}}</button><button onclick="flipB=!flipB;draw()" title="Gira la scacchiera">{{i:flip}}</button><button onclick="toggleOEval()" title="Barra di valutazione" style="opacity:${oEval?1:.5}">{{i:evalbar}}</button><button id="snd" onclick="toggleSound()"></button>`
  :`<button onclick="reset();draw()">{{i:refresh}} Ricomincia</button><button onclick="giveHint()">{{i:bulb}} Suggerimento</button><button onclick="flipB=!flipB;draw()" title="Gira la scacchiera">{{i:flip}}</button><button onclick="toggleOEval()" title="Barra di valutazione" style="opacity:${oEval?1:.5}">{{i:evalbar}}</button><button id="snd" onclick="toggleSound()"></button>`;
 setSndBtn();oBar(fen);
 // note / message
 let t;
 if(mode==='study'){t=i===0?`<span class="muted">Posizione iniziale. Premi avanti (o la freccia →) per vedere la prima mossa. La freccia verde indica la prossima mossa della linea.</span>`
   :`<b>${mvLabel(i)}</b><div style="margin-top:6px">${esc(note(i))||(O.eco?`<span class="muted">${esc(lastNote(i))}</span>`:'<span class="muted">Mossa di sviluppo naturale in questa linea.</span>')}</div>`;
  if(msg)t+=`<div style="margin-top:8px;color:#f7c045">${msg}</div>`;
  if(i===n)t+=`<div style="margin-top:10px;color:#81b64c">Fine della linea. Passa ad Allenati per memorizzarla.</div>`}
 else t=msg;
 $('onote').innerHTML=t;
 // move list
 let h='';for(let k=1;k<=n;k++){const lab=k%2?`<span class="muted small">${Math.ceil(k/2)}.</span> `:'';
  const hidden=mode==='train'&&k>i;
  h+=`${lab}<span class="mv${k===i?' on':''}${hidden?' fut':''}" ${mode==='study'?`onclick="stepTo(${k})"`:''}>${hidden?'…':fig(ln.sans[k-1])}</span> `}
 $('olist').innerHTML=h;
 if(LEG.fen!==fen)ensureLegal();
}
function toggleOEval(){oEval=!oEval;try{localStorage.setItem('pp_evalbar',oEval?'1':'0')}catch(e){}draw()}
let oBarT=null;
function oBar(fen){const bar=$('oeb');if(!bar)return;bar.style.display=oEval?'':'none';if(!oEval)return;
 clearTimeout(oBarT);
 oBarT=setTimeout(async()=>{if(!O||line().fens[i]!==fen)return;   // only the position you stopped on
  if(!EVC[fen])EVC[fen]=post('/api/evalfen',{fen});const r=await EVC[fen];
  if(r.error){bar.style.display='none';return}
  if(O&&line().fens[i]===fen)paintBar(bar,r.wp_white,r.eval_str,flipB)},EVC[fen]?0:160)}
function stepTo(k){const n=line().sans.length;const p=i;i=Math.max(0,Math.min(n,k));hint=null;flash=null;msg='';sel=null;draw();if(i>p&&i>0)playMove({san:line().sans[i-1]})}
window.onSoundOn=()=>{if(i>0)playMove({san:line().sans[i-1]})};
document.addEventListener('keydown',e=>{if(!O||mode!=='study')return;if(e.key==='ArrowRight')stepTo(i+1);else if(e.key==='ArrowLeft')stepTo(i-1);else if(e.key==='Home')stepTo(0);else if(e.key==='End')stepTo(line().sans.length)});
// ------------------------------------------------------------------ input
let LEGP=null;
function ensureLegal(){const f=line().fens[i];if(LEG.fen===f)return Promise.resolve();if(LEGP&&LEGP.fen===f)return LEGP.p;
 const p=post('/api/legal',{fen:f}).then(r=>{if(O&&line().fens[i]===f){LEG={fen:f,moves:r.moves||{}}}});LEGP={fen:f,p};return p}
function sqAt(e){const b=$('oboard').getBoundingClientRect();const fx=Math.floor((e.clientX-b.left)/b.width*8),ry=Math.floor((e.clientY-b.top)/b.height*8);
 if(fx<0||fx>7||ry<0||ry>7)return null;return 'abcdefgh'[flipB?7-fx:fx]+(flipB?ry+1:8-ry)}
function svgPt(e){const b=$('oboard').getBoundingClientRect();return [(e.clientX-b.left)/b.width*480,(e.clientY-b.top)/b.height*480]}
function pick(from,to){const l=(LEG.moves[from]||[]).filter(u=>u.slice(2,4)===to);return l.find(u=>u.length===5&&u[4]==='q')||l[0]||null}
function bindBoard(){const bd=$('oboard');
 bd.addEventListener('pointerdown',async e=>{e.preventDefault();pdown=true;ac();if(busy||done)return;const q=sqAt(e);if(!q)return;
  if(LEG.fen!==line().fens[i])await ensureLegal();
  if(mode==='train'&&toMove()!==mySide())return;
  if(sel&&q!==sel){const u=pick(sel,q);if(u){sel=null;userMove(u);return}}
  const was=sel;
  if(LEG.moves[q]){sel=q;if(pdown){drag={from:q,was,moved:false,pt:svgPt(e)};try{bd.setPointerCapture(e.pointerId)}catch(_){}}}else sel=null;
  draw()});
 bd.addEventListener('pointermove',e=>{if(!drag||!pdown)return;drag.moved=true;drag.pt=svgPt(e);draw()});
 bd.addEventListener('pointerup',e=>{pdown=false;if(!drag)return;const d=drag;drag=null;
  if(d.moved){const q=sqAt(e);const u=q&&q!==d.from?pick(d.from,q):null;if(u){sel=null;userMove(u);return}}
  else if(d.was===d.from)sel=null;
  draw()});
}
// ------------------------------------------------------------------ training logic
async function userMove(u){
 const ln=line(),exp=ln.ucis[i];
 if(i>=ln.ucis.length)return;
 if(u===exp){i++;errHere=0;hint=null;flash=null;playMove({san:ln.sans[i-1]});
  if(mode==='study'){msg='';draw();return}
  msg=`<b style="color:#81b64c">✓ ${mvLabel(i)}</b>${note(i)?`<div style="margin-top:6px">${esc(note(i))}</div>`:''}`;draw();
  if(i>=ln.ucis.length){finish();return}
  busy=true;const t=TOK;setTimeout(()=>{if(t!==TOK)return;busy=false;autoMove()},550);return}
 if(mode==='study'){hint=exp;msg=`In questa linea si gioca ${fig(ln.sans[i])} (freccia blu).`;draw();return}
 errs++;errHere++;flash=u.slice(2,4);wrongSound();busy=true;draw();
 let txt='';
 try{const r=await post('/api/play',{fen:ln.fens[i],uci:u});txt=`${fig(r.san)} non è la mossa di questa linea.`;
  const ev=await post('/api/eval',{fen:r.fen,prev:ln.fens[i],uci:u});
  if(ev.cls){const good=['best','excellent','good','brilliant'].includes(ev.cls);
   txt=good?`${fig(r.san)} è giocabile (${CLS[ev.cls][2].toLowerCase()}), ma in questa linea si gioca un'altra mossa.`
     :`${fig(r.san)} sarebbe ${({inaccuracy:"un'imprecisione",mistake:'un errore',blunder:'un errore grave',miss:"un'occasione persa"})[ev.cls]||CLS[ev.cls][2].toLowerCase()} (valutazione ${esc(ev.eval_str)}).`}}catch(e){}
 busy=false;flash=null;
 if(errHere>=2){hint=exp;txt+=' La freccia blu mostra la mossa giusta.'}else txt+=' Riprova!';
 msg=`<span style="color:#ee6b55">✗</span> ${txt}`;draw();
}
function autoMove(){const ln=line();if(i>=ln.ucis.length){finish();return}
 i++;playMove({san:ln.sans[i-1]});
 const prev=msg&&msg.startsWith('<b style="color:#81b64c">')?msg+'<hr style="border:0;border-top:1px solid #2b333f;margin:10px 0">':'';
 msg=`${prev}<span class="muted">L'avversario gioca</span> <b>${mvLabel(i)}</b>${note(i)?`<div style="margin-top:6px">${esc(note(i))}</div>`:''}${i<ln.ucis.length?'<div class="muted small" style="margin-top:8px">Tocca a te.</div>':''}`;
 draw();if(i>=ln.ucis.length)finish()}
function giveHint(){if(done)return;hint=line().ucis[i];errHere=Math.max(errHere,2);msg='La freccia blu mostra la mossa della linea.';draw()}
async function finish(){done=true;doneSound();
 const ln=line(),nextL=(L+1)%O.lines.length;
 const p=await post('/api/openings/progress',{line:ln.id,errors:errs});PROG[ln.id]=p;
 const head=errs===0?'Linea completata senza errori':`Linea completata con ${errs} error${errs===1?'e':'i'}.`;
 const sub=p.learned?'<b style="color:#81b64c">✓ Linea imparata.</b> Ripassala ogni tanto per non dimenticarla.'
  :errs===0?'Ripetila ancora una volta senza errori per segnarla come imparata.':'Ripetila finché non la fai senza errori.';
 msg=`<div style="font-size:18px;font-weight:700;margin-bottom:6px">${head}</div><div>${sub}</div>
  <div style="display:flex;gap:8px;margin-top:12px;flex-wrap:wrap"><button class="btn sm" onclick="reset();draw()">{{i:refresh}} Ripeti</button>${O.lines.length>1?`<button class="btn gray sm" onclick="location.hash='#/o/${O.id}/${nextL}'">Linea successiva →</button>`:''}<a class="btn gray sm" href="#">Altre aperture</a></div>`;
 const tabs=document.querySelectorAll('.tab');if(p.learned&&tabs[L]&&!tabs[L].textContent.startsWith('✓'))tabs[L].textContent='✓ '+tabs[L].textContent;
 draw()}
route();
"""

OPENINGS_HTML = _page("Aperture · PostPartita", "openings", OPEN_BODY, SOUND_JS + OPEN_JS)

# =================================================================== PLAY vs STOCKFISH

PLAY_BODY = r"""
<style>
.pl{display:grid;grid-template-columns:minmax(0,560px) minmax(0,1fr);gap:20px;align-items:start} @media(max-width:960px){.pl{grid-template-columns:1fr}}
#pboard{width:100%;display:block;border-radius:4px;user-select:none;touch-action:none;cursor:pointer}
.bw{display:flex;gap:8px}
.evalbar{width:26px;border-radius:4px;overflow:hidden;background:#2a313c;position:relative;display:flex;flex-direction:column}
.evalbar .w{background:#ece8de;transition:height .25s}
.evalbar .lbl{position:absolute;left:0;right:0;text-align:center;font-size:10px;font-weight:700}
.ctrl{display:flex;gap:6px;margin-top:10px;justify-content:center;flex-wrap:wrap}
.ctrl button{background:#2b333f;color:#e7eaee;border:0;border-radius:6px;padding:9px 14px;font-size:15px;cursor:pointer;font-family:inherit}
.ctrl button:hover{background:#3a4452} .ctrl button:disabled{opacity:.4;cursor:default}
.players{display:flex;justify-content:space-between;align-items:center;margin:6px 0;font-weight:600}
.frm{display:grid;grid-template-columns:160px 1fr;gap:12px 16px;align-items:center} .frm label{color:#b6bec8}
.frm select,.frm textarea{width:100%}
.mlist{line-height:2.1;max-height:300px;overflow:auto} .mlist .mv{cursor:pointer;border-radius:4px;padding:2px 6px} .mlist .mv:hover{background:#2b333f} .mlist .mv.on{background:#3a4452;color:#fff}
.mlist .forced{border-bottom:2px solid #a88865} .mlist .imp{border-bottom:2px solid #b36ae2}
.status{font-size:16px;min-height:50px}
.opb{display:flex;align-items:center;gap:10px;width:100%;text-align:left;background:#2b333f;color:#e7eaee;border:1px solid #3a4452;border-radius:8px;padding:10px 12px;font:inherit;cursor:pointer}
.opb:hover{border-color:var(--acc)} .opb .nm{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:600} .opb .ch{color:var(--acc);font-size:13px;white-space:nowrap}
.opk{display:none;margin-top:8px;background:#1f242d;border:1px solid #3a4452;border-radius:10px;padding:10px}
.opk.open{display:block}
.opk .hd{display:flex;gap:8px;align-items:center} .opk .hd input{flex:1;min-width:0} .opk .x{background:#2b333f;border:0;color:#e7eaee;border-radius:8px;padding:9px 13px;cursor:pointer;font-size:15px}
.opk .chips{display:flex;gap:6px;flex-wrap:wrap;margin:10px 0}
.opk .chips button{background:#2b333f;color:#b6bec8;border:0;border-radius:14px;padding:6px 12px;cursor:pointer;font:inherit;font-size:13px}
.opk .chips button.on{background:var(--acc);color:var(--acc-ink)}
.opk .ls{max-height:360px;overflow:auto;border-top:1px solid #2b333f}
.opk .fam{padding:10px 8px;cursor:pointer;display:flex;justify-content:space-between;gap:8px;border-bottom:1px solid #262d38;font-weight:600}
.opk .fam:hover,.opk .ln:hover{background:#2b333f}
.opk .fam .n{color:#8f99a6;font-weight:400;font-size:13px;white-space:nowrap}
.opk .ln{padding:8px 8px 8px 22px;cursor:pointer;border-bottom:1px solid #262d38;font-size:14px}
.opk .ln.sel,.opk .sp.sel{background:rgba(211,165,74,.14)} .opk .ln small{color:#8f99a6;display:block;margin-top:2px}
.opk .sp{padding:9px 8px;cursor:pointer;border-bottom:1px solid #262d38;font-weight:600}
@media(max-width:640px){.opk.open{position:fixed;inset:0;z-index:50;margin:0;border-radius:0;display:flex;flex-direction:column;padding:12px}
 .opk .ls{max-height:none;flex:1}}
.think{display:inline-block;width:10px;height:10px;border-radius:50%;background:var(--acc);animation:pulse 1s infinite;margin-right:6px}
@keyframes pulse{0%,100%{opacity:.3}50%{opacity:1}}
</style>
<div class="wrap" id="root"><div class="card muted">Caricamento…</div></div>
"""

PLAY_JS = r"""
// ------------------------------------------------------------------ Maia-3 (human-like, runs in the page)
let MAIA=null,MAIA_LOADING=null;
const isMaia=()=>!!(G&&G.level&&String(G.level).startsWith('maia:'));
const ENG=()=>SIM&&G&&G.sim?SIM.user:isMaia()?'Maia':'Stockfish';
// ------------------------------------------------------------------ simulated opponent (Prepara)
let SIM=null;
const fenKey=f=>f.split(' ').slice(0,4).join(' ');
function simBookMove(){if(!SIM||!G.sim||G.simOut)return null;const opp=G.color==='white'?'black':'white';
 const slot=(SIM.book[opp]||{})[fenKey(G.fens[G.fens.length-1])];if(!slot)return null;
 const items=Object.entries(slot),tot=items.reduce((a,[,n])=>a+n,0);let x=Math.random()*tot;
 for(const [u,n] of items){x-=n;if(x<=0)return {uci:u,n,tot}}return {uci:items[0][0],n:items[0][1],tot}}
async function maiaLoad(){if(MAIA)return MAIA;if(MAIA_LOADING)return MAIA_LOADING;
 MAIA_LOADING=(async()=>{const {Maia3}=await import('/maia/maia3.bundle.mjs');
  const bytes=await (await fetch('/maia/maia3_5m.onnx')).arrayBuffer();
  const m=new Maia3({variant:'5m',modelBytes:bytes,wasmPaths:'/maia/',numThreads:1});await m.load();MAIA=m;return m})();
 try{return await MAIA_LOADING}catch(e){MAIA_LOADING=null;throw e}}
async function maiaMove(){const m=await maiaLoad();const elo=+String(G.level).slice(5);
 const fen=G.fens[G.fens.length-1],prior=G.fens.slice(Math.max(0,G.fens.length-9),G.fens.length-1);
 const p=await m.predict({fen,priorFens:prior,selfElo:elo,oppoElo:elo});
 // like a person: usually the most typical move at this level, sometimes another plausible one
 const c=p.candidates.filter(x=>x.probability>0.02),tot=c.reduce((a,x)=>a+x.probability,0);
 let x=Math.random()*tot;for(const k of c){x-=k.probability;if(x<=0)return k.uci}
 return p.bestMove}

const $=id=>document.getElementById(id);
const START='rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1';
let ENCSEL=null,ENCLIST=null,evT=null,EVF={},imposing=false,coachOn=true,SET=null,G=null,LEG={},sel=null,drag=null,pdown=false,view=null,thinking=false,showEval=false,evalInfo=null,TOK=0;
async function post(u,b){const r=await fetch(u,{method:'POST',body:JSON.stringify(b)});return r.json()}
const ls=(k,d)=>{try{return localStorage.getItem(k)??d}catch(e){return d}};
const lsSet=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
// ------------------------------------------------------------------ setup
let FROM=null;
function leaveFrom(){FROM=null;history.replaceState(null,'','/gioca');setup()}
async function setup(){
 SET=SET||await fetch('/api/play/setup').then(r=>r.json());
 const hp=new URLSearchParams(location.hash.slice(1));
 SIM=null;
 if(hp.get('sim')){const [site,...u]=hp.get('sim').split(':');const user=u.join(':');
  $('root').innerHTML=`<div class="card muted">Preparo ${esc(user)} simulato: scarico il suo repertorio…</div>`;
  const r=await post('/api/prep/book',{site,user});
  if(r.error){$('root').innerHTML=`<div class="err">${esc(r.error)}</div><a href="/gioca" onclick="history.replaceState(null,'','/gioca')">Gioca normalmente</a>`;return}
  SIM={...r,color:hp.get('c')||'white'}}
 FROM=hp.get('from')!=null?{ucis:hp.get('from').split(',').filter(Boolean),color:hp.get('c')||'white',title:hp.get('t')||'Posizione della partita'}:null;
 const pre=hp.get('o')?`${hp.get('o')}|${hp.get('l')||0}`:ls('pp_play_open','none');
 let opts='<option value="none">Nessuna: posizione iniziale</option><option value="custom">Mosse personalizzate…</option>';
 for(const [g,label] of SET.groups){const os=SET.openings.filter(o=>o.group===g);if(!os.length)continue;
  opts+=`<optgroup label="${esc(label)}">`+os.flatMap(o=>o.lines.map((l,k)=>`<option value="${o.id}|${k}">${esc(o.name)} – ${esc(l.name)}</option>`)).join('')+'</optgroup>'}
 const lvo=l=>`<option value="${l.id}">${esc(l.label)}</option>`;
 const lv=`<optgroup label="Umano (Maia-3): gioca e sbaglia come una persona di quel livello">${SET.levels.filter(l=>l.id.startsWith('maia:')).map(l=>lvo({...l,label:'Umano '+l.label})).join('')}</optgroup>
  <optgroup label="Stockfish: motore, forza regolabile">${SET.levels.filter(l=>!l.id.startsWith('maia:')).map(l=>lvo({...l,label:'Stockfish '+l.label})).join('')}</optgroup>`;
 $('root').innerHTML=`<h1>${SIM?`Contro ${esc(SIM.user)} (simulato)`:FROM?'Continua la partita':'Gioca'}</h1><p class="muted" style="margin-top:0">${SIM?`Finché la partita resta nelle sue aperture, gioca le mosse che ${esc(SIM.user)} ha giocato davvero nelle sue ${SIM.games} partite recenti, con le stesse frequenze. Quando ne esce, continua Maia-3 al suo livello${SIM.rating?' (≈'+SIM.rating+')':''}.`:FROM?'Riparti dalla posizione della revisione e gioca il resto della partita contro il computer.':"Scegli l'avversario: un umano simulato del livello che vuoi (Maia-3) o Stockfish. Puoi imporgli un'apertura: la seguirà mossa per mossa, poi giocherà libero."}</p>
 ${SET.stockfish?'':'<div class="warn">Stockfish non trovato: installalo e imposta il percorso.</div>'}
 <div class="card"><div class="frm">
  ${FROM?`<label>Posizione</label><div><div style="font-weight:600">${esc(FROM.title)}</div><a href="#" class="small" onclick="leaveFrom();return false">Scegli invece un'apertura</a></div>`:''}
  <label class="nofrom">Apertura imposta</label><div><select id="sop" style="display:none">${opts}</select>
   <button type="button" class="opb" id="opb" onclick="openPick()"><span class="nm" id="opname"></span><span class="ch">Cambia ▾</span></button>
   <div class="opk" id="opk"><div class="hd"><input id="opq" placeholder="Cerca: Najdorf, Marshall, Londra, B90…" autocomplete="off"><button type="button" class="x" onclick="closePick()" aria-label="Chiudi">{{i:x}}</button></div>
    <div class="chips" id="opc"></div><div class="ls" id="opl"></div></div></div>
  <label id="lcus" style="display:none">Le mosse</label><textarea id="scus" rows="2" style="display:none" placeholder="es. 1.e4 c5 2.Nf3 d6 3.d4">${esc(ls('pp_play_custom',''))}</textarea>
  <label>${FROM?'Mosse fin qui':'Mosse imposte'}</label><div id="sprev" class="small" style="color:#b6bec8"></div>
  <label class="nofrom">Inizio</label><select id="smode"><option value="play">Gioco anch'io le mosse dell'apertura</option><option value="end">Parti dalla posizione finale dell'apertura</option></select>
  <label>Il tuo colore</label><select id="scol"><option value="auto">Automatico (quello dell'apertura)</option><option value="white">Bianco</option><option value="black">Nero</option><option value="random">Casuale</option></select>
  <label>Avversario</label><div><select id="slev">${lv}</select><div class="muted small" style="margin-top:6px" id="lvinfo"></div><div id="lvhint" class="small" style="margin-top:6px;display:none"></div></div>
  <label>Coach</label><label style="color:#e7eaee"><input type="checkbox" id="scoach"> giudica ogni mia mossa in tempo reale (Migliore, Errore…)</label>
  <label>Valutazione</label><label style="color:#e7eaee"><input type="checkbox" id="sev"> mostra la barra di valutazione durante la partita</label>
 </div><div style="margin-top:18px"><button class="btn big" onclick="start()">{{i:play}} Inizia la partita</button></div></div>`;
 $('sop').value=[...$('sop').options].some(o=>o.value===pre)?pre:'none';
 $('slev').value=ls('pp_play_level','maia:1400');if(!$('slev').value)$('slev').value='maia:1400';$('smode').value=ls('pp_play_mode','play');$('scol').value=ls('pp_play_color','auto');$('sev').checked=ls('pp_play_eval','1')==='1';$('scoach').checked=ls('pp_play_coach','1')==='1';
 $('sop').onchange=()=>{ENCSEL=null;preview()};$('scus').oninput=preview;$('opq').oninput=()=>drawPick();
 PK.tab=(()=>{const c=chosen();return c?c.o.group:SET.groups[0][0]})();
 const hpo=hp.get('o');
 if(hpo&&hpo.startsWith('eco-'))await pickEnc(hpo,hp.get('l')||0);
 const lvInfo=()=>{const v=$('slev').value,el=$('lvinfo');if(!el)return;el.textContent=v.startsWith('maia:')?`Gioca le mosse che sceglierebbe una persona di circa ${v.slice(5)} di Elo: sbaglia come lei e ogni partita è diversa.`:'Motore classico: molto preciso, si indebolisce sbagliando apposta ogni tanto.'};
 $('slev').addEventListener('change',lvInfo);lvInfo();
 const LVREC=hp.get('lv')&&[...$('slev').options].some(o=>o.value===hp.get('lv'))?hp.get('lv'):null;
 if(LVREC){$('slev').value=LVREC;const h=()=>{const el=$('lvhint'),same=$('slev').value===LVREC,lab=$('slev').querySelector(`option[value="${LVREC}"]`).text;
  el.style.display='';el.innerHTML=same?`<span class="muted">Consigliato per questa preparazione.</span>`:`<span style="color:var(--warnc)">Per questa preparazione è consigliato ${esc(lab)}.</span> <a href="#" onclick="$('slev').value='${LVREC}';$('slev').dispatchEvent(new Event('change'));return false">Rimetti</a>`};
  $('slev').onchange=h;h()}
 if(FROM){$('sop').value='custom';$('scus').value=FROM.ucis.join(' ');$('scol').value=FROM.color;$('smode').value='end';
  for(const el of [$('sop').parentElement,$('smode'),...document.querySelectorAll('.nofrom')])el.style.display='none'}
 if(SIM){$('sop').value='none';$('scol').value=SIM.color;$('smode').value='play';
  for(const el of [$('sop').parentElement,$('smode'),...document.querySelectorAll('.nofrom')])el.style.display='none';
  if([...$('slev').options].some(o=>o.value===SIM.level))$('slev').value=SIM.level}
 preview();
 if(FROM){$('scus').style.display='none';$('lcus').style.display='none'}
 if(!ENCLIST){ENCLIST=(await fetch('/api/openings').then(r=>r.json())).encyclopedia.flatMap(f=>f.lines.map(l=>({f:f.id,id:l[0],label:`${f.name}${l[1]!=='Linea principale'?': '+l[1]:''} (${l[2]})`})));
  const seen={};for(const e of ENCLIST){seen[e.label]=(seen[e.label]||0)+1;if(seen[e.label]>1)e.label+=` · ordine ${seen[e.label]}`}}
}
// ------------------------------------------------------------------ opening picker
const PK={tab:null,open:null,fams:null};
function curName(){const v=$('sop').value;if(FROM)return FROM.title;if(v==='none')return 'Nessuna: posizione iniziale';
 if(v==='custom')return ENCSEL&&$('scus').value.trim()===ENCSEL.text?ENCSEL.name:'Mosse personalizzate';const c=chosen();return `${c.o.name} – ${c.l.name}`}
function openPick(){const c=chosen();if(c){PK.tab=c.o.group;PK.open=null}$('opk').classList.add('open');$('opq').value='';drawPick();if(innerWidth>640)$('opq').focus()}
function closePick(){$('opk').classList.remove('open')}
function setOp(v){$('sop').value=v;ENCSEL=null;closePick();preview()}
async function setEnc(f,id){closePick();await pickEnc(f,id);preview()}
function drawPick(){const q=$('opq').value.trim().toLowerCase(),cur=$('sop').value;
 const tabs=[...SET.groups.filter(([g])=>SET.openings.some(o=>o.group===g)),['enc','Enciclopedia']];
 $('opc').innerHTML=q?'':tabs.map(([g,l])=>`<button type="button" class="${PK.tab===g?'on':''}" onclick="PK.tab='${g}';PK.open=null;drawPick()">${esc(l)}</button>`).join('');
 const sp=`<div class="sp${cur==='none'?' sel':''}" onclick="setOp('none')">○ Nessuna: posizione iniziale</div><div class="sp${cur==='custom'&&!ENCSEL?' sel':''}" onclick="setOp('custom');setTimeout(()=>$('scus').focus(),50)">{{i:pencil}} Scrivo io le mosse…</div>`;
 let h='';
 if(q){const words=q.split(/\s+/),hit=t=>{t=t.toLowerCase();return words.every(w=>t.includes(w))};
  const cl=SET.openings.flatMap(o=>o.lines.map((l,k)=>({v:`${o.id}|${k}`,t:`${o.name} – ${l.name}`,d:l.sans.slice(0,8).join(' ')}))).filter(x=>hit(x.t)||hit(x.d));
  const el=(ENCLIST||[]).filter(e=>hit(e.label)).slice(0,80);
  h=cl.map(x=>`<div class="ln${x.v===cur?' sel':''}" style="padding-left:8px" onclick="setOp('${x.v}')">${esc(x.t)}<small>${fig(esc(x.d))}…</small></div>`).join('')+
   (el.length?`<div class="muted small" style="padding:10px 8px 4px">Dall'enciclopedia</div>`+el.map(e=>`<div class="ln" style="padding-left:8px" onclick="setEnc('${e.f}','${e.id}')">${esc(e.label)}</div>`).join(''):'');
  h=h||'<div class="muted" style="padding:12px 8px">Nessun risultato.</div>'}
 else if(PK.tab==='enc'){
  if(!PK.fams){h='<div class="muted" style="padding:12px 8px">Caricamento…</div>';fetch('/api/openings').then(r=>r.json()).then(d=>{PK.fams=d.encyclopedia;drawPick()})}
  else h=sp+`<div class="muted small" style="padding:8px">Oltre 3.800 varianti. Scrivi nella casella sopra per cercarne una, oppure scegli una famiglia.</div>`+PK.fams.map(f=>`<div class="fam" onclick="PK.open=PK.open==='${f.id}'?null:'${f.id}';drawPick()"><span>${PK.open===f.id?'▾':'▸'} ${esc(f.name)}</span><span class="n">${f.lines.length}</span></div>`+
   (PK.open===f.id?f.lines.map(l=>`<div class="ln" onclick="setEnc('${f.id}','${l[0]}')">${esc(l[1])} <small style="display:inline">${esc(l[2])}</small></div>`).join(''):'')).join('')}
 else{h=sp+SET.openings.filter(o=>o.group===PK.tab).map(o=>{const op=PK.open===o.id||(PK.open==null&&cur.startsWith(o.id+'|'));
  return `<div class="fam" onclick="PK.open=${op}?'':'${o.id}';drawPick()"><span>${op?'▾':'▸'} ${esc(o.name)}</span><span class="n">${o.lines.length} ${o.lines.length===1?'linea':'linee'}</span></div>`+
   (op?o.lines.map((l,k)=>`<div class="ln${cur===o.id+'|'+k?' sel':''}" onclick="setOp('${o.id}|${k}')">${esc(l.name)}<small>${fig(esc(l.sans.join(' ')))}</small></div>`).join(''):'')}).join('')}
 $('opl').innerHTML=h}
document.addEventListener('keydown',e=>{if(e.key==='Escape')closePick()});
async function pickEnc(fid,ref){const fam=await fetch('/api/openings/'+fid).then(r=>r.json());if(!fam||!fam.lines)return;
 let k=/^\d+$/.test(String(ref))?+ref:fam.lines.findIndex(l=>l.id===ref);const ln=fam.lines[k<0?0:k]||fam.lines[0];
 ENCSEL={name:`${fam.name}: ${ln.name}`,text:ln.sans.join(' '),side:fam.side};
 $('sop').value='custom';$('scus').value=ENCSEL.text}
function chosen(){const v=$('sop').value;if(v==='none'||v==='custom')return null;const [id,k]=v.split('|');const o=SET.openings.find(x=>x.id===id);return {o,l:o.lines[+k]}}
async function preview(){const v=$('sop').value;if($('opname'))$('opname').textContent=curName();$('scus').style.display=$('lcus').style.display=v==='custom'?'':'none';
 let sans=[];
 if(v==='custom'){const t=$('scus').value.trim();if(!t){($('sprev')||{}).innerHTML='<span class="muted">Scrivi le mosse in notazione algebrica (inglese o UCI).</span>';return}
  const r=await post('/api/play/parse',{text:t});if(r.error){($('sprev')||{}).innerHTML=`<span style="color:#ee6b55">${esc(r.error)}</span>`;return}sans=r.sans}
 else if(v!=='none')sans=chosen().l.sans;
 ($('sprev')||{}).innerHTML=sans.length?sans.map((s,k)=>`${k%2?'':`<span class="muted">${k/2+1}.</span>`}${fig(s)}`).join(' '):'<span class="muted">Nessuna: il computer gioca libero da subito.</span>'}
async function start(){
 const v=$('sop').value;let forced={ucis:[],sans:[],fens:[START]},name='',side='white';
 if(FROM){forced=await post('/api/play/parse',{text:FROM.ucis.join(' ')});if(forced.error){alert(forced.error);return}name=FROM.title;side=FROM.color}
 else if(v==='custom'){const t=$('scus').value.trim();lsSet('pp_play_custom',t);if(t){forced=await post('/api/play/parse',{text:t});if(forced.error){alert(forced.error);return}}name='Mosse personalizzate';if(ENCSEL&&t===ENCSEL.text){name=ENCSEL.name;side=ENCSEL.side}}
 else if(v!=='none'){const c=chosen();forced=await post('/api/play/parse',{text:c.l.sans.join(' ')});name=`${c.o.name} – ${c.l.name}`;side=c.o.side}
 let color=$('scol').value;if(color==='auto')color=side;if(color==='random')color=Math.random()<.5?'white':'black';
 if(SIM){forced={ucis:[],sans:[],fens:[START]};name=`Repertorio di ${SIM.user}`}
 const mode=FROM?'end':SIM?'play':$('smode').value;
 if(!FROM&&!SIM){lsSet('pp_play_open',v);lsSet('pp_play_mode',mode);lsSet('pp_play_color',$('scol').value)}lsSet('pp_play_level',$('slev').value);showEval=$('sev').checked;lsSet('pp_play_eval',showEval?'1':'0');coachOn=$('scoach').checked;lsSet('pp_play_coach',coachOn?'1':'0');
 G={moves:[],sans:[],fens:[START],forced,forcedOn:forced.ucis.length>0,name,color,level:$('slev').value,levelLabel:(SET.levels.find(l=>l.id===$('slev').value)||{label:$('slev').selectedOptions[0].text}).label,over:false,result:null,reason:null,check:false,msg:'',mode,coach:[],imposed:[]};
 if(mode==='end'&&forced.ucis.length){G.moves=[...forced.ucis];G.sans=[...forced.sans];G.fens=[...forced.fens];G.forcedOn=false;
  G.msg=FROM?`Continui da <b>${esc(name)}</b>.`:`Partenza dalla posizione finale di <b>${esc(name)}</b>.`}
 else if(G.forcedOn)G.msg=`Apertura imposta: <b>${esc(name)}</b>. ${ENG()} la seguirà; se esci dalla linea, da lì giocherà libero.`;
 if(SIM){G.sim=true;G.simOut=false;G.msg=`Stai giocando contro <b>${esc(SIM.user)}</b> simulato: nelle aperture usa il suo repertorio (${SIM.positions[color==='white'?'black':'white']} posizioni con lui ${color==='white'?'col nero':'col bianco'}).`}
 view=null;sel=null;imposing=false;TOK++;layout();await refresh();next();
}
// ------------------------------------------------------------------ game
const turn=()=>G.moves.length%2===0?'white':'black';
function layout(){
 $('root').innerHTML=`<div style="display:flex;justify-content:space-between;align-items:flex-end;gap:10px;flex-wrap:wrap;margin-bottom:12px">
  <div><h1 style="margin:0">Contro ${ENG()} <span class="muted" style="font-size:15px;font-weight:400">${esc(G.levelLabel)}</span></h1><div class="muted">${G.name?esc(G.name):'Nessuna apertura imposta'} · giochi col ${G.color==='white'?'Bianco':'Nero'}</div></div>
  <button class="btn gray sm" onclick="setup()">{{i:sliders}} Nuova partita</button></div>
 <div class="pl"><div>
  <div class="players"><span id="ptop"></span></div>
  <div class="bw"><div class="evalbar" id="eb" style="${showEval?'':'display:none'}"><div class="w" id="ebw"></div><div class="lbl" id="ebl"></div></div><svg id="pboard" viewBox="0 0 480 480"></svg></div>
  <div class="players"><span id="pbot"></span></div>
  <div class="ctrl"><button onclick="browse(-1)" title="Mossa precedente">{{i:prev}}</button><button onclick="browse(1)" title="Mossa successiva">{{i:next}}</button>
   <button id="bundo" onclick="undo()">{{i:undo}} Annulla mossa</button><button id="bimp" onclick="impose()" title="Annulla la mossa del computer e scegli tu cosa deve giocare">{{i:hand}} Imponi mossa</button><button id="bres" onclick="resign()">{{i:flag}} Abbandona</button><button onclick="flipB=!flipB;draw()" title="Gira la scacchiera">{{i:flip}}</button><button id="bev" onclick="toggleEval()" title="Barra di valutazione">{{i:evalbar}}</button><button id="snd" onclick="toggleSound()"></button></div>
 </div><div>
  <div class="card status" id="pstat"></div>
  <div class="card" id="pcoach" style="margin-top:14px;display:none"></div>
  <div class="card" style="margin-top:14px"><h2>Mosse</h2><div class="mlist" id="plist"></div><div class="muted small" style="margin-top:6px">Sottolineate: <span style="color:#a88865">marrone</span> = apertura imposta, <span style="color:#b36ae2">viola</span> = mosse imposte da te al computer.</div></div>
 </div></div>`;
 flipB=G.color==='black';bindBoard();setSndBtn();draw();
}
let flipB=false;
async function refresh(){const r=await post('/api/play/state',{moves:G.moves});applyState(r)}
function applyState(r){LEG=r.legal||{};G.over=r.over;G.result=r.result;G.reason=r.reason;G.check=r.check}
async function next(){
 if(imposing){draw();return}
 if(G.over){finish();return}
 if(showEval)updEval();
 if(turn()===G.color){draw();return}
 const t=TOK;thinking=true;draw();
 let r;
 if(G.forcedOn&&G.moves.length<G.forced.ucis.length){
  await new Promise(res=>setTimeout(res,450));
  r=await post('/api/play/state',{moves:G.moves,uci:G.forced.ucis[G.moves.length]});
 }else{
  if(G.forcedOn){G.forcedOn=false;G.msg=`Fine dell'apertura imposta. Da qui ${ENG()} gioca libero (${esc(G.levelLabel)}).`}
  const t0=Date.now();const bm=simBookMove();
  if(bm){r=await post('/api/play/state',{moves:G.moves,uci:bm.uci});if(!r.error)G.bookNote={n:bm.n,tot:bm.tot}}
  else{if(G.sim&&!G.simOut){G.simOut=true;G.msg=`La partita è uscita dal repertorio di ${esc(SIM.user)}: da qui gioca ${isMaia()?'Maia-3 al suo livello':'il computer'} (${esc(G.levelLabel)}).`}
  if(isMaia()){try{const u=await maiaMove();r=await post('/api/play/state',{moves:G.moves,uci:u})}catch(e){r={error:'Maia-3 non è riuscita a muovere: '+(e&&e.message||e)}}}
  else r=await post('/api/play/engine',{moves:G.moves,level:G.level});}
  const wait=(isMaia()?700+Math.random()*900:500)-(Date.now()-t0);if(wait>0)await new Promise(res=>setTimeout(res,wait));
 }
 if(t!==TOK)return;thinking=false;
 if(r.error){G.msg=`<span style="color:#ee6b55">${esc(r.error)}</span>`;draw();return}
 push(r);
 if(G.bookNote){const {n,tot}=G.bookNote;G.bookNote=null;G.msg=`${esc(SIM.user)} gioca <b>${fig(esc(r.san))}</b>: dal suo repertorio, l'ha giocata in ${n} ${n===1?'partita':'partite'} su ${tot} in questa posizione.`;draw()}
 if(G.forcedOn&&G.moves.length>=G.forced.ucis.length){G.forcedOn=false;G.msg=`Fine dell'apertura imposta: ora giochi tu, e ${ENG()} giocherà libero (${esc(G.levelLabel)}).`}
 next();
}
function push(r){G.moves.push(r.uci);G.sans.push(r.san);G.fens.push(r.fen);applyState(r);view=null;sel=null;playMove({san:r.san});draw();if(showEval)updEval()}
async function userMove(u){
 if(imposing&&turn()!==G.color){imposedMove(u);return}
 if(G.over||thinking||turn()!==G.color)return;
 const book=G.forcedOn&&G.forced.ucis[G.moves.length]===u;
 if(G.forcedOn){const exp=G.forced.ucis[G.moves.length];
  if(u!==exp){G.forcedOn=false;G.msg=`Hai lasciato la linea (era ${fig(G.forced.sans[G.moves.length])}). Da qui ${ENG()} gioca libero.`}}
 const r=await post('/api/play/state',{moves:G.moves,uci:u});if(r.error)return;
 const k=G.moves.length,prev=G.fens[k];
 push(r);
 if(book)G.coach[k]={cls:'book',explain:"Mossa dell'apertura imposta.",drop:0};
 else if(coachOn){G.coach[k]={pending:true};draw();
  post('/api/eval',{fen:r.fen,prev,uci:u}).then(ev=>{if(G.moves[k]!==u||!G.coach[k]||!G.coach[k].pending)return;
   G.coach[k]=ev.error?{cls:null,explain:ev.error}:ev;
   if(['brilliant','great','blunder'].includes(ev.cls))playMove({san:'',cls:ev.cls});if(G.over)finish(true);else draw()})}
 if(G.forcedOn&&G.moves.length>=G.forced.ucis.length){G.forcedOn=false;G.msg=`Fine dell'apertura imposta. Da qui ${ENG()} gioca libero (${esc(G.levelLabel)}).`}
 next();
}
function impose(){if(!G||G.over)return;
 if(imposing){imposing=false;sel=null;G.msg=`Imposizione annullata: ${ENG()} gioca da solo.`;next();return}
 if(turn()===G.color&&!G.moves.length){G.msg=`${ENG()} non ha ancora mosso: fai la tua mossa.`;draw();return}
 TOK++;thinking=false;
 if(turn()===G.color){G.moves.pop();G.sans.pop();G.fens.pop();G.coach.length=Math.min(G.coach.length,G.moves.length);G.imposed=G.imposed.filter(k=>k<G.moves.length)}
 imposing=true;G.forcedOn=false;view=null;sel=null;
 G.msg=`<b style="color:#b36ae2">Imponi la mossa di ${ENG()}:</b> muovi un pezzo ${turn()==='white'?'bianco':'nero'}. Premi di nuovo «Imponi mossa» per annullare.`;
 refresh().then(draw)}
async function imposedMove(u){
 const r=await post('/api/play/state',{moves:G.moves,uci:u});if(r.error)return;
 imposing=false;push(r);G.imposed.push(G.moves.length-1);
 G.msg=`Hai imposto <b>${fig(r.san)}</b> a ${ENG()}. Tocca a te.`;next()}
async function undo(){if(thinking||imposing||!G.moves.length)return;TOK++;
 let n=turn()===G.color?2:1;if(G.over&&turn()!==G.color)n=1;
 n=Math.min(n,G.moves.length);
 for(let k=0;k<n;k++){G.moves.pop();G.sans.pop();G.fens.pop()}
 if(turn()!==G.color&&G.moves.length){G.moves.pop();G.sans.pop();G.fens.pop()}
 G.coach.length=Math.min(G.coach.length,G.moves.length);G.imposed=G.imposed.filter(k=>k<G.moves.length);imposing=false;G.forcedOn=false;G.over=false;G.result=null;G.reason=null;G.msg='Mossa annullata.';view=null;await refresh();next()}
function resign(){if(G.over)return;if(!confirm('Vuoi abbandonare la partita?'))return;TOK++;thinking=false;
 G.over=true;G.result=G.color==='white'?'0-1':'1-0';G.reason='abbandono';finish()}
function finish(silent){
 const me=G.color==='white'?'1-0':'0-1';
 const res=G.result==='1/2-1/2'?'Patta':G.result===me?'Hai vinto!':'Hai perso';
 const mine=G.coach.filter((c,k)=>c&&c.cls&&c.cls!=='book'&&typeof c.drop==='number');
 let accTxt='';
 if(mine.length){const accs=mine.map(c=>Math.max(0,Math.min(100,103.1668*Math.exp(-0.04354*c.drop)-3.1669)));
  const mean=accs.reduce((a,b)=>a+b,0)/accs.length,harm=accs.length/accs.reduce((a,b)=>a+1/Math.max(b,5),0),acc=((mean+harm)/2).toFixed(1);
  const cnt=k=>mine.filter(c=>c.cls===k).length;
  accTxt=`<div style="margin-top:10px">La tua accuratezza: <b style="color:${accColor(+acc)};font-size:18px">${acc.replace('.',',')}</b></div><div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:6px">${ORDER.filter(k=>k!=='book'&&cnt(k)).map(k=>`<span>${icon(k,18)} ${cnt(k)}</span>`).join('')}</div>`}
 G.msg=`<div style="font-size:20px;font-weight:800">${res}</div><div class="muted">${esc(G.result||'')} · ${esc(G.reason||'')}</div>${accTxt}
 <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px"><button class="btn" onclick="analyse()">{{i:search}} Analizza la partita</button>
 <button class="btn gray" onclick="rematch()">{{i:refresh}} Rivincita</button><button class="btn gray" onclick="setup()">{{i:sliders}} Nuova partita</button></div>`;
 if(res==='Hai vinto!'&&!silent)doneSound();draw()}
async function analyse(){const r=await post('/api/play/save',{moves:G.moves,color:G.color,level:G.level,opening:G.name,result:G.result,reason:G.reason,imposed:G.imposed,opponent:G.sim?`${SIM.user} (simulato)`:''});
 if(r.id)location='/game/'+encodeURIComponent(r.id)}
function rematch(){const g=G;G={...g,moves:[],sans:[],fens:[START],forcedOn:g.forced.ucis.length>0,over:false,result:null,reason:null,msg:'',coach:[],imposed:[]};
 if(g.mode==='end'&&g.forced.ucis.length){G.moves=[...g.forced.ucis];G.sans=[...g.forced.sans];G.fens=[...g.forced.fens];G.forcedOn=false}
 view=null;imposing=false;TOK++;layout();refresh().then(next)}
function toggleEval(){showEval=!showEval;lsSet('pp_play_eval',showEval?'1':'0');$('eb').style.display=showEval?'':'none';$('bev').style.opacity=showEval?1:.5;if(showEval){evalInfo=null;updEval()}}
function updEval(){if(!showEval)return;clearTimeout(evT);const v=view,fen=G.fens[v??G.moves.length];
 evT=setTimeout(async()=>{if(view!==v||G.fens[v??G.moves.length]!==fen)return;
  if(!EVF[fen])EVF[fen]=v===null?post('/api/play/eval',{moves:G.moves}):post('/api/evalfen',{fen});
  const r=await EVF[fen];if(r.error){delete EVF[fen];return}
  if(view===v&&G.fens[v??G.moves.length]===fen){evalInfo=r;drawEval()}},EVF[fen]?0:160)}
function drawEval(){const b=$('bev');if(b)b.style.opacity=showEval?1:.5;if(!showEval||!evalInfo)return;paintBar($('eb'),evalInfo.wp_white,evalInfo.eval_str,flipB)}
function browse(d){const n=G.moves.length;let v=(view??n)+d;v=Math.max(0,Math.min(n,v));view=v===n?null:v;sel=null;draw();if(showEval)updEval();if(d>0&&v>0)playMove({san:G.sans[v-1]})}
// ------------------------------------------------------------------ drawing
function draw(){
 const idx=view??G.moves.length,fen=G.fens[idx],fp=fen.split(' ')[0],PM={};let s='';
 const XY=q=>{const f=q.charCodeAt(0)-97,r=+q[1]-1;return flipB?[(7-f)*60,r*60]:[f*60,(7-r)*60]};
 for(let r=0;r<8;r++)for(let f=0;f<8;f++)s+=`<rect x="${f*60}" y="${r*60}" width="60" height="60" fill="${(r+f)%2?'#7f97aa':'#e6e1d3'}"/>`;
 for(let k=0;k<8;k++){const file='abcdefgh'[flipB?7-k:k],rank=flipB?k+1:8-k;
  s+=`<text x="${k*60+52}" y="476" font-size="11" font-weight="700" fill="${k%2?'#e6e1d3':'#7f97aa'}">${file}</text><text x="3" y="${k*60+13}" font-size="11" font-weight="700" fill="${k%2?'#7f97aa':'#e6e1d3'}">${rank}</text>`}
 if(idx>0)for(const q of [G.moves[idx-1].slice(0,2),G.moves[idx-1].slice(2,4)]){const [x,y]=XY(q);s+=`<rect x="${x}" y="${y}" width="60" height="60" fill="#e9c46a" opacity=".5"/>`}
 if(sel){const [x,y]=XY(sel);s+=`<rect x="${x}" y="${y}" width="60" height="60" fill="#e9c46a" opacity=".75"/>`}
 fp.split('/').forEach((row,ri)=>{let fi=0;for(const ch of row){if(/\d/.test(ch)){fi+=+ch;continue}
  const q='abcdefgh'[fi]+(8-ri),[x,y]=XY(q),w=ch===ch.toUpperCase();PM[q]=(w?'w':'b')+ch.toUpperCase();
  if(view===null&&G.check&&ch===(turn()==='white'?'K':'k'))s+=`<circle cx="${x+30}" cy="${y+30}" r="30" fill="#ca3431" opacity=".55"/>`;
  if(!(drag&&drag.moved&&q===drag.from))s+=`<image href="/pieces/${PM[q]}.svg" x="${x}" y="${y}" width="60" height="60"/>`;fi++}});
 if(sel&&view===null)for(const t of new Set((LEG[sel]||[]).map(u=>u.slice(2,4)))){const [x,y]=XY(t);
  s+=PM[t]?`<circle cx="${x+30}" cy="${y+30}" r="26" fill="none" stroke="rgba(0,0,0,.2)" stroke-width="6"/>`:`<circle cx="${x+30}" cy="${y+30}" r="10" fill="rgba(0,0,0,.2)"/>`}
 const cm=idx>0?G.coach[idx-1]:null;
 if(cm&&cm.cls){const u=G.moves[idx-1];
  if(cm.best_uci&&cm.best_uci!==u&&['good','inaccuracy','mistake','miss','blunder'].includes(cm.cls)){
   const [x1,y1]=XY(cm.best_uci.slice(0,2)),[x2,y2]=XY(cm.best_uci.slice(2,4));const ax=x1+30,ay=y1+30,bx=x2+30,by=y2+30,Ln=Math.hypot(bx-ax,by-ay),ux=(bx-ax)/Ln,uy=(by-ay)/Ln,ex=bx-ux*16,ey=by-uy*16;
   s+=`<g opacity=".8"><line x1="${ax}" y1="${ay}" x2="${ex}" y2="${ey}" stroke="#81b64c" stroke-width="11" stroke-linecap="round"/><polygon points="${bx},${by} ${ex-uy*16},${ey+ux*16} ${ex+uy*16},${ey-ux*16}" fill="#81b64c"/></g>`}
  const [x,y]=XY(u.slice(2,4)),[sym,col]=CLS[cm.cls];
  s+=`<circle cx="${x+52}" cy="${y+8}" r="12" fill="${col}" stroke="#fff" stroke-width="1.5"/><text x="${x+52}" y="${y+12.5}" text-anchor="middle" font-size="${sym.length>1&&/^[!?]+$/.test(sym)?11:12}" font-weight="800" fill="#fff">${sym}</text>`}
 if(drag&&drag.moved&&PM[drag.from])s+=`<image href="/pieces/${PM[drag.from]}.svg" x="${drag.pt[0]-33}" y="${drag.pt[1]-33}" width="66" height="66"/>`;
 $('pboard').innerHTML=s;
 const me=`○ ${esc(SET.user)}`.replace('○',G.color==='white'?'○':'●'),sf=`${G.color==='white'?'●':'○'} ${ENG()} <span class="muted small">${esc(G.levelLabel)}</span>`;
 $('ptop').innerHTML=sf;$('pbot').innerHTML=me;
 let st='';
 if(view!==null)st=`<span class="muted">Stai guardando la mossa ${Math.ceil(view/2)}. Premi avanti per tornare alla posizione attuale.</span>`;
 else if(G.over)st=G.msg;
 else st=(thinking?`<div><span class="think"></span>${G.forcedOn?ENG()+' segue l’apertura…':ENG()+' sta pensando…'}</div>`:(turn()===G.color&&!imposing)?'<div><b>Tocca a te.</b></div>':'')+(G.msg?`<div style="margin-top:6px">${G.msg}</div>`:'');
 $('pstat').innerHTML=st;
 let h='';G.sans.forEach((sn,k)=>{const c=G.coach[k];const ic=c?(c.pending?'<span class="muted small">…</span>':c.cls?icon(c.cls,16):''):'';
  h+=`${k%2?'':`<span class="muted small">${k/2+1}.</span> `}<span class="mv${(view??G.moves.length)===k+1?' on':''}${k<G.forced.ucis.length&&G.forced.ucis[k]===G.moves[k]?' forced':''}${G.imposed.includes(k)?' imp':''}" onclick="view=${k+1}===G.moves.length?null:${k+1};draw();if(showEval)updEval()">${ic}${G.imposed.includes(k)?'<span style="color:#b36ae2">{{i:hand}}</span>':''}${ic?' ':''}${fig(sn)}</span> `});
 $('plist').innerHTML=h||'<span class="muted small">Nessuna mossa.</span>';
 const ml=$('plist');ml.scrollTop=ml.scrollHeight;
 $('bundo').disabled=thinking||imposing||!G.moves.length;$('bres').disabled=G.over;
 const bi=$('bimp');bi.disabled=G.over;bi.innerHTML=imposing?'{{i:x}} Annulla imposizione':'{{i:hand}} Imponi mossa';bi.style.background=imposing?'#6b3f8a':'';
 // coach card: the move being viewed if it is mine, otherwise my last move
 const pc=$('pcoach');let ck=-1;
 if(view!==null&&view>0&&G.coach[view-1])ck=view-1;else for(let k=G.moves.length-1;k>=0;k--)if(G.coach[k]){ck=k;break}
 if(ck<0||!(coachOn||G.coach[ck])){pc.style.display='none'}else{const c=G.coach[ck];pc.style.display='block';
  const head=`<span class="muted small">${ck===G.moves.length-1||ck===G.moves.length-2?'La tua ultima mossa':'La tua mossa'}</span><div style="display:flex;align-items:center;gap:10px;margin-top:4px;font-size:17px;font-weight:700">`;
  const lab=`${Math.floor(ck/2)+1}${ck%2?'...':'.'} ${fig(G.sans[ck])}`;
  if(c.pending)pc.innerHTML=`${head}<span>${lab}</span><span class="muted small" style="font-weight:400"><span class="think"></span>il coach sta valutando…</span></div>`;
  else if(!c.cls)pc.innerHTML=`${head}<span>${lab}</span></div><p class="muted">${esc(c.explain||'')}</p>`;
  else{const [sym,col,l]=CLS[c.cls];pc.innerHTML=`${head}${icon(c.cls,28)}<span>${lab}</span><span style="color:${col}">${l}</span>${c.eval_str?`<span class="muted small" style="margin-left:auto">${esc(c.eval_str)}</span>`:''}</div>
   <p style="margin:8px 0 0">${esc(c.explain||'')}</p>`}}
 drawEval();
}
// ------------------------------------------------------------------ input
function sqAt(e){const b=$('pboard').getBoundingClientRect();const fx=Math.floor((e.clientX-b.left)/b.width*8),ry=Math.floor((e.clientY-b.top)/b.height*8);
 if(fx<0||fx>7||ry<0||ry>7)return null;return 'abcdefgh'[flipB?7-fx:fx]+(flipB?ry+1:8-ry)}
function svgPt(e){const b=$('pboard').getBoundingClientRect();return [(e.clientX-b.left)/b.width*480,(e.clientY-b.top)/b.height*480]}
function pick(from,to){const l=(LEG[from]||[]).filter(u=>u.slice(2,4)===to);return l.find(u=>u.length===5&&u[4]==='q')||l[0]||null}
function bindBoard(){const bd=$('pboard');
 bd.addEventListener('pointerdown',e=>{e.preventDefault();pdown=true;ac();if(G.over||thinking||view!==null||(turn()!==G.color&&!imposing))return;const q=sqAt(e);if(!q)return;
  if(sel&&q!==sel){const u=pick(sel,q);if(u){sel=null;userMove(u);return}}
  const was=sel;if(LEG[q]){sel=q;drag={from:q,was,moved:false,pt:svgPt(e)};try{bd.setPointerCapture(e.pointerId)}catch(_){}}else sel=null;draw()});
 bd.addEventListener('pointermove',e=>{if(!drag||!pdown)return;drag.moved=true;drag.pt=svgPt(e);draw()});
 bd.addEventListener('pointerup',e=>{pdown=false;if(!drag)return;const d=drag;drag=null;
  if(d.moved){const q=sqAt(e);const u=q&&q!==d.from?pick(d.from,q):null;if(u){sel=null;userMove(u);return}}else if(d.was===d.from)sel=null;draw()});
}
document.addEventListener('keydown',e=>{if(!G)return;if(e.key==='ArrowLeft')browse(-1);else if(e.key==='ArrowRight')browse(1)});
window.onSoundOn=()=>{if(G&&G.sans.length)playMove({san:G.sans.at(-1)})};
setup();
"""

PLAY_HTML = _page("Gioca contro Stockfish · PostPartita", "play", PLAY_BODY, SOUND_JS + PLAY_JS)


PUZZLE_BODY = r"""
<style>
.pz{display:grid;grid-template-columns:minmax(0,520px) minmax(0,1fr);gap:20px;align-items:start} @media(max-width:960px){.pz{grid-template-columns:1fr}}
#zboard{width:100%;display:block;border-radius:4px;user-select:none;touch-action:none;cursor:pointer}
.zbtn{display:flex;gap:6px;flex-wrap:wrap;margin-top:12px}
.zbtn button{background:#2b333f;color:#e7eaee;border:0;border-radius:6px;padding:9px 14px;font-size:15px;cursor:pointer;font-family:inherit}
.zbtn button:hover{background:#3a4452} .zbtn button.pri{background:var(--acc);color:var(--acc-ink)} .zbtn button:disabled{opacity:.4;cursor:default}
.zres{font-size:18px;font-weight:700;margin:10px 0 4px}
.zf{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0 12px} .zf button{background:#2b333f;color:#b6bec8;border:0;border-radius:14px;padding:5px 12px;cursor:pointer;font-family:inherit;font-size:13px}
.zf button.on{background:var(--acc);color:var(--acc-ink)}
.zl{max-height:260px;overflow:auto;margin-top:8px} .zl div{padding:5px 8px;border-radius:5px;cursor:pointer;display:flex;gap:8px;align-items:center} .zl div:hover{background:#2b333f} .zl div.on{background:#3a4452}
</style>
<div class="wrap" id="root"><div class="card muted">Caricamento puzzle…</div></div>
"""

PUZZLE_JS = r"""
const $=id=>document.getElementById(id);
async function post(u,b){const r=await fetch(u,{method:'POST',body:JSON.stringify(b)});return r.json()}
let ALL=[],LIST=[],P=null,k=0,fen=null,LEG={},sel=null,drag=null,pdown=false,last=null,state='solve',hinted=false,tries=0,filter='todo',busy=false,arrow=null;
const flipB=()=>P&&P.side==='black';
async function load(){
 const r=await fetch('/api/puzzles').then(r=>r.json());ALL=r.puzzles||[];
 if(!ALL.length){$('root').innerHTML=`<h1>Puzzle</h1><div class="card"><p>Nessun puzzle ancora.</p><p class="muted">I puzzle nascono dai tuoi errori nelle partite analizzate: ogni volta che hai sbagliato (errore, errore grave, occasione persa) la posizione diventa un esercizio “trova la mossa migliore”. Analizza qualche partita dalla pagina <a href="/">Partite</a>.</p></div>`;return}
 $('root').innerHTML=`<h1>Puzzle dai tuoi errori</h1><p class="muted" style="margin-top:0">Ogni posizione è un momento in cui hai sbagliato in una tua partita. Trova la mossa che avrebbe giocato Stockfish.</p>
 <div class="pz"><div><div id="ztop" class="muted small" style="margin-bottom:6px"></div><svg id="zboard" viewBox="0 0 480 480"></svg></div>
 <div><div class="card"><div id="zhead"></div><div id="zres" class="zres"></div><div id="zmsg"></div>
  <div class="zbtn"><button id="bh" onclick="hint()">{{i:bulb}} Suggerimento</button><button id="bs" onclick="solution()">{{i:eye}} Soluzione</button><button id="br" onclick="retry()">{{i:undo}} Riprova</button><button id="bn" class="pri" onclick="nextP()">Prossimo {{i:next}}</button></div></div>
  <div class="card" style="margin-top:14px"><div id="zstat"></div><div class="zf" id="zf"></div><div class="zl" id="zl"></div></div></div></div>`;
 bindBoard();applyFilter();const h=new URLSearchParams(location.hash.slice(1)).get('p');
 if(h&&!LIST.some(p=>p.id===h)&&ALL.some(p=>p.id===h)){filter='all';applyFilter()}
 openPz(h&&LIST.findIndex(p=>p.id===h)>=0?LIST.findIndex(p=>p.id===h):0)}
let FILTERS=[];
function setFilter(j){filter=FILTERS[j][0];applyFilter();openPz(0)}
function applyFilter(){const th=filter.startsWith('t:')?filter.slice(2):null;
 LIST=ALL.filter(p=>filter==='all'?true:filter==='todo'?!(p.progress&&p.progress.solved):filter==='fail'?(p.progress&&!p.progress.clean):p.theme===th);
 if(!LIST.length&&filter==='todo'){LIST=ALL.slice()}
 const solved=ALL.filter(p=>p.progress&&p.progress.solved).length,clean=ALL.filter(p=>p.progress&&p.progress.clean).length,tried=ALL.filter(p=>p.progress).length;
 $('zstat').innerHTML=`<b>${solved}</b> / ${ALL.length} risolti · <span style="color:#81b64c">${clean}</span> al primo colpo${tried?` (${Math.round(clean/tried*100)}% dei tentati)`:''}`;
 const themes=[...new Set(ALL.map(p=>p.theme).filter(Boolean))];
 FILTERS=[['todo','Da fare'],['fail','Da ripassare'],['all','Tutti'],...themes.map(t=>['t:'+t,t])];
 const F=FILTERS;
 $('zf').innerHTML=F.map(([v,l],j)=>`<button class="${filter===v?'on':''}" onclick="setFilter(${j})">${esc(l)}</button>`).join('');
 $('zl').innerHTML=LIST.map((p,i)=>`<div class="${P&&P.id===p.id?'on':''}" onclick="openPz(${i})">${p.progress?p.progress.clean?'<span class="st ok">{{i:check}}</span>':p.progress.solved?'<span class="st sv">{{i:check}}</span>':'<span class="st ko">{{i:x}}</span>':'<span class="st nw">{{i:circle}}</span>'} <span>${CLS[p.played_cls]?icon(p.played_cls,16):''} ${esc(p.label)} · mossa ${Math.ceil(p.ply/2)}</span>${p.theme?`<span class="tag">${esc(p.theme)}</span>`:''}</div>`).join('')}
async function openPz(i){if(!LIST.length){P=null;$('zboard').innerHTML='';$('ztop').textContent='';
  $('zhead').innerHTML='<div style="font-size:17px;font-weight:600">Nessun puzzle in questo filtro</div>';$('zres').textContent='';
  $('zmsg').innerHTML=`<p class="muted">${filter==='fail'?'Non hai puzzle da ripassare: ottimo lavoro.':'Scegli un altro filtro.'}</p>`;['bh','bs','br'].forEach(b=>$(b).disabled=true);return}k=(i+LIST.length)%LIST.length;P=LIST[k];fen=P.fen;last=null;sel=null;state='solve';hinted=false;tries=0;arrow=null;
 history.replaceState(null,'','#p='+encodeURIComponent(P.id));
 LEG=(await post('/api/legal',{fen})).moves;
 const tm=P.side==='white'?'Muove il bianco':'Muove il nero';
 $('ztop').innerHTML=`${esc(P.label)} · ${fmtDate(P.date)}${P.opening?' · '+esc(P.opening):''}`;
 $('zhead').innerHTML=`<div style="font-size:19px;font-weight:700">${P.side==='white'?'○':'●'} ${tm}: trova la mossa migliore</div>
  <div class="muted small" style="margin-top:4px">In partita hai giocato ${fig(esc(P.played_san))} ${icon(P.played_cls,16)} ${CLS[P.played_cls][2].toLowerCase()} · <a href="/game/${encodeURIComponent(P.game_id)}#ply=${P.ply}">apri la partita</a></div>`;
 $('zres').textContent='';$('zmsg').innerHTML='';ui();draw();
 document.querySelectorAll('#zl div').forEach((d,j)=>d.classList.toggle('on',j===k))}
function ui(){$('bh').disabled=state!=='solve'||hinted;$('bs').disabled=state==='done';$('br').disabled=state==='solve'&&!last}
async function attempt(u){if(busy||state!=='solve')return;busy=true;sel=null;
 const r=await post('/api/play',{fen,uci:u});const prev=fen;fen=r.fen;last=u;playMove({san:r.san});draw();tries++;
 let ok=u===P.best_uci,cls=null;
 if(!ok&&u!==P.uci_played){$('zres').innerHTML='<span class="muted">Controllo…</span>';
  try{const e=await post('/api/eval',{fen:r.fen,prev,uci:u});cls=e.cls;ok=['best','brilliant','great','excellent'].includes(cls)}catch(_){}}
 if(ok){state='done';doneSound();
  $('zres').innerHTML=`<span style="color:#8fd18a">Giusto: ${fig(esc(r.san))}</span>`;
  const extra=u===P.best_uci?'':` (Stockfish preferiva ${fig(esc(P.best_san))}, ma anche la tua è ottima)`;
  $('zmsg').innerHTML=`<p style="margin:6px 0">${hinted?'Risolto con suggerimento.':tries>1?'Risolto al tentativo '+tries+'.':'Al primo colpo!'}${extra}</p><div id="zline" class="muted small"></div>`;
  const p=await post('/api/puzzles/result',{id:P.id,solved:true,clean:tries===1&&!hinted});P.progress=p;showLine(r.fen)}
 else{wrongSound();const p=await post('/api/puzzles/result',{id:P.id,solved:false,clean:false});P.progress=p;
  $('zres').innerHTML=`<span style="color:#f08a83">${fig(esc(r.san))} non è la mossa giusta</span>`;
  $('zmsg').innerHTML=`<p class="muted" style="margin:6px 0">${u===P.uci_played?'È la stessa mossa della partita! ':cls?CLS[cls][2]+'. ':''}Riprova o chiedi un suggerimento.</p>`;
  setTimeout(()=>{if(state==='solve'&&last===u){fen=P.fen;last=null;draw();ui()}},900)}
 busy=false;ui();refreshList()}
async function showLine(f){try{const r=await post('/api/line',{fen:f,n:6});const el=$('zline');if(el&&r.line)el.innerHTML=`Continuazione: ${fig(esc(r.line))} <span>(${esc(r.eval_str)})</span>`}catch(_){}}
function hint(){if(state!=='solve')return;hinted=true;sel=P.best_uci.slice(0,2);
 $('zmsg').innerHTML=`<p style="margin:6px 0">Muovi il pezzo evidenziato.${P.theme?` Tema: <b>${esc(P.theme)}</b>.`:''}</p>`;draw();ui()}
async function solution(){if(state==='done')return;state='done';fen=P.fen;sel=null;arrow=P.best_uci;
 if(!P.progress||!P.progress.attempts){P.progress=await post('/api/puzzles/result',{id:P.id,solved:false,clean:false})}
 $('zres').innerHTML=`<span style="color:#f7c045">Soluzione: ${fig(esc(P.best_san))}</span>`;
 $('zmsg').innerHTML='<div id="zline" class="muted small"></div>';draw();ui();
 const r=await post('/api/play',{fen:P.fen,uci:P.best_uci});showLine(r.fen);refreshList()}
function retry(){openPz(k)}
function nextP(){applyFilter();const i=LIST.findIndex(p=>p.id===P.id);openPz(i>=0?i+1:0)}
function refreshList(){const keep=P;applyFilter();document.querySelectorAll('#zl div').forEach((d,j)=>d.classList.toggle('on',LIST[j]&&LIST[j].id===keep.id))}
function XY(q){const f=q.charCodeAt(0)-97,r=+q[1]-1;return flipB()?[(7-f)*60,r*60]:[f*60,(7-r)*60]}
function draw(){if(!P)return;const fp=fen.split(' ')[0],PM={};let s='';
 for(let r=0;r<8;r++)for(let f=0;f<8;f++)s+=`<rect x="${f*60}" y="${r*60}" width="60" height="60" fill="${(r+f)%2?'#7f97aa':'#e6e1d3'}"/>`;
 for(let i=0;i<8;i++){const file='abcdefgh'[flipB()?7-i:i],rank=flipB()?i+1:8-i;
  s+=`<text x="${i*60+52}" y="476" font-size="11" font-weight="700" fill="${i%2?'#e6e1d3':'#7f97aa'}">${file}</text><text x="3" y="${i*60+13}" font-size="11" font-weight="700" fill="${i%2?'#7f97aa':'#e6e1d3'}">${rank}</text>`}
 if(last)for(const q of [last.slice(0,2),last.slice(2,4)]){const [x,y]=XY(q);s+=`<rect x="${x}" y="${y}" width="60" height="60" fill="#e9c46a" opacity=".5"/>`}
 if(sel){const [x,y]=XY(sel);s+=`<rect x="${x}" y="${y}" width="60" height="60" fill="#e9c46a" opacity=".8"/>`}
 fp.split('/').forEach((row,ri)=>{let fi=0;for(const ch of row){if(/\d/.test(ch)){fi+=+ch;continue}
  const q='abcdefgh'[fi]+(8-ri),[x,y]=XY(q);PM[q]=(ch===ch.toUpperCase()?'w':'b')+ch.toUpperCase();
  if(!(drag&&drag.moved&&q===drag.from))s+=`<image href="/pieces/${PM[q]}.svg" x="${x}" y="${y}" width="60" height="60"/>`;fi++}});
 if(sel&&state==='solve'&&!last)for(const t of new Set((LEG[sel]||[]).map(u=>u.slice(2,4)))){const [x,y]=XY(t);
  s+=PM[t]?`<circle cx="${x+30}" cy="${y+30}" r="26" fill="none" stroke="rgba(0,0,0,.2)" stroke-width="6"/>`:`<circle cx="${x+30}" cy="${y+30}" r="10" fill="rgba(0,0,0,.2)"/>`}
 if(arrow){const [x1,y1]=XY(arrow.slice(0,2)),[x2,y2]=XY(arrow.slice(2,4));const ax=x1+30,ay=y1+30,bx=x2+30,by=y2+30,L=Math.hypot(bx-ax,by-ay),ux=(bx-ax)/L,uy=(by-ay)/L,ex=bx-ux*16,ey=by-uy*16;
  s+=`<g opacity=".85"><line x1="${ax}" y1="${ay}" x2="${ex}" y2="${ey}" stroke="#81b64c" stroke-width="11" stroke-linecap="round"/><polygon points="${bx},${by} ${ex-uy*16},${ey+ux*16} ${ex+uy*16},${ey-ux*16}" fill="#81b64c"/></g>`}
 if(drag&&drag.moved&&PM[drag.from])s+=`<image href="/pieces/${PM[drag.from]}.svg" x="${drag.pt[0]-33}" y="${drag.pt[1]-33}" width="66" height="66"/>`;
 $('zboard').innerHTML=s}
function sqAt(e){const b=$('zboard').getBoundingClientRect();const fx=Math.floor((e.clientX-b.left)/b.width*8),ry=Math.floor((e.clientY-b.top)/b.height*8);
 if(fx<0||fx>7||ry<0||ry>7)return null;return 'abcdefgh'[flipB()?7-fx:fx]+(flipB()?ry+1:8-ry)}
function svgPt(e){const b=$('zboard').getBoundingClientRect();return [(e.clientX-b.left)/b.width*480,(e.clientY-b.top)/b.height*480]}
function pick(from,to){const l=(LEG[from]||[]).filter(u=>u.slice(2,4)===to);return l.find(u=>u.length===5&&u[4]==='q')||l[0]||null}
function bindBoard(){const bd=$('zboard');
 bd.addEventListener('pointerdown',e=>{e.preventDefault();pdown=true;ac();if(state!=='solve'||busy||last)return;const q=sqAt(e);if(!q)return;
  if(sel&&q!==sel){const u=pick(sel,q);if(u){attempt(u);return}}
  const was=sel;if(LEG[q]){sel=q;drag={from:q,was,moved:false,pt:svgPt(e)};try{bd.setPointerCapture(e.pointerId)}catch(_){}}else if(!hinted)sel=null;draw()});
 bd.addEventListener('pointermove',e=>{if(!drag||!pdown)return;drag.moved=true;drag.pt=svgPt(e);draw()});
 bd.addEventListener('pointerup',e=>{pdown=false;if(!drag)return;const d=drag;drag=null;
  if(d.moved){const q=sqAt(e);const u=q&&q!==d.from?pick(d.from,q):null;if(u){attempt(u);return}}else if(d.was===d.from&&!hinted)sel=null;draw()})}
document.addEventListener('keydown',e=>{if(e.key==='ArrowRight'&&P)nextP()});
load();
"""

PUZZLE_HTML = _page("Puzzle · PostPartita", "puzzle", PUZZLE_BODY, SOUND_JS + PUZZLE_JS)


PREP_BODY = r"""
<style>
.ptabs{display:flex;gap:4px;border-bottom:1px solid var(--line);margin:0 0 20px}
.ptabs button{background:none;border:0;color:var(--mu);font:inherit;font-weight:500;padding:10px 14px;cursor:pointer;border-bottom:2px solid transparent;margin-bottom:-1px;display:flex;gap:8px;align-items:center}
.ptabs button.on{color:var(--tx);border-bottom-color:var(--acc)} .ptabs button.on .i{color:var(--acc)}
.pform{display:flex;gap:10px;flex-wrap:wrap;align-items:center} .pform input{flex:1 1 220px;min-width:0}
.recent{display:flex;gap:6px;flex-wrap:wrap;margin-top:10px} .recent button{background:var(--s2);border:1px solid var(--line2);color:var(--tx2);border-radius:14px;padding:4px 11px;font:inherit;font-size:13px;cursor:pointer}
.recent button:hover{color:var(--tx);border-color:var(--s3)}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:16px} @media(max-width:900px){.g2{grid-template-columns:1fr}}
.kpis{display:flex;gap:28px;flex-wrap:wrap} .kpi .v{font-size:26px;font-weight:600;letter-spacing:-.02em;font-variant-numeric:tabular-nums} .kpi .l{color:var(--mu);font-size:13px}
.mv{display:grid;grid-template-columns:58px 1fr 46px 46px;gap:10px;align-items:center;padding:6px 0;font-variant-numeric:tabular-nums}
.mv .bar{height:8px;background:var(--s2);border-radius:4px;overflow:hidden} .mv .bar div{height:100%;background:var(--acc);border-radius:4px}
.mv .n{color:var(--mu);font-size:13px;text-align:right} .mv b{font-weight:600;white-space:nowrap}
.sc{font-weight:600;text-align:right}
.line{background:var(--s2);border-radius:8px;padding:10px 12px;margin:8px 0 12px;line-height:1.7}
.weak li{margin:6px 0} .weak{padding-left:20px;margin:0}
.bands td,.bands th{padding:9px 8px;text-align:left;border-bottom:1px solid var(--line)} .bands th{font-weight:500;color:var(--mu);font-size:13px}
.bands tbody tr{cursor:pointer} .bands tbody tr:hover{background:#232934} .bands tr.on{background:rgba(211,165,74,.1)}
.sub{font-size:14px;font-weight:600;margin:14px 0 6px;color:var(--tx2)}
.ot2 td{padding:6px 0;border-bottom:1px solid var(--line)} .ot2 td.r{text-align:right;color:var(--mu);font-variant-numeric:tabular-nums;white-space:nowrap;padding-left:10px}
.flt{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px} .flt select{min-width:150px}
@media(max-width:640px){.kpis{gap:18px} .kpi .v{font-size:22px} .mv{grid-template-columns:62px 1fr 40px 42px;gap:8px}}
</style>
<div class="wrap">
 <div class="phead"><div><h1>Prepara la partita</h1><div class="muted">Studia un avversario prima di affrontarlo, oppure guarda come te la cavi contro una fascia di Elo.</div></div></div>
 <div class="ptabs"><button id="t-opp" onclick="tab('opp')">{{i:search}} Avversario</button><button id="t-lvl" onclick="tab('lvl')">{{i:chart}} Livello</button></div>
 <div id="opp">
  <div class="card"><div class="pform">
   <input id="ou" placeholder="Username dell'avversario" autocomplete="off" autocapitalize="off" spellcheck="false">
   <select id="os"><option value="chess.com">chess.com</option><option value="lichess">Lichess</option></select>
   <button class="btn" onclick="scout()">{{i:search}} Prepara</button></div>
   <div class="recent" id="orec"></div></div>
  <div id="ores" style="margin-top:16px"></div>
 </div>
 <div id="lvl" style="display:none"><div id="lres"><div class="card muted">Caricamento…</div></div></div>
</div>
"""

PREP_JS = r"""
const $=id=>document.getElementById(id);
async function post(u,b){const r=await fetch(u,{method:'POST',body:JSON.stringify(b)});return r.json()}
const ls=(k,d)=>{try{return localStorage.getItem(k)??d}catch(e){return d}},lsSet=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
const scol=s=>s==null?'#8f99a6':s>=60?'#8fd18a':s>=45?'#e8b53e':'#f08a83';
const pct=s=>s==null?'–':s+'%';
let OPP=null,LVL=null,LSEL=null,LF={site:'',tc:''};
function tab(t){for(const k of ['opp','lvl']){$(k).style.display=k===t?'':'none';$('t-'+k).classList.toggle('on',k===t)}
 history.replaceState(null,'','#'+t);lsSet('pp_prep_tab',t);if(t==='lvl'&&!LVL)loadLevel()}
function recent(){let r=[];try{r=JSON.parse(ls('pp_prep_recent','[]'))}catch(e){}return r}
function drawRecent(){const r=recent();$('orec').innerHTML=r.length?'<span class="muted small" style="align-self:center">Recenti:</span>'+r.map((x,i)=>`<button onclick="pickRecent(${i})">${esc(x.u)}<span class="muted"> · ${x.s==='lichess'?'Lichess':'chess.com'}</span></button>`).join(''):''}
function pickRecent(i){const x=recent()[i];$('ou').value=x.u;$('os').value=x.s;scout()}
async function scout(tc){const u=$('ou').value.trim().replace(/^@/,''),s=$('os').value;if(!u){$('ou').focus();return}
 $('ores').innerHTML=`<div class="card muted">Scarico le partite pubbliche di ${esc(u)}…</div>`;
 const r=await post('/api/prep/opponent',{user:u,site:s,tc:tc||''});
 if(r.error){$('ores').innerHTML=`<div class="err">${esc(r.error)}</div>`;return}
 const rc=recent().filter(x=>!(x.u.toLowerCase()===u.toLowerCase()&&x.s===s));rc.unshift({u:r.user||u,s});lsSet('pp_prep_recent',JSON.stringify(rc.slice(0,6)));drawRecent();
 OPP=r;drawOpp()}
function mvRows(rows,prefix,them){return rows.map(m=>`<div class="mv"><b>${prefix||''}${fig(esc(m.san))}</b><div class="bar"><div style="width:${m.share}%"></div></div><span class="n">${m.share}%</span><span class="sc" style="color:${scol(them&&m.score!=null?100-m.score:m.score)}">${pct(m.score)}</span></div>`).join('')}
function opTable(ops,them){return ops.length?`<table class="ot2" style="width:100%">${ops.map(o=>`<tr><td>${esc(o.opening)}</td><td class="r">${o.games} ${o.games===1?'partita':'partite'}</td><td class="r" style="color:${scol(them&&o.score!=null?100-o.score:o.score)};font-weight:600">${pct(o.score)}</td></tr>`).join('')}</table>`:'<div class="muted small">Nessuna partita.</div>'}
function sanLine(sans){return sans.map((s,i)=>(i%2?'':`${i/2+1}.`)+fig(esc(s))).join(' ')}
function trainBtn(line,youColor,title){if(!line||!line.ucis.length)return '';
 const h=new URLSearchParams({from:line.ucis.join(','),c:youColor,t:title,lv:OPP.level}).toString();
 return `<a class="btn sm" href="/gioca#${h}">{{i:play}} Allenati da questa posizione</a>`}
function simBtn(youColor){const h=new URLSearchParams({sim:`${OPP.site}:${OPP.user}`,c:youColor}).toString();
 return `<a class="btn sm" href="/gioca#${h}">{{i:pawn}} Gioca contro ${esc(OPP.user)} simulato, col ${youColor==='white'?'bianco':'nero'}</a>`}
function drawOpp(){const r=OPP;if(!r.games){$('ores').innerHTML=`<div class="card">Nessuna partita recente di <b>${esc(r.user)}</b>${r.time_class?' in questa cadenza':''}.</div>`;return}
 const tcs=r.time_classes.length>1?`<select onchange="scout(this.value)" style="min-width:170px"><option value="">Tutte le cadenze (${r.time_classes.reduce((a,t)=>a+t.games,0)})</option>${r.time_classes.map(t=>`<option value="${t.id}" ${r.time_class===t.id?'selected':''}>${esc(t.label)} (${t.games})</option>`).join('')}</select>`:'';
 const W=r.white,B=r.black,nm=esc(r.user);
 let replies=B.replies.map(x=>`<div class="sub">Contro 1.${fig(esc(x.vs))} <span class="muted small">(${x.games})</span></div>${mvRows(x.moves,'1…',1)}`).join('');
 $('ores').innerHTML=`
 <div class="card"><div style="display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;align-items:flex-start">
  <div><div style="font-size:20px;font-weight:600">${nm}</div><div class="muted small">${r.site==='lichess'?'Lichess':'chess.com'} · ${r.games} partite dal ${fmtDate(r.since)}</div></div>${tcs}</div>
  <div class="kpis" style="margin-top:14px">
   ${r.ratings.map(x=>`<div class="kpi"><div class="v">${x.rating||'–'}</div><div class="l">${esc(x.label)}</div></div>`).join('')}
   <div class="kpi"><div class="v">${r.record.score}%</div><div class="l">punti fatti (${r.record.win}V ${r.record.draw}P ${r.record.loss}S)</div></div>
   ${r.h2h?`<div class="kpi"><div class="v" style="color:${scol(r.h2h.score)}">${r.h2h.win}–${r.h2h.draw}–${r.h2h.loss}</div><div class="l">tu contro di lui (V–P–S)</div></div>`:''}
  </div></div>
 ${r.weak.length?`<div class="card" style="margin-top:16px"><h2>Dove puoi colpirlo</h2><ul class="weak">${r.weak.map(w=>`<li>${esc(w)}</li>`).join('')}</ul></div>`:''}
 <div class="g2" style="margin-top:16px">
  <div class="card"><h2><span class="sw w"></span>Quando ha il bianco <span class="muted small" style="font-weight:400">${W.record.games} partite · ${pct(W.record.score)}</span></h2>
   <div style="margin:-4px 0 14px">${simBtn('black')}</div><div class="sub" style="margin-top:0">Prima mossa</div>${mvRows(W.first,'1.',1)||'<div class="muted small">–</div>'}
   ${W.line.ucis.length?`<div class="sub">La sua linea tipica <span class="muted small">(${W.line.games} partite)</span></div><div class="line">${sanLine(W.line.sans)}</div>${trainBtn(W.line,'black',`Linea tipica di ${r.user} col bianco`)}`:''}
   <div class="sub">Aperture</div>${opTable(W.openings,1)}</div>
  <div class="card"><h2><span class="sw b"></span>Quando ha il nero <span class="muted small" style="font-weight:400">${B.record.games} partite · ${pct(B.record.score)}</span></h2>
   <div style="margin:-4px 0 14px">${simBtn('white')}</div>
   ${replies||'<div class="muted small">–</div>'}
   ${B.line.ucis.length?`<div class="sub">La sua linea tipica <span class="muted small">(${B.line.games} partite)</span></div><div class="line">${sanLine(B.line.sans)}</div>${trainBtn(B.line,'white',`Linea tipica di ${r.user} col nero`)}`:''}
   <div class="sub">Aperture</div>${opTable(B.openings,1)}</div>
 </div>
 <p class="muted small" style="margin-top:12px">Le percentuali sono i punti che fa lui con quella mossa o apertura: in verde dove rende poco (buono per te), in rosso dove è più forte. Allenandoti, l'avversario è ${esc(r.level_label)}: gioca come una persona del suo livello.</p>`}
// ------------------------------------------------------------------ level
async function loadLevel(){const r=await post('/api/prep/level',{site:LF.site,tc:LF.tc,...(LSEL?{lo:LSEL,hi:LSEL+100}:{})});LVL=r;drawLevel()}
function pickBand(lo){LSEL=lo;loadLevel()}
function drawLevel(){const r=LVL;
 if(!r.total){$('lres').innerHTML=`<div class="card"><p style="margin-top:0">Servono partite con l'Elo dell'avversario.</p><p class="muted" style="margin-bottom:0">Scarica le tue partite dalla pagina <a href="/">Partite</a>: qui vedrai quanti punti fai contro ogni fascia (1200, 1300, 1400…), cosa giocano e dove sbagli.</p></div>`;return}
 if(LSEL==null){const best=[...r.overview].sort((a,b)=>b.games-a.games)[0];LSEL=best.lo;return loadLevel()}
 const flt=`<div class="flt"><select onchange="LF.site=this.value;LSEL=null;loadLevel()"><option value="">chess.com e Lichess</option>${r.sites.map(s=>`<option value="${s}" ${LF.site===s?'selected':''}>Solo ${s==='lichess'?'Lichess':'chess.com'}</option>`).join('')}</select>
  <select onchange="LF.tc=this.value;LSEL=null;loadLevel()"><option value="">Tutte le cadenze</option>${['bullet','blitz','rapid','daily'].map(t=>`<option value="${t}" ${LF.tc===t?'selected':''}>${{bullet:'Bullet',blitz:'Blitz',rapid:'Rapid',daily:'Per corrispondenza'}[t]}</option>`).join('')}</select></div>`;
 const tbl=`<div class="card"><h2>Come vai contro ogni fascia</h2><div style="overflow-x:auto"><table class="bands" style="width:100%"><thead><tr><th>Elo avversario</th><th>Partite</th><th>Punti</th><th>V–P–S</th><th>La tua precisione</th></tr></thead><tbody>
  ${r.overview.map(o=>`<tr class="${LSEL===o.lo?'on':''}" onclick="pickBand(${o.lo})"><td><b>${o.lo}–${o.hi}</b></td><td>${o.games}</td><td style="color:${scol(o.score)};font-weight:600">${pct(o.score)}</td><td class="muted">${o.win}–${o.draw}–${o.loss}</td><td>${o.acc??'<span class="muted">–</span>'}</td></tr>`).join('')}
  </tbody></table></div><p class="muted small" style="margin-bottom:0">Tocca una fascia per vedere i dettagli. Gli Elo di chess.com e Lichess non sono uguali: per confronti precisi filtra per sito.</p></div>`;
 let det='';
 if(r.range){const W=r.white||{},B=r.black||{};const lv=r.level;
  const vs=W.vs;const trainVs=vs&&vs.replies.length?`<a class="btn gray sm" href="/gioca#${new URLSearchParams({from:[vs.uci,vs.replies[0].uci].join(','),c:'white',t:`1.${vs.your} ${vs.replies[0].san}, come i ${r.range.lo}–${r.range.hi}`,lv}).toString()}">{{i:play}} Allenati su 1.${esc(vs.your)} ${esc(vs.replies[0].san)}</a>`:'';
  det=`<div class="card" style="margin-top:16px"><div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:center"><h2 style="margin:0">Contro ${r.range.lo}–${r.range.hi}</h2>
   <div style="display:flex;gap:8px;flex-wrap:wrap"><a class="btn sm" href="/gioca#${new URLSearchParams({lv}).toString()}">{{i:pawn}} Gioca contro ${esc(r.level_label)}</a>${trainVs}</div></div>
   <div class="kpis" style="margin-top:14px">
    <div class="kpi"><div class="v" style="color:${scol(r.record.score)}">${pct(r.record.score)}</div><div class="l">punti (${r.record.win}V ${r.record.draw}P ${r.record.loss}S)</div></div>
    ${r.acc!=null?`<div class="kpi"><div class="v">${r.acc}</div><div class="l">precisione media</div></div>`:''}
    ${r.errors?`<div class="kpi"><div class="v">${r.errors.blunder}</div><div class="l">errori gravi a partita</div></div><div class="kpi"><div class="v">${r.errors.mistake}</div><div class="l">errori a partita</div></div>`:''}
   </div>
   ${r.tips&&r.tips.length?`<ul class="weak" style="margin-top:14px">${r.tips.map(t=>`<li>${esc(t)}</li>`).join('')}</ul>`:''}
   ${r.analysed!=null&&r.analysed<r.record.games?`<p class="muted small" style="margin-bottom:0">Precisione ed errori su ${r.analysed} partite analizzate su ${r.record.games}.</p>`:''}</div>
  ${r.record.games?`<div class="g2" style="margin-top:16px">
   <div class="card"><h2><span class="sw w"></span>Quando hai il bianco <span class="muted small" style="font-weight:400">${W.record.games} partite · ${pct(W.record.score)}</span></h2>
    ${vs?`<div class="sub" style="margin-top:0">Come rispondono a 1.${fig(esc(vs.your))}</div>${mvRows(vs.replies,'1…')}`:''}
    <div class="sub">Aperture che incontri</div>${opTable(W.openings)}</div>
   <div class="card"><h2><span class="sw b"></span>Quando hai il nero <span class="muted small" style="font-weight:400">${B.record.games} partite · ${pct(B.record.score)}</span></h2>
    ${B.first&&B.first.length?`<div class="sub" style="margin-top:0">Cosa giocano alla prima mossa</div>${mvRows(B.first,'1.')}`:''}
    <div class="sub">Aperture che incontri</div>${opTable(B.openings)}</div></div>
   ${r.tactics&&r.tactics.length?`<div class="card" style="margin-top:16px"><h2>Tattiche a questo livello</h2><table class="ot2" style="width:100%">${r.tactics.map(t=>`<tr><td>${esc(t.label)}</td><td class="r">concessa ${t.allowed}</td><td class="r">sfuggita ${t.missed}</td><td class="r">trovata ${t.found}</td></tr>`).join('')}</table></div>`:''}
   <p class="muted small" style="margin-top:12px">Qui le percentuali sono i punti che fai tu.</p>`:''}`}
 $('lres').innerHTML=flt+tbl+det}
// ------------------------------------------------------------------ start
$('ou').addEventListener('keydown',e=>{if(e.key==='Enter')scout()});
$('os').value=ls('pp_prep_site','chess.com');$('os').onchange=()=>lsSet('pp_prep_site',$('os').value);
drawRecent();
tab(location.hash.slice(1)==='lvl'?'lvl':location.hash.slice(1)==='opp'?'opp':ls('pp_prep_tab','opp'));
"""

PREP_HTML = _page("Prepara · PostPartita", "prep", PREP_BODY, PREP_JS)
