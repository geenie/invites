#!/usr/bin/env python3
"""Generate the three invitation pages from src/template.html.

    python3 build.py                       # relative URLs
    SITE_URL=https://example.com python3 build.py   # absolute og:url / og:image (recommended once the domain is known)

Output: bride/index.html, groom/index.html, colleagues/index.html and a plain chooser at index.html.
The img/ folder is never read or written.
"""
import json
import os
import re
from pathlib import Path

from content import FONTS, SCRIPT_BLOCKS, VERSIONS

ROOT = Path(__file__).parent
SITE_URL = os.environ.get("SITE_URL", "").rstrip("/")


def kolam_svg():
    """The Ganesha kolam, traced from img/ganapati_kolam.jpg (tools/trace_kolam.js). Everything is drawn from the start except
    the strokes of the lower loops, which draw themselves on a loop (the 'last few lines')."""
    kt = json.loads((ROOT / "src" / "kolam-trace.json").read_text(encoding="utf-8"))
    last = sorted([q for q in kt["paths"] if q["cy"] > kt["h"] * 0.62], key=lambda q: q["cx"])
    order = {id(q): i for i, q in enumerate(last)}
    base = drawn = ""
    for q in kt["paths"]:
        if id(q) in order:
            drawn += f'<path class="kl" pathLength="1" style="--t:{order[id(q)] / max(1, len(last) - 1):.3f}" d="{q["d"]}"/>'
        else:
            base += f'<path d="{q["d"]}"/>'
    dots = "".join(f'<circle cx="{d["x"]}" cy="{d["y"]}" r="{max(d["r"], 3.2):.1f}"/>' for d in kt["dots"])
    return f'<svg class="kolam" viewBox="-6 -6 {kt["w"] + 12} {kt["h"] + 12}" aria-hidden="true">{base}{drawn}{dots}</svg>'


def render(template, values):
    out = template
    for k, v in values.items():
        out = out.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{(\w+)\}\}", out)
    if left:
        raise SystemExit(f"Unreplaced placeholders: {sorted(set(left))}")
    return out


def main():
    template = (ROOT / "src" / "template.html").read_text(encoding="utf-8")
    template = template.replace("{{gate}}", (ROOT / "src" / "gate.html").read_text(encoding="utf-8").replace("{{kolam_svg}}", kolam_svg()))
    for slug, v in VERSIONS.items():
        script = v["script"]
        og_image = f"{SITE_URL}/img/couple.webp" if SITE_URL else "../img/couple.webp"
        values = {
            "version": slug,
            "base": "../",
            "fonts": FONTS[script],
            "og_image": og_image,
            "og_url_tag": f'\n<meta property="og:url" content="{SITE_URL}/{slug}/">' if SITE_URL else "",
            **{k: v[k] for k in ("title", "og_title", "description", "og_description",
                                 "hero_blessing", "hero_names", "footer_sign", "gate_names")},
            **SCRIPT_BLOCKS[script],
        }
        folder = ROOT / slug
        folder.mkdir(exist_ok=True)
        (folder / "index.html").write_text(render(template, values), encoding="utf-8")
        print("wrote", f"{slug}/index.html")

    chooser = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Nivedita &amp; Zeel</title>
<style>body{font-family:Georgia,serif;background:#fffaf1;color:#3a2a2a;text-align:center;padding:60px 20px}
h1{color:#6b1230;font-weight:500}a{display:block;max-width:280px;margin:12px auto;padding:12px;border:1px solid #b8923a;border-radius:99px;color:#6b1230;text-decoration:none}</style>
</head><body><h1>Nivedita &amp; Zeel</h1><p>Please use the personal link you were sent, or choose below.</p>
<a href="bride/">Invitation from Nivedita's family</a><a href="groom/">Invitation from Zeel's family</a><a href="colleagues/">Invitation from Nivedita &amp; Zeel</a>
</body></html>
"""
    (ROOT / "index.html").write_text(chooser, encoding="utf-8")
    print("wrote index.html")


if __name__ == "__main__":
    main()
