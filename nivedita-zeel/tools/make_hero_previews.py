#!/usr/bin/env python3
"""Build static previews of alternative hero layouts from bride/index.html. Does not touch the site.
Output: docs/previews/hero-*.html and docs/previews/index.html (open it in a browser)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (ROOT / "bride" / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "docs" / "previews"
OUT.mkdir(parents=True, exist_ok=True)

# Children of .in-wrap, in page order: 1 ganesha, 2 namah, 3 guest, 4 orn, 5 blessing, 6 video, 7 names, 8 date/venue, 9 scroll cue
BASE = ".hero .in-wrap{display:flex;flex-direction:column}"
OPTIONS = {
 "A": ("Current", "Blessing, then video, then names.", ""),
 "B": ("Text together, video before the date", "Blessing and names read as one invitation. The video sits as a centrepiece right above the date.",
       ".hero .in-wrap>:nth-child(6){order:7}.hero .in-wrap>:nth-child(7){order:6}.hero .in-wrap>:nth-child(8){order:8}.hero .in-wrap>:nth-child(9){order:9}"
       ".stage{margin-top:22px}"),
 "C": ("Video first, larger", "The couple appear straight after Ganesha. Names, blessing and date follow like a printed card.",
       ".hero .in-wrap>:nth-child(4){order:7}.hero .in-wrap>:nth-child(5){order:8}.hero .in-wrap>:nth-child(6){order:4}.hero .in-wrap>:nth-child(7){order:5}.hero .in-wrap>:nth-child(8){order:9}.hero .in-wrap>:nth-child(9){order:10}"
       ".stage{width:min(300px,78vw);margin:10px auto 6px}.hero .in-wrap>:nth-child(7){margin-top:6px}.blessing{margin-top:4px}"),
 "D": ("Card first, video at the end", "All the wording up top like a traditional card. The video closes the hero, just above the scroll cue.",
       ".hero .in-wrap>:nth-child(6){order:8}.hero .in-wrap>:nth-child(7){order:6}.hero .in-wrap>:nth-child(8){order:7}.hero .in-wrap>:nth-child(9){order:9}"
       ".stage{width:min(280px,72vw);margin:18px auto 0}"),
 "E": ("Desktop: two columns", "On wide screens, wording on the left and a large video on the right. On phones this falls back to option B.",
       ".hero .in-wrap>:nth-child(6){order:7}.hero .in-wrap>:nth-child(7){order:6}.hero .in-wrap>:nth-child(8){order:8}.hero .in-wrap>:nth-child(9){order:9}"
       "@media(min-width:900px){.hero .in-wrap{display:grid;grid-template-columns:1fr 1fr;column-gap:48px;align-content:center;max-width:1040px;padding:0 24px 40px;margin-top:-60px}"
       ".hero .in-wrap>*{grid-column:1}.hero .in-wrap>.stage{grid-column:2;grid-row:1/span 8;align-self:center;width:min(420px,38vw);margin:0 auto}"
       ".hero .in-wrap>.cue{grid-column:1/-1;justify-self:center}}"),
}

def page(key, title, css):
    h = SRC.replace('href="../css/', 'href="../../css/').replace('src="../js/', 'src="../../js/')
    h = h.replace('src="../img/', 'src="../../img/').replace('poster="../img/', 'poster="../../img/')
    label = f'<div style="position:fixed;top:6px;left:6px;z-index:99;background:#6b1230;color:#fff;font:600 12px system-ui;padding:3px 9px;border-radius:99px">Option {key}</div>'
    h = h.replace("</head>", f"<style>{BASE}{css}</style></head>").replace("<body ", "<body ", 1)
    h = h.replace('<div id="petals"', label + '<div id="petals"', 1)
    # hide the sticky dock so the hero is judged on its own
    h = h.replace("</head>", "<style>.dock,.topbar,#petals{display:none!important}</style></head>")
    (OUT / f"hero-{key}.html").write_text(h, encoding="utf-8")

for k, (t, d, css) in OPTIONS.items():
    page(k, t, css)

cards = ""
for k, (t, d, css) in OPTIONS.items():
    wide = k == "E"
    w, h = (1100, 760) if wide else (390, 900)
    scale = .5 if wide else .62
    cards += f'''<figure style="margin:0"><figcaption><b>Option {k}: {t}</b><br><span>{d}</span></figcaption>
<div style="width:{int(w*scale)}px;height:{int(h*scale)}px;overflow:hidden;border:6px solid #3a2a2a;border-radius:22px;background:#fff">
<iframe src="hero-{k}.html" width="{w}" height="{h}" style="border:0;transform:scale({scale});transform-origin:0 0" loading="lazy"></iframe></div></figure>'''
(OUT / "index.html").write_text(f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Hero layout options</title>
<style>body{{font-family:system-ui;background:#f1ece4;margin:0;padding:24px}}h1{{margin:0 0 4px}}p.lead{{margin:0 0 20px;color:#555}}
.row{{display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start}}figcaption{{max-width:300px;margin-bottom:10px;font-size:14px}}figcaption span{{color:#666}}</style></head>
<body><h1>Hero layout options</h1><p class="lead">Previews only. The live site is unchanged. Scroll inside each phone to see the whole hero. Open any hero-X.html on its own for the full size.</p>
<div class="row">{cards}</div></body></html>''', encoding="utf-8")
print("wrote", len(OPTIONS), "previews to", OUT)
