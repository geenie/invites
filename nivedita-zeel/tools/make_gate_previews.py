#!/usr/bin/env python3
"""Interactive previews of richer 'tap to open' gates, inspired by an envelope-and-seal reference.
Reads bride/index.html and writes docs/previews/gate-G1..G3.html and gates.html. The live site is NOT changed.
Everything is drawn with inline SVG and CSS: no image files are added or modified."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (ROOT / "bride" / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "docs" / "previews"
OUT.mkdir(parents=True, exist_ok=True)


# ---------- ornate plaque outline (ogee shape, mirrored in both axes) ----------
def plaque_path(w=200, h=284):
    cx, cy = w / 2, h / 2
    top = [((108, 24), (124, 34), (146, 38)), ((166, 42), (172, 56), (166, 70)),
           ((160, 84), (172, 96), (182, 106)), ((192, 118), (192, 130), (186, cy))]
    start = (100, 8)
    pts = [start]
    for _, _, e in top:
        pts.append(e)
    right = [start]
    segs = list(top)
    # bottom-right: mirror of the top-right in y, walked in reverse
    for i in range(len(top) - 1, -1, -1):
        c1, c2, e = top[i]
        p0 = pts[i]
        m = lambda p: (p[0], h - p[1])
        segs.append((m(c2), m(c1), m(p0)))
    # left side: mirror in x of everything, walked in reverse
    mx = lambda p: (w - p[0], p[1])
    cur = None
    allp = [start] + [s[2] for s in segs]
    left = []
    for i in range(len(segs) - 1, -1, -1):
        c1, c2, e = segs[i]
        left.append((mx(c2), mx(c1), mx(allp[i])))
    d = f"M{start[0]} {start[1]} "
    for c1, c2, e in segs + left:
        d += f"C{c1[0]} {c1[1]} {c2[0]} {c2[1]} {e[0]} {e[1]} "
    return d + "Z"


PLAQUE = plaque_path()

LILY = ('<g id="lily"><g fill="#fbf1d6" stroke="#b98f45" stroke-width=".7" stroke-linejoin="round">'
        + "".join(f'<path transform="rotate({a})" d="M0 0C-5 -8 -4.5 -17 0 -23C4.5 -17 5 -8 0 0Z"/>' for a in range(0, 360, 60))
        + '</g><g stroke="#b98f45" stroke-width=".6" fill="none"><path d="M0 0L0 -9M0 0L-6 -6M0 0L6 -6"/></g>'
        '<circle r="1.8" fill="#c79a4a"/></g>')


def plaque_svg(mono_font="Cinzel,serif"):
    return f'''<svg class="plq" viewBox="0 0 200 284" aria-hidden="true">
<defs>
 <linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fcf5e0"/><stop offset="1" stop-color="#e8d6a8"/></linearGradient>
 <filter id="emb" x="-8%" y="-8%" width="116%" height="116%">
   <feDropShadow dx="0" dy="1.1" stdDeviation=".5" flood-color="#ffffff" flood-opacity=".95"/>
   <feDropShadow dx="0" dy="-.9" stdDeviation=".5" flood-color="#8a6a2a" flood-opacity=".55"/>
 </filter>
 {LILY}
 <path id="outline" d="{PLAQUE}"/>
</defs>
<use href="#outline" fill="url(#pg)" stroke="#b98f45" stroke-width="2.2"/>
<use href="#outline" fill="none" stroke="#c9a458" stroke-width=".8" transform="translate(100 142) scale(.9) translate(-100 -142)"/>
<g filter="url(#emb)" fill="none" stroke="#b98f45" stroke-width=".9" stroke-linecap="round">
  <path d="M100 30C84 36 72 48 66 62M100 30C116 36 128 48 134 62"/>
  <path d="M100 254C84 248 72 236 66 222M100 254C116 248 128 236 134 222"/>
  <path d="M50 142C44 128 44 112 52 100M150 142C156 128 156 112 148 100"/>
  <path d="M50 142C44 156 44 172 52 184M150 142C156 156 156 172 148 184"/>
  <g fill="#f3e6bf" stroke-width=".5">
    <ellipse cx="86" cy="40" rx="6" ry="2.6" transform="rotate(-25 86 40)"/><ellipse cx="114" cy="40" rx="6" ry="2.6" transform="rotate(25 114 40)"/>
    <ellipse cx="86" cy="244" rx="6" ry="2.6" transform="rotate(25 86 244)"/><ellipse cx="114" cy="244" rx="6" ry="2.6" transform="rotate(-25 114 244)"/>
    <ellipse cx="46" cy="124" rx="2.6" ry="6" transform="rotate(-12 46 124)"/><ellipse cx="154" cy="124" rx="2.6" ry="6" transform="rotate(12 154 124)"/>
    <ellipse cx="46" cy="160" rx="2.6" ry="6" transform="rotate(12 46 160)"/><ellipse cx="154" cy="160" rx="2.6" ry="6" transform="rotate(-12 154 160)"/>
  </g>
  <use href="#lily" transform="translate(100 50) scale(.62)"/><use href="#lily" transform="translate(100 234) scale(.62) rotate(180)"/>
  <use href="#lily" transform="translate(60 70) scale(.8) rotate(-28)"/><use href="#lily" transform="translate(140 70) scale(.8) rotate(28)"/>
  <use href="#lily" transform="translate(60 214) scale(.8) rotate(-152)"/><use href="#lily" transform="translate(140 214) scale(.8) rotate(152)"/>
  <use href="#lily" transform="translate(40 142) scale(.55) rotate(-90)"/><use href="#lily" transform="translate(160 142) scale(.55) rotate(90)"/>
</g>
<g filter="url(#emb)" text-anchor="middle" fill="#b8923a">
  <text x="78" y="157" font-family="{mono_font}" font-size="34" font-weight="500">N</text>
  <text x="100" y="153" font-family="'Pinyon Script',cursive" font-size="30">&amp;</text>
  <text x="124" y="157" font-family="{mono_font}" font-size="34" font-weight="500">Z</text>
</g>
</svg>'''


HAND = '<span class="tap" aria-hidden="true"><span class="hand">👆</span></span>'

LATTICE = ("background-color:#560e24;"
           "background-image:repeating-linear-gradient(45deg,rgba(227,201,135,.085) 0 1px,transparent 1px 22px),"
           "repeating-linear-gradient(-45deg,rgba(227,201,135,.085) 0 1px,transparent 1px 22px),"
           "radial-gradient(130% 90% at 50% 30%,#7d1736,#520d20 58%,#3d0817)")

BASE_CSS = """
#gate{display:block;background:none}
#gate .plq{display:block;width:100%;height:auto;filter:drop-shadow(0 14px 18px rgba(0,0,0,.45))}
#gate .tap{display:block;margin-top:0;height:auto;text-align:center}
#gate .hand{font-size:2.1rem}
.pl{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:min(54vw,300px,28svh);z-index:5;transition:opacity .4s,transform .5s}
.pl::before,.pl::after{content:"";position:absolute;inset:-3%;border-radius:46% / 34%;border:1.5px solid rgba(243,220,174,.8);opacity:0;pointer-events:none;animation:ripple 2.8s ease-out infinite}
.pl::after{animation-delay:1.4s}
@keyframes ripple{0%{transform:scale(1);opacity:.7}100%{transform:scale(1.7);opacity:0}}
.hint{position:absolute;left:0;right:0;z-index:5;transition:opacity .3s}
#gate.open .pl{opacity:0;transform:translate(-50%,-50%) scale(1.18)}
#gate.open .hint{opacity:0}
"""

# ---------- G1: envelope with flap and seal plaque ----------
G1_HTML = f'''<span class="bk"></span><span class="fl"></span>
<span class="pl">{plaque_svg()}</span><span class="hint" style="top:calc(50% + min(54vw,300px,28svh)*0.7 + 18px)">{HAND}</span>'''
G1_CSS = """
#gate{perspective:1500px;overflow:hidden}
#gate .bk,#gate .fl{position:absolute;display:block}
#gate .bk{inset:0;""" + LATTICE.replace("rgba(227,201,135,.085)", "rgba(255,255,255,.0)") + """;transition:transform .8s cubic-bezier(.6,0,.2,1) .35s}
#gate .bk::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.02) 0 1px,transparent 1px 3px),repeating-linear-gradient(90deg,rgba(0,0,0,.06) 0 1px,transparent 1px 4px)}
#gate .fl{left:0;right:0;top:0;height:53%;transform-origin:50% 0;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:0 0 50% 50% / 0 0 16% 16%;
  background:linear-gradient(180deg,#76163a,#5b0f27);box-shadow:0 16px 26px -6px rgba(0,0,0,.6),inset 0 -2px 0 rgba(227,201,135,.22);transition:transform .7s cubic-bezier(.6,0,.2,1)}
#gate.open .fl{transform:rotateX(-178deg)}
#gate.open .bk{transform:translateY(102%)}
"""

# ---------- G2: embossed lattice doors with plaque ----------
G2_HTML = f'''<span class="d l"></span><span class="d r"></span>
<svg class="cn tl" viewBox="0 0 46 46"><use href="#kolam"/></svg><svg class="cn tr" viewBox="0 0 46 46"><use href="#kolam"/></svg>
<svg class="cn bl" viewBox="0 0 46 46"><use href="#kolam"/></svg><svg class="cn br" viewBox="0 0 46 46"><use href="#kolam"/></svg>
<span class="pl">{plaque_svg()}</span><span class="hint" style="top:calc(50% + min(54vw,300px,28svh)*0.7 + 18px)">{HAND}</span>'''
G2_CSS = """
#gate{display:flex;overflow:hidden}
#gate .d{flex:1;display:block;position:relative;""" + LATTICE + """;transition:transform .9s cubic-bezier(.7,0,.2,1) .25s}
#gate .d::after{content:"";position:absolute;inset:16px;border:1px solid rgba(227,201,135,.6)}
#gate .d::before{content:"";position:absolute;inset:24px;border:1px solid rgba(227,201,135,.25)}
#gate .l::after,#gate .l::before{border-right:0}#gate .r::after,#gate .r::before{border-left:0}
#gate .cn{position:absolute;width:46px;height:46px;color:#e3c987;z-index:3;transition:opacity .4s}
#gate .tl{top:10px;left:10px}#gate .tr{top:10px;right:10px;transform:scaleX(-1)}
#gate .bl{bottom:10px;left:10px;transform:scaleY(-1)}#gate .br{bottom:10px;right:10px;transform:scale(-1)}
#gate.open .l{transform:translateX(-101%)}#gate.open .r{transform:translateX(101%)}#gate.open .cn{opacity:0}
"""

# ---------- G3: ivory arch card with garland on lattice doors ----------
def arch_path(norm=False):
    pts = "M0 380V150C0 100 40 70 80 50C110 36 124 20 130 0C136 20 150 36 180 50C220 70 260 100 260 150V380Z"
    if not norm:
        return pts
    # normalise by hand (x/260, y/380)
    return ("M0 1V.3947C0 .2632 .1538 .1842 .3077 .1316C.4231 .0947 .4769 .0526 .5 0"
            "C.5231 .0526 .5769 .0947 .6923 .1316C.8462 .1842 1 .2632 1 .3947V1Z")


G3_HTML = f'''<span class="d l"></span><span class="d r"></span>
<svg width="0" height="0" style="position:absolute"><clipPath id="archclip" clipPathUnits="objectBoundingBox"><path d="{arch_path(True)}"/></clipPath></svg>
<span class="pl arch"><svg class="aedge" viewBox="0 0 260 380" preserveAspectRatio="none"><path d="{arch_path()}" fill="none" stroke="#e3c987" stroke-width="3"/></svg>
 <span class="ain">
  <img class="mm" src="../../img/garland.webp" alt="" width="1100" height="540">
  <span class="k">WE'RE GETTING MARRIED</span>
  <span class="nm">Nivedita <i>&amp;</i><br>Zeel</span>
  <span class="ln"><i></i><i></i><i></i></span>
  <span class="hint2">{HAND}</span>
 </span></span>'''
G3_CSS = """
#gate{display:flex;overflow:hidden}
#gate .d{flex:1;display:block;position:relative;""" + LATTICE + """;transition:transform .9s cubic-bezier(.7,0,.2,1) .25s}
#gate .d::after{content:"";position:absolute;inset:16px;border:1px solid rgba(227,201,135,.6)}
#gate .l::after{border-right:0}#gate .r::after{border-left:0}
#gate.open .l{transform:translateX(-101%)}#gate.open .r{transform:translateX(101%)}
#gate .pl.arch{width:min(72vw,330px,calc(40svh*.684));aspect-ratio:260/380;filter:drop-shadow(0 16px 22px rgba(0,0,0,.5))}
#gate .pl.arch::before,#gate .pl.arch::after{display:none}
#gate .aedge{position:absolute;inset:0;width:100%;height:100%;overflow:visible;z-index:2;pointer-events:none}
#gate .ain{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;clip-path:url(#archclip);
  background:radial-gradient(90% 70% at 50% 35%,#fffaf0,#f3e6c4 75%,#ead9ae)}
#gate .ain img{position:absolute;left:50%;top:15%;width:120%;max-width:none;transform:translateX(-50%);opacity:.95}
#gate .ain .k{position:relative;margin-top:38%;font:500 .6rem var(--caps);letter-spacing:.2em;color:#8f6a1f}
#gate .ain .nm{position:relative;margin-top:6px;font:400 clamp(2rem,10vw,2.6rem)/1 var(--script);color:var(--maroon)}
#gate .ain .nm i{font-size:.8em;color:var(--gold)}
#gate .ain .ln{position:relative;display:flex;gap:8px;margin:12px 0 4px;color:var(--gold)}
#gate .ain .ln i{width:7px;height:7px;border:1px solid currentColor;transform:rotate(45deg)}
#gate .ain .ln i:nth-child(2){background:currentColor}
#gate .ain .hint2{position:relative;margin-top:2px}
#gate .ain .hand{font-size:1.8rem}
#gate.arch-open .pl{opacity:0}
"""

GATES = {
    "G1": ("Envelope and seal", "Closest to your reference. A maroon envelope with a curved flap and an embossed cream seal carrying N & Z. Tapping lifts the flap and drops the envelope away.", G1_HTML, G1_CSS),
    "G2": ("Embossed doors and seal", "The current sliding doors, now with a woven lattice pattern, gold double border, kolam corners and the same seal across the centre.", G2_HTML, G2_CSS),
    "G3": ("Arch card on doors", "A cream arch card with the marigold garland, 'We're getting married' and the names in script, resting on lattice doors. Echoes the arched border of your second picture.", G3_HTML, G3_CSS),
}


def build(key, html, css):
    h = SRC.replace('href="../css/', 'href="../../css/').replace('src="../js/', 'src="../../js/')
    h = h.replace('src="../img/', 'src="../../img/').replace('poster="../img/', 'poster="../../img/')
    # new gate markup
    h = re.sub(r'<button id="gate".*?</button>',
               lambda m: f'<button id="gate" class="{key.lower()}" type="button" aria-label="Open the invitation">{html}</button>', h, count=1, flags=re.S)
    # always show the gate in previews; no music in previews
    h = h.replace('<body ', '<script>try{sessionStorage.removeItem("nz-open")}catch(e){}</script><body ', 1) if False else h
    h = h.replace('<button id="gate"', '<script>try{sessionStorage.removeItem("nz-open")}catch(e){}</script><button id="gate"', 1)
    h = h.replace('<script src="../../js/app.js"></script>', '<script>CONFIG.music=null;</script><script src="../../js/app.js"></script>')
    h = h.replace("</head>", f"<style>#petals{{display:none!important}}{BASE_CSS}{css}</style></head>")
    label = f'<div style="position:fixed;top:6px;left:6px;z-index:999;background:#fff;color:#6b1230;font:600 11px system-ui;padding:2px 8px;border-radius:99px;pointer-events:none">{key}</div>'
    h = h.replace("</body>", f"{label}</body>")
    (OUT / f"gate-{key}.html").write_text(h, encoding="utf-8")


for k, (t, d, html, css) in GATES.items():
    build(k, html, css)

cards = ""
for k, (t, d, html, css) in GATES.items():
    cards += f'''<figure style="margin:0"><figcaption><b>{k}: {t}</b><br><span>{d}</span><br><a href="gate-{k}.html" target="_blank">Open full size</a></figcaption>
<div style="width:242px;height:524px;overflow:hidden;border:6px solid #3a2a2a;border-radius:26px;background:#fff">
<iframe src="gate-{k}.html" width="390" height="844" style="border:0;transform:scale(.62);transform-origin:0 0"></iframe></div></figure>'''
(OUT / "gates.html").write_text(f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Gate design options</title>
<style>body{{font-family:system-ui;background:#f1ece4;margin:0;padding:24px}}.row{{display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start}}figcaption{{width:260px;margin-bottom:10px;font-size:13px}}figcaption span{{color:#666}}</style></head>
<body><h1>Gate design options</h1><p>Interactive. Tap each gate to see it open. Reload a phone to see the gate again. Previews only: the live site is unchanged. Open them through a local server (http://localhost:8000/docs/previews/gates.html).</p>
<div class="row">{cards}</div></body></html>''', encoding="utf-8")
print("wrote", len(GATES), "gate previews")
