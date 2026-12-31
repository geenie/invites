#!/usr/bin/env python3
"""Interactive prototypes of alternatives to a long scrolling hero (all based on layout B).
Reads bride/index.html and writes docs/previews/flow-*.html and docs/previews/flows.html. The live site is not changed."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (ROOT / "bride" / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "docs" / "previews"
OUT.mkdir(parents=True, exist_ok=True)

# Children of .hero .in-wrap: 1 ganesha 2 namah 3 guest 4 orn 5 blessing 6 video 7 names 8 date/venue/tag 9 cue

TIGHT = """
.hero{height:100svh;min-height:560px;display:flex;flex-direction:column;overflow:hidden}
.garland{flex:none;max-height:21svh;object-fit:cover;object-position:top}
.hero .in-wrap{flex:1;min-height:0;display:flex;flex-direction:column;width:100%;margin-top:-8vw;padding-bottom:calc(10px + env(safe-area-inset-bottom))}
.hero .in-wrap>:nth-child(6){order:7}.hero .in-wrap>:nth-child(7){order:6}.hero .in-wrap>:nth-child(8){order:8}.hero .in-wrap>:nth-child(9){order:9}
.ganesha{width:54px;margin:0 auto 2px}
.namah{font-size:.68rem}
.guest{font-size:1.05rem;margin:4px 0 -2px}
.hero .in-wrap>.orn{display:none}
.blessing{font-size:.94rem;line-height:1.32;margin-top:6px}
.hero .in-wrap>:nth-child(7) h1.names{font-size:clamp(1.9rem,9.6vw,2.5rem)}
.with{font-size:1.7rem}
.son{font-size:.82rem;margin-top:4px;line-height:1.25}
.stage{flex:1 1 0;min-height:120px;width:100%;margin:6px auto;display:flex;align-items:center;justify-content:center}
.stage .couple{height:100%;width:auto;max-width:80%;object-fit:contain}
.hero .in-wrap>:nth-child(8) .orn{display:none}
.date{font-size:.98rem;line-height:1.35}
.venue-line{font-size:.95rem}
.tag{font-size:.88rem;margin-top:4px}
.tag-script{font-size:.82rem;line-height:1.4}
.cue{margin-top:4px}.cue span{height:14px}
"""

FLOWS = {
 "S1": ("One screen, no scrolling", "Layout B squeezed to fit one phone screen. The video takes whatever height is left, so it works on small and large phones. Scroll only to continue to the countdown.",
        TIGHT, ""),
 "S2": ("Tap to open", "A closed gate with a seal. One tap opens it and reveals the one-screen invitation. No scrolling to see the main message.",
        TIGHT + """
#gate{position:fixed;inset:0;z-index:100;display:flex;pointer-events:auto}
#gate .p{flex:1;background:linear-gradient(160deg,#6b1230,#4b0c21);position:relative;transition:transform 1.1s cubic-bezier(.7,0,.2,1)}
#gate .p::after{content:"";position:absolute;inset:14px;border:1px solid rgba(227,201,135,.55)}
#gate .l::after{border-right:0}#gate .r::after{border-left:0}
#gate .seal{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:101;text-align:center;color:#f3dcae;transition:opacity .5s,transform .8s}
#gate .seal i{display:grid;place-items:center;width:104px;height:104px;margin:0 auto 18px;border-radius:50%;border:1px solid var(--gold-l);background:radial-gradient(circle,#8a1c40,#4b0c21);font:normal 2.1rem var(--script);color:var(--gold-l);box-shadow:0 0 0 8px rgba(184,146,58,.18);animation:sealp 2.2s ease-in-out infinite}
@keyframes sealp{50%{transform:scale(1.06);box-shadow:0 0 0 14px rgba(184,146,58,.1)}}
#gate .seal b{display:block;font:500 .78rem var(--caps);letter-spacing:.3em}
#gate .seal em{display:block;font-size:1.15rem;margin-top:6px;color:var(--gold-l)}
#gate.open .l{transform:translateX(-101%)}#gate.open .r{transform:translateX(101%)}
#gate.open .seal{opacity:0;transform:translate(-50%,-50%) scale(1.5)}
body.locked{overflow:hidden}
""", """
const g=document.createElement('div'); g.id='gate';
g.innerHTML='<div class="p l"></div><div class="p r"></div><div class="seal"><i>N &amp; Z</i><b>NIVEDITA &amp; ZEEL</b><em>Tap to open your invitation</em></div>';
document.body.appendChild(g); document.body.classList.add('locked');
g.addEventListener('click',()=>{g.classList.add('open'); document.body.classList.remove('locked'); setTimeout(()=>g.remove(),1300)});
"""),
 "S3": ("Swipe cards", "Three cards you swipe sideways: invitation, the couple, the details. Dots show where you are. The rest of the page is one tap away.",
        """
.hero{display:none}
#deck{position:relative;height:100svh;min-height:560px;overflow:hidden}
#deck .garland{position:absolute;left:0;right:0;top:0;z-index:2;pointer-events:none;max-height:20svh;object-fit:cover;object-position:top}
#slides{display:flex;height:100%;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;-webkit-overflow-scrolling:touch}
#slides::-webkit-scrollbar{display:none}
.sl{flex:0 0 100%;scroll-snap-align:center;display:flex;flex-direction:column;justify-content:center;align-items:stretch;text-align:center;padding:19svh 22px 70px}
.sl .ganesha{width:64px;margin:0 auto 4px}
.sl .stage{margin:0 auto;width:min(300px,76vw)}
.sl .names{font-size:clamp(2.2rem,11vw,3rem)}
.sl .orn{margin:10px auto}.sl .date,.st .date{font-size:1rem;letter-spacing:.02em}
.sl .btns{margin-top:20px;display:grid;gap:10px;justify-items:center}
#dots{position:absolute;left:0;right:0;bottom:calc(18px + env(safe-area-inset-bottom));z-index:3;display:flex;justify-content:center;gap:10px}
#dots i{width:8px;height:8px;border-radius:50%;background:rgba(184,146,58,.35);transition:.3s}
#dots i.on{background:var(--maroon);width:26px;border-radius:99px}
#hint{position:absolute;right:16px;top:50%;z-index:3;color:var(--gold);font:600 .7rem var(--caps);letter-spacing:.2em;writing-mode:vertical-rl;animation:nudge 1.6s ease-in-out infinite;pointer-events:none;transition:opacity .4s}
@keyframes nudge{50%{transform:translateX(6px)}}
""", """
const W=document.querySelector('.hero .in-wrap'), K=[...W.children];
const [gan,nam,gue,orn,ble,stg,nms,dat,cue]=K, garland=document.querySelector('.garland');
const tag=dat.querySelector('.tag'), tagS=dat.querySelector('.tag-script');
const mk=(...n)=>{const d=document.createElement('div');d.className='sl';n.filter(Boolean).forEach(x=>d.appendChild(x));return d};
const s3=mk(tag,tagS); s3.insertAdjacentHTML('beforeend','<div class="orn"><i></i><i></i><i></i></div><div class="btns"><a class="btn" href="#events">See the celebrations</a><a class="btn ghost" href="#rsvp">RSVP</a></div>');
const s1=mk(gan,nam,gue,orn,ble,nms), s2=mk(stg,dat);
[s1,s2,s3].forEach(s=>s.querySelectorAll('*').forEach(e=>{e.style.animation='none';e.style.opacity=1;e.style.transform=e.style.transform}));
document.querySelectorAll('.hero-seq>*').forEach(e=>{e.style.opacity=1});
[...W.querySelectorAll('*')].forEach(e=>{e.style.opacity=1});
const deck=document.createElement('section'); deck.id='deck'; deck.style.padding=0;
const sl=document.createElement('div'); sl.id='slides'; sl.append(s1,s2,s3);
const dots=document.createElement('div'); dots.id='dots'; dots.innerHTML='<i class="on"></i><i></i><i></i>';
const hint=document.createElement('div'); hint.id='hint'; hint.textContent='SWIPE';
deck.append(garland,sl,dots,hint); document.querySelector('.hero').after(deck);
sl.addEventListener('scroll',()=>{const i=Math.round(sl.scrollLeft/sl.clientWidth); dots.querySelectorAll('i').forEach((d,n)=>d.classList.toggle('on',n===i)); hint.style.opacity=i===0?1:0},{passive:true});
dots.querySelectorAll('i').forEach((d,n)=>d.onclick=()=>sl.scrollTo({left:n*sl.clientWidth,behavior:'smooth'}));
addEventListener('keydown',e=>{if(e.key==='ArrowRight')sl.scrollBy({left:sl.clientWidth,behavior:'smooth'});if(e.key==='ArrowLeft')sl.scrollBy({left:-sl.clientWidth,behavior:'smooth'})});
"""),
 "S4": ("Story mode", "Like Instagram stories: three steps advance by themselves with a progress bar. Tap the right side for next, the left for back, press and hold to pause.",
        """
.hero{display:none}
#story2{position:fixed;inset:0;z-index:100;background:var(--ivory);background-image:radial-gradient(60% 40% at 90% 8%,rgba(246,196,170,.45),transparent 70%),radial-gradient(55% 35% at 5% 60%,rgba(250,222,190,.5),transparent 70%);overflow:hidden;user-select:none;-webkit-user-select:none}
#story2 .garland{position:absolute;left:0;right:0;top:0;max-height:20svh;object-fit:cover;object-position:top;z-index:1}
#bars{position:absolute;left:12px;right:12px;top:calc(10px + env(safe-area-inset-top));z-index:5;display:flex;gap:5px}
#bars i{flex:1;height:3px;border-radius:3px;background:rgba(107,18,48,.18);overflow:hidden}
#bars i b{display:block;height:100%;width:0;background:var(--maroon)}
#bars i.done b{width:100%}
.st{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;text-align:center;padding:19svh 22px 70px;opacity:0;transform:translateY(14px);transition:opacity .5s,transform .5s;pointer-events:none}
.st.on{opacity:1;transform:none;pointer-events:auto}
.st .ganesha{width:64px;margin:0 auto 4px}.st .stage{margin:0 auto;width:min(300px,76vw)}
.st .names{font-size:clamp(2.2rem,11vw,3rem)}.st .orn{margin:10px auto}
.st .btns{margin-top:20px;display:grid;gap:10px;justify-items:center}
#tapL,#tapR{position:absolute;top:0;bottom:90px;width:38%;z-index:4}#tapL{left:0}#tapR{right:0}
#story2.gone{opacity:0;pointer-events:none;transition:opacity .6s}
#skip{position:absolute;right:14px;top:calc(22px + env(safe-area-inset-top));z-index:6;background:none;border:0;font:600 .66rem var(--caps);letter-spacing:.18em;color:var(--maroon);padding:8px}
""", """
const W=document.querySelector('.hero .in-wrap'), K=[...W.children];
const [gan,nam,gue,orn,ble,stg,nms,dat,cue]=K, garland=document.querySelector('.garland');
const tag=dat.querySelector('.tag'), tagS=dat.querySelector('.tag-script');
[...W.querySelectorAll('*')].forEach(e=>{e.style.opacity=1;e.style.animationDelay='0s'});
const mk=(...n)=>{const d=document.createElement('div');d.className='st';n.filter(Boolean).forEach(x=>{x.style.animation='none';x.style.opacity=1;x.style.transform='none';d.appendChild(x)});return d};
const t3=mk(tag,tagS); t3.insertAdjacentHTML('beforeend','<div class="orn"><i></i><i></i><i></i></div><div class="btns"><button class="btn" id="open2">Open the invitation</button></div>');
const steps=[mk(gan,nam,gue,orn,ble,nms),mk(stg,dat),t3];
const root=document.createElement('div'); root.id='story2';
root.innerHTML='<div id="bars"><i><b></b></i><i><b></b></i><i><b></b></i></div><button id="skip">SKIP</button><div id="tapL"></div><div id="tapR"></div>';
root.prepend(garland); steps.forEach(s=>root.appendChild(s)); document.body.appendChild(root); document.body.classList.add('locked');
const bars=[...root.querySelectorAll('#bars i')]; let cur=-1,t0=0,raf=0,paused=false,spent=0; const DUR=5200;
function go(i){ if(i<0)i=0; if(i>2){i=2;} cur=i; steps.forEach((s,n)=>s.classList.toggle('on',n===i));
  bars.forEach((b,n)=>{b.classList.toggle('done',n<i);b.firstChild.style.width=n<i?'100%':'0'}); spent=0; t0=performance.now(); cancelAnimationFrame(raf); if(i<2)raf=requestAnimationFrame(tick); else bars[2].firstChild.style.width='100%'; }
function tick(now){ if(!paused){spent+=now-t0} t0=now; const p=Math.min(1,spent/DUR); bars[cur].firstChild.style.width=p*100+'%'; if(p>=1){go(cur+1);return} raf=requestAnimationFrame(tick); }
root.querySelector('#tapR').onclick=()=>go(cur+1); root.querySelector('#tapL').onclick=()=>go(cur-1);
['pointerdown'].forEach(ev=>root.addEventListener(ev,()=>paused=true)); ['pointerup','pointercancel','pointerleave'].forEach(ev=>root.addEventListener(ev,()=>paused=false));
const close=()=>{root.classList.add('gone');document.body.classList.remove('locked');setTimeout(()=>root.remove(),700)};
root.querySelector('#skip').onclick=close; root.querySelector('#open2').onclick=close;
go(0);
"""),
 "S5": ("App-style tabs", "The one-screen hero as 'Home', then the dock switches between Home, Events, Venue and RSVP like an app. No long page to scroll through.",
        TIGHT + """
.cue{display:none}
body[data-tab]{padding-bottom:84px}
.tabpane{animation:tabin .45s ease}
@keyframes tabin{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.dock{display:flex!important}
@media(min-width:700px){body{padding-bottom:84px}}
.dock a.on{background:var(--gold);color:var(--maroon-d)}
.minihead{text-align:center;padding:calc(16px + env(safe-area-inset-top)) 0 0;font:500 .8rem var(--caps);letter-spacing:.24em;color:var(--maroon)}
.minihead small{display:block;margin-top:4px;font:italic 1rem var(--serif);letter-spacing:0;color:var(--gold)}
""", """
const G={home:['header.hero','#countdown','#story'],events:['#events','#dress'],venue:['#venue','#faq'],rsvp:['#rsvp']};
const mh=document.createElement('div'); mh.className='minihead'; mh.innerHTML='NIVEDITA &amp; ZEEL<small>13–14 March 2027 · Kings Resort, Virpur</small>'; document.getElementById('events').before(mh);
Object.entries(G).forEach(([k,l])=>l.forEach(s=>document.querySelector(s).dataset.tab=k));
function show(k){
  document.body.dataset.tab=k;
  Object.entries(G).forEach(([n,l])=>l.forEach(s=>{const e=document.querySelector(s);e.hidden=n!==k;if(n===k){e.classList.remove('tabpane');void e.offsetWidth;e.classList.add('tabpane');e.querySelectorAll('.rv').forEach(x=>x.classList.add('in'))}}));
  mh.hidden=k==='home'; scrollTo(0,0);
  document.querySelectorAll('.dock a').forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+(k==='home'?'home':k)));
}
document.querySelectorAll('.dock a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();e.stopImmediatePropagation();show({'#home':'home','#events':'events','#venue':'venue','#rsvp':'rsvp'}[a.getAttribute('href')])},true));
show('home');
addEventListener('scroll',()=>{document.querySelectorAll('.dock a').forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+(document.body.dataset.tab==='home'?'home':document.body.dataset.tab)))},{passive:true});
"""),
}


def build(key, css, js, dock):
    h = SRC.replace('href="../css/', 'href="../../css/').replace('src="../js/', 'src="../../js/')
    h = h.replace('src="../img/', 'src="../../img/').replace('poster="../img/', 'poster="../../img/')
    hide = "#petals{display:none!important}" + ("" if dock else ".dock,.topbar{display:none!important}")
    h = h.replace("</head>", f"<style>{hide}{css}</style></head>")
    label = f'<div style="position:fixed;top:6px;left:6px;z-index:999;background:#6b1230;color:#fff;font:600 11px system-ui;padding:2px 8px;border-radius:99px;pointer-events:none">{key}</div>'
    h = h.replace("</body>", f"{label}<script>(function(){{{js}}})();</script></body>")
    (OUT / f"flow-{key}.html").write_text(h, encoding="utf-8")


for k, (t, d, css, js) in FLOWS.items():
    build(k, css, js, dock=(k == "S5"))

cards = ""
for k, (t, d, css, js) in FLOWS.items():
    cards += f'''<figure style="margin:0"><figcaption><b>{k}: {t}</b><br><span>{d}</span><br><a href="flow-{k}.html" target="_blank">Open full size</a></figcaption>
<div style="width:242px;height:524px;overflow:hidden;border:6px solid #3a2a2a;border-radius:26px;background:#fff">
<iframe src="flow-{k}.html" width="390" height="844" style="border:0;transform:scale(.62);transform-origin:0 0"></iframe></div></figure>'''
(OUT / "flows.html").write_text(f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Alternatives to scrolling</title>
<style>body{{font-family:system-ui;background:#f1ece4;margin:0;padding:24px}}.row{{display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start}}figcaption{{width:250px;margin-bottom:10px;font-size:13px}}figcaption span{{color:#666}}</style></head>
<body><h1>Alternatives to scrolling</h1><p>Interactive prototypes on top of layout B. Try tapping and swiping inside each phone. Previews only: the live site is unchanged.</p>
<div class="row">{cards}</div></body></html>''', encoding="utf-8")
print("wrote", len(FLOWS), "prototypes")
