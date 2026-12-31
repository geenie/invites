#!/usr/bin/env python3
"""Previews of gates that use the existing Ganesha picture (img/ganesha.webp) instead of the hand emoji.
Writes docs/previews/gate-H1..H3.html and ganesha-gates.html. The live site is NOT changed and no image file is modified."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (ROOT / "bride" / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "docs" / "previews"
OUT.mkdir(parents=True, exist_ok=True)
GAN = "../../img/ganesha.webp"


def wreath(stroke="#e3c987", fill="rgba(227,201,135,.28)", width=1.1):
    leaves = "".join(f'<path transform="rotate({i*22.5}) translate(0 -80)" d="M0 0C6 -6 6 -16 0 -22C-6 -16 -6 -6 0 0Z" fill="{fill}" stroke-width=".6"/>' for i in range(16))
    scroll = 'M0 0C10 -4 18 -14 12 -22C8 -28 -2 -24 2 -17C4 -13 9 -14 9 -18'
    scrolls = "".join(f'<g transform="rotate({i*45}) translate(0 -91)"><path d="{scroll}"/><path d="{scroll}" transform="scale(-1 1)"/></g>' for i in range(8))
    dots = "".join(f'<circle transform="rotate({i*22.5+11.25}) translate(0 -88)" r="1.3" fill="{stroke}" stroke="none"/>' for i in range(16))
    return (f'<svg class="wr" viewBox="-110 -110 220 220" aria-hidden="true"><g fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round">'
            f'<circle r="84" stroke-width=".8"/><circle r="78" stroke-width=".5"/>{leaves}{scrolls}{dots}</g></svg>')


SPARKS = ('<span class="sp" style="left:8%;top:12%;animation-delay:0s">✦</span><span class="sp" style="right:6%;top:18%;animation-delay:.9s;font-size:11px">✦</span>'
          '<span class="sp" style="left:-4%;top:55%;animation-delay:1.6s;font-size:10px">✦</span><span class="sp" style="right:-3%;top:60%;animation-delay:2.2s">✦</span>'
          '<span class="sp" style="left:30%;top:-6%;animation-delay:1.2s;font-size:12px">✦</span><span class="sp" style="right:28%;bottom:-6%;animation-delay:2.6s;font-size:10px">✦</span>')

COMMON = """
#gate{display:block;background:none;overflow:hidden}
#gate .names{position:absolute;left:0;right:0;z-index:6;text-align:center;font:500 .78rem var(--caps);letter-spacing:.3em;color:#f3dcae;transition:opacity .3s}
#gate .gimg{display:block;width:100%;height:auto}
#gate .sp{color:#f3dcae;z-index:7}
@keyframes gin{0%{opacity:0;transform:translate(-50%,-50%) scale(.55)}60%{opacity:1}100%{opacity:1;transform:translate(-50%,-50%) scale(1)}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}
@keyframes breathe2{0%,100%{transform:scale(1)}50%{transform:scale(1.045)}}
@keyframes halo2{0%{opacity:.35;transform:scale(.92)}100%{opacity:1;transform:scale(1.12)}}
@keyframes ring{0%{transform:scale(1);opacity:.7}100%{transform:scale(1.75);opacity:0}}
@keyframes sweep{0%,35%{transform:translateX(-120%)}70%,100%{transform:translateX(120%)}}
@keyframes spin{to{transform:translate(-50%,-50%) rotate(360deg)}}
"""

# ---------------- H1: gold-foil Ganesha on a red card ----------------
H1_HTML = f'''<span class="bgl"></span>
<span class="card"><span class="foil">{wreath("#f3d98a","rgba(243,217,138,.25)",1.3)}
<span class="gwrap"><img class="gimg foilimg" src="{GAN}" alt="" width="360" height="293"></span>{SPARKS}</span>
<span class="names" style="bottom:7%">NIVEDITA &amp; ZEEL</span><span class="shine"></span></span>'''
H1_CSS = COMMON + """
#gate .bgl{position:absolute;inset:0;transition:opacity .6s;background-color:#3b0711;
 background-image:radial-gradient(ellipse 60px 34px at 12% 14%,rgba(184,146,58,.22),transparent 70%),radial-gradient(ellipse 70px 38px at 86% 22%,rgba(184,146,58,.2),transparent 70%),
 radial-gradient(ellipse 64px 36px at 18% 62%,rgba(184,146,58,.2),transparent 70%),radial-gradient(ellipse 72px 40px at 90% 70%,rgba(184,146,58,.22),transparent 70%),
 radial-gradient(ellipse 60px 34px at 40% 92%,rgba(184,146,58,.18),transparent 70%),radial-gradient(ellipse 70px 36px at 60% 6%,rgba(184,146,58,.18),transparent 70%),
 repeating-linear-gradient(45deg,rgba(0,0,0,.08) 0 2px,transparent 2px 6px)}
#gate .card{position:absolute;left:50%;top:50%;width:min(78vw,340px,calc(78svh*.5));aspect-ratio:1/1.9;transform:translate(-50%,-50%);background:linear-gradient(170deg,#8a1114,#6e0b0e 60%,#5f080b);
 box-shadow:0 24px 40px rgba(0,0,0,.55),inset 0 0 0 1px rgba(255,255,255,.05);overflow:hidden;animation:cardin 1s cubic-bezier(.2,.8,.2,1) both;transition:transform .9s cubic-bezier(.5,0,.8,.4),opacity .8s}
@keyframes cardin{from{opacity:0;transform:translate(-50%,-46%) scale(.94)}}
#gate .foil{position:absolute;left:50%;top:44%;width:92%;aspect-ratio:1;translate:-50% -50%;animation:bob 4.6s ease-in-out 1.2s infinite}
#gate .wr{position:absolute;inset:0;width:100%;height:100%;opacity:0;animation:fadein .01s 0s both,wrin 1.4s ease-out .3s both}
@keyframes wrin{from{opacity:0;transform:rotate(-25deg) scale(.8)}to{opacity:.9;transform:none}}
@keyframes fadein{to{opacity:1}}
#gate .gwrap{position:absolute;left:50%;top:50%;width:46%;transform:translate(-50%,-50%);animation:gin 1.4s cubic-bezier(.2,.8,.2,1) .2s both}
#gate .foilcv,#gate .foilimg{animation:breathe2 3.6s ease-in-out 1.6s infinite;filter:drop-shadow(0 0 6px rgba(255,200,90,.35))}
#gate .shine{position:absolute;inset:0;background:linear-gradient(115deg,transparent 40%,rgba(255,236,170,.22) 50%,transparent 60%);animation:sweep 4s ease-in-out 1.4s infinite;pointer-events:none}
#gate.open .card{transform:translate(-50%,-50%) scale(2.2);opacity:0}
#gate.open .bgl{opacity:0}
"""

# ---------------- H2: cream seal with the Ganesha kolam, last strokes drawn on loop ----------------
import json
KT = json.loads((ROOT / "src" / "kolam-trace.json").read_text(encoding="utf-8"))
_bottom = sorted([q for q in KT["paths"] if q["cy"] > KT["h"] * 0.62 ], key=lambda q: q["cx"])   # the strokes of the lower loops (and their small joins) are "the last few lines"
_last = {id(q): i for i, q in enumerate(_bottom)}


def kolam_svg():
    base, last = "", ""
    for q in KT["paths"]:
        if id(q) in _last:
            last += f'<path class="kl" pathLength="1" style="--t:{_last[id(q)] / max(1, len(_bottom) - 1):.3f}" d="{q["d"]}"/>'
        else:
            base += f'<path d="{q["d"]}"/>'
    dots = "".join(f'<circle cx="{d["x"]}" cy="{d["y"]}" r="{max(d["r"], 3.2):.1f}"/>' for d in KT["dots"])
    return f'<svg class="kolam" viewBox="-6 -6 {KT["w"]+12} {KT["h"]+12}" aria-hidden="true">{base}{last}{dots}</svg>'


_plq = re.search(r'<svg class="plq".*?</svg>', (ROOT / "docs" / "previews" / "gate-G2.html").read_text(encoding="utf-8"), re.S).group(0)
# keep the seal outline and its inner line, drop the busy florals and monogram, add two lilies (top and bottom)
_plq = re.sub(r'<g filter="url\(#emb\)" fill="none".*?</svg>', '', _plq, flags=re.S)
_plq += ('<g filter="url(#emb)" fill="none" stroke="#b98f45" stroke-width=".9" stroke-linecap="round">'
         '<path d="M100 36C88 38 80 46 76 56M100 36C112 38 120 46 124 56"/><path d="M100 248C88 246 80 238 76 228M100 248C112 246 120 238 124 228"/>'
         '<use href="#lily" transform="translate(100 46) scale(.6)"/><use href="#lily" transform="translate(100 238) scale(.6) rotate(180)"/></g></svg>')

H2_HTML = f"""<span class="d l"></span><span class="d r"></span>
<svg class="cn tl" viewBox="0 0 46 46"><use href="#kolam"/></svg><svg class="cn tr" viewBox="0 0 46 46"><use href="#kolam"/></svg>
<svg class="cn bl" viewBox="0 0 46 46"><use href="#kolam"/></svg><svg class="cn br" viewBox="0 0 46 46"><use href="#kolam"/></svg>
<span class="med"><span class="halo2"></span>{_plq}<span class="gk">{kolam_svg()}</span>{SPARKS}</span>
<span class="names" style="top:calc(50% + min(54vw,300px,28svh)*0.71 + 22px)">NIVEDITA &amp; ZEEL</span>"""
H2_CSS = COMMON + """
#gate{display:flex}
#gate .d{flex:1;display:block;position:relative;background-color:#560e24;
 background-image:repeating-linear-gradient(45deg,rgba(227,201,135,.085) 0 1px,transparent 1px 22px),repeating-linear-gradient(-45deg,rgba(227,201,135,.085) 0 1px,transparent 1px 22px),radial-gradient(130% 90% at 50% 30%,#7d1736,#520d20 58%,#3d0817);transition:transform .9s cubic-bezier(.7,0,.2,1) .25s}
#gate .d::after{content:"";position:absolute;inset:16px;border:1px solid rgba(227,201,135,.6)}
#gate .d::before{content:"";position:absolute;inset:24px;border:1px solid rgba(227,201,135,.25)}
#gate .l::after,#gate .l::before{border-right:0}#gate .r::after,#gate .r::before{border-left:0}
#gate .cn{position:absolute;width:46px;height:46px;color:#e3c987;z-index:3;transition:opacity .4s}
#gate .tl{top:10px;left:10px}#gate .tr{top:10px;right:10px;transform:scaleX(-1)}
#gate .bl{bottom:10px;left:10px;transform:scaleY(-1)}#gate .br{bottom:10px;right:10px;transform:scale(-1)}
#gate .med{position:absolute;left:50%;top:50%;width:min(54vw,300px,28svh);z-index:5;transform:translate(-50%,-50%);animation:gin 1.3s cubic-bezier(.2,.8,.2,1) both;transition:opacity .4s}
#gate .plq{display:block;width:100%;height:auto;filter:drop-shadow(0 14px 18px rgba(0,0,0,.45));animation:bob 4.8s ease-in-out 1.4s infinite}
#gate .halo2{position:absolute;inset:-18%;border-radius:50%;background:radial-gradient(closest-side,rgba(255,196,110,.5),rgba(255,196,110,0) 72%);animation:halo2 3.4s ease-in-out infinite alternate;pointer-events:none}
/* the kolam: everything is already drawn except the last strokes, which draw themselves, rest, fade and draw again */
#gate .gk{position:absolute;left:19%;top:21.3%;width:62%;animation:bob 4.8s ease-in-out 1.4s infinite}
#gate .kolam{display:block;width:100%;height:auto;overflow:visible;filter:drop-shadow(0 1px 0 rgba(255,255,255,.85))}
#gate .kolam path{fill:none;stroke:#7d1736;stroke-width:3.7;stroke-linecap:round;stroke-linejoin:round}
#gate .kolam circle{fill:#7d1736}
#gate .kolam .kl{stroke-dasharray:1 2;stroke-dashoffset:1;opacity:0;animation:kdraw 10s ease-in-out infinite;animation-delay:calc(1.4s + var(--t) * 3.6s)}
@keyframes kdraw{0%{stroke-dashoffset:1;opacity:1}17%{stroke-dashoffset:0;opacity:1}86%{stroke-dashoffset:0;opacity:1}96%{stroke-dashoffset:0;opacity:0}100%{stroke-dashoffset:1;opacity:0}}
#gate .names{top:calc(50% + min(54vw,300px,28svh)*.71 + 22px)}
#gate.open .l{transform:translateX(-101%)}#gate.open .r{transform:translateX(101%)}#gate.open .cn,#gate.open .names{opacity:0}
#gate.open .med{opacity:0}
"""

# ---------------- H3: rotating rays, cream medallion, iris reveal ----------------
H3_HTML = f'''<span class="iris"></span><span class="rays"></span>
<span class="med3"><span class="halo2"></span><span class="rg"></span><span class="rg r2"></span>{wreath()}
<span class="disc"><img class="gimg mm" src="{GAN}" alt="" width="360" height="293"></span>{SPARKS}</span>
<span class="names" style="top:calc(50% + min(64vw,310px,36svh)/2 + 34px)">NIVEDITA &amp; ZEEL</span>'''
H3_CSS = COMMON + """
#gate .iris{position:absolute;left:50%;top:50%;width:calc(min(64vw,310px,36svh)*.62);aspect-ratio:1;border-radius:50%;transform:translate(-50%,-50%) scale(1);
 box-shadow:0 0 0 150vmax #4a0b1a;transition:transform 1s cubic-bezier(.55,0,.8,.35);z-index:1}
#gate .rays{position:absolute;left:50%;top:50%;width:170vmax;height:170vmax;transform:translate(-50%,-50%);z-index:2;pointer-events:none;
 background:repeating-conic-gradient(from 0deg,rgba(227,201,135,.13) 0 6deg,transparent 6deg 15deg);-webkit-mask-image:radial-gradient(circle,#000 0,transparent 22%);mask-image:radial-gradient(circle,#000 0,transparent 22%);
 animation:spin 60s linear infinite;transition:opacity .4s}
#gate .med3{position:absolute;left:50%;top:50%;width:min(64vw,310px,36svh);aspect-ratio:1;z-index:5;transform:translate(-50%,-50%);animation:gin 1.4s cubic-bezier(.2,.8,.2,1) both;transition:opacity .35s,transform .5s}
#gate .wr{position:absolute;inset:0;width:100%;height:100%;animation:wrin 1.6s ease-out .2s both}
@keyframes wrin{from{opacity:0;transform:rotate(-30deg) scale(.8)}to{opacity:.95;transform:none}}
#gate .disc{position:absolute;left:50%;top:50%;width:68%;aspect-ratio:1;translate:-50% -50%;border-radius:50%;display:grid;place-items:center;
 background:radial-gradient(circle at 40% 35%,#fffaf0,#f3e6c4 70%,#e6d19b);box-shadow:0 0 0 3px #c9a458,0 0 0 6px rgba(201,164,88,.35),0 12px 24px rgba(0,0,0,.5);animation:bob 4.8s ease-in-out 1.5s infinite}
#gate .disc .gimg{width:51%;aspect-ratio:238/293;object-fit:cover;object-position:left center;animation:breathe2 3.8s ease-in-out 1.6s infinite}
#gate .halo2{position:absolute;inset:-6%;border-radius:50%;background:radial-gradient(closest-side,rgba(255,196,110,.55),rgba(255,196,110,0) 72%);animation:halo2 3.4s ease-in-out infinite alternate;pointer-events:none}
#gate .rg{position:absolute;left:16%;top:16%;right:16%;bottom:16%;border-radius:50%;border:1.5px solid rgba(243,220,174,.8);opacity:0;animation:ring 2.8s ease-out 1.2s infinite;pointer-events:none}
#gate .rg.r2{animation-delay:2.6s}
#gate.open .iris{transform:translate(-50%,-50%) scale(22)}
#gate.open .med3{opacity:0;transform:translate(-50%,-50%) scale(1.25)}#gate.open .rays,#gate.open .names{opacity:0}
"""

GATES = {
    "H1": ("Gold-foil Ganesha on a red card", "Like your red-envelope picture: a deep red card on a brocade background, the Ganesha picture turned into gold foil inside a gold scroll wreath. A light sweep glides over the card. Tap: the card zooms through to the invitation.", H1_HTML, H1_CSS),
    "H2": ("Cream seal with the Ganesha kolam, lattice doors", "The cream seal now holds your Ganesha kolam. It is already drawn except for the last few strokes, which draw themselves, rest, fade and draw again. No ripples. Tap: the doors slide apart.", H2_HTML, H2_CSS),
    "H3": ("Glowing medallion with rotating rays", "Ganesha in a cream medallion inside a gold wreath, with slowly turning rays and soft rings. Tap: an opening circle grows from the medallion and reveals the invitation.", H3_HTML, H3_CSS),
}


FOIL_JS = '''<script>(function(){const im=document.querySelector(".foilimg");if(!im)return;
const go=()=>{const c=document.createElement("canvas");c.width=im.naturalWidth;c.height=im.naturalHeight;const x=c.getContext("2d");x.drawImage(im,0,0);let d;try{d=x.getImageData(0,0,c.width,c.height)}catch(e){return}
const a=d.data;for(let i=0;i<a.length;i+=4){const r=a[i],g=a[i+1],b=a[i+2];const dist=Math.max(255-r,255-g,255-b);const al=Math.min(1,Math.max(0,(dist-45)/110));const t=Math.min(1,Math.max(0,(r*.3+g*.59+b*.11)/255));
a[i]=Math.round(188+67*t);a[i+1]=Math.round(132+104*t);a[i+2]=Math.round(44+124*t);a[i+3]=Math.round(al*255)}
x.putImageData(d,0,0);let l=c.width,r=0,t=c.height,bm=0;for(let y=0;y<c.height;y++)for(let xx=0;xx<c.width;xx++){if(a[(y*c.width+xx)*4+3]>40){if(xx<l)l=xx;if(xx>r)r=xx;if(y<t)t=y;if(y>bm)bm=y}}
const w=r-l+1,h=bm-t+1,c2=document.createElement("canvas");c2.width=w;c2.height=h;c2.getContext("2d").drawImage(c,l,t,w,h,0,0,w,h);c2.className="gimg foilcv";c2.setAttribute("aria-hidden","true");im.replaceWith(c2)};
im.complete?go():im.addEventListener("load",go)})();</script>'''


def build(key, html, css):
    h = SRC.replace('href="../css/', 'href="../../css/').replace('src="../js/', 'src="../../js/')
    h = h.replace('src="../img/', 'src="../../img/').replace('poster="../img/', 'poster="../../img/')
    h = re.sub(r'<button id="gate".*?</button>',
               lambda m: f'<button id="gate" class="{key.lower()}" type="button" aria-label="Open the invitation">{html}</button>', h, count=1, flags=re.S)
    h = h.replace('<button id="gate"', '<script>try{sessionStorage.removeItem("nz-open")}catch(e){}</script><button id="gate"', 1)
    h = h.replace('<script src="../../js/app.js"></script>', '<script>CONFIG.music=null;</script><script src="../../js/app.js"></script>')
    if key == "H1":
        h = h.replace("</body>", FOIL_JS + "</body>")
    h = h.replace("</head>", f"<style>#petals{{display:none!important}}{css}</style></head>")
    h = h.replace("</body>", f'<div style="position:fixed;top:6px;left:6px;z-index:999;background:#fff;color:#6b1230;font:600 11px system-ui;padding:2px 8px;border-radius:99px;pointer-events:none">{key}</div></body>')
    (OUT / f"gate-{key}.html").write_text(h, encoding="utf-8")


for k, (t, d, html, css) in GATES.items():
    build(k, html, css)

cards = ""
for k, (t, d, html, css) in GATES.items():
    cards += f'''<figure style="margin:0"><figcaption><b>{k}: {t}</b><br><span>{d}</span><br><a href="gate-{k}.html" target="_blank">Open full size</a></figcaption>
<div style="width:242px;height:524px;overflow:hidden;border:6px solid #3a2a2a;border-radius:26px;background:#fff">
<iframe src="gate-{k}.html" width="390" height="844" style="border:0;transform:scale(.62);transform-origin:0 0"></iframe></div></figure>'''
(OUT / "ganesha-gates.html").write_text(f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Ganesha gate options</title>
<style>body{{font-family:system-ui;background:#f1ece4;margin:0;padding:24px}}.row{{display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start}}figcaption{{width:260px;margin-bottom:10px;font-size:13px}}figcaption span{{color:#666}}</style></head>
<body><h1>Ganesha gate options</h1><p>Each gate starts animating as soon as the page loads. Tap a phone to open the invitation. Reload to see the gate again. Previews only: the live site is unchanged. Open via http://localhost:8000/docs/previews/ganesha-gates.html</p>
<div class="row">{cards}</div></body></html>''', encoding="utf-8")
print("wrote", len(GATES), "previews")
