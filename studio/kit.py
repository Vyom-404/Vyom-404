"""Shared design kit for the profile. Palette: midnight ink, ivory, champagne, jade, coral.
All type is converted to vector outlines so every SVG renders identically on GitHub."""
import json, os, math, random
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
# terminal palette: obsidian, ivory, champagne, mint, ember  (+ a dim grey for comments)
OBS = "#090B10"; OBS2 = "#11141B"; OBS3 = "#1B202A"; OBS4 = "#2A3140"
IVORY = "#EDE6D6"; CHAMP = "#D8B16A"; MINT = "#7FD6C2"; EMBER = "#FF7A59"; DIM = "#6F7889"

MONO = "IBMPlexMono-Regular.ttf"; MONO_M = "IBMPlexMono-Medium.ttf"; MONO_B = "IBMPlexMono-Bold.ttf"

_fonts = {}
def font(name):
    if name not in _fonts:
        f = TTFont(os.path.join(HERE, "fonts", name))
        _fonts[name] = (f, f.getGlyphSet(), f["cmap"].getBestCmap(), f["head"].unitsPerEm, f["hmtx"])
    return _fonts[name]

def text_width(s, fname, size, ls=0):
    f, gs, cmap, upm, hmtx = font(fname); w = 0
    for ch in s:
        g = cmap.get(ord(ch)) or cmap.get(ord("?")); w += hmtx[g][0] * size / upm + ls
    return w - ls if s else 0

def text_path(s, fname, size, x=0, y=0, ls=0, anchor="start"):
    f, gs, cmap, upm, hmtx = font(fname); sc = size / upm
    w = text_width(s, fname, size, ls)
    if anchor == "middle": x -= w / 2
    elif anchor == "end": x -= w
    out = []; cx = x
    for ch in s:
        g = cmap.get(ord(ch)) or cmap.get(ord("?"))
        pen = SVGPathPen(gs, ntos=lambda v: (f"{v:.1f}".rstrip("0").rstrip(".") or "0"))
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, cx, y)))
        d = pen.getCommands()
        if d: out.append(d)
        cx += hmtx[g][0] * sc + ls
    return "".join(out)

def T(s, fname, size, x, y, fill, ls=0, anchor="start", opacity=None, extra=""):
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return f'<path d="{text_path(s, fname, size, x, y, ls, anchor)}" fill="{fill}"{op} {extra}/>'

def wrap(s, fname, size, maxw, ls=0):
    words = s.split(); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_width(t, fname, size, ls) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(s, fname, size, x, y, maxw, lh, fill, ls=0, opacity=None):
    return "\n".join(T(l, fname, size, x, y + i * lh, fill, ls, opacity=opacity) for i, l in enumerate(wrap(s, fname, size, maxw, ls)))

def label(s, x, y, fill=DIM, size=11, anchor="start", ls=1.6, opacity=None):
    return T(s.upper(), MONO_M, size, x, y, fill, ls, anchor, opacity)

ICONS = json.load(open(os.path.join(HERE, "icons.json")))
def icon(name, x, y, size, fill):
    ic = ICONS[name]; vb = float(ic["vb"].split()[2]); sc = size / vb
    return f'<g transform="translate({x - size/2:.1f},{y - size/2:.1f}) scale({sc:.4f})" fill="{fill}">' + "".join(f'<path d="{d}"/>' for d in ic["d"]) + "</g>"

def stars(n, w, h, seed=3, y_max=None, color=IVORY):
    r = random.Random(seed); out = ""
    for i in range(n):
        x, y = r.uniform(8, w - 8), r.uniform(8, y_max or h - 8); rad = r.choice([.7, .9, 1.2, 1.6])
        tw = f'<animate attributeName="opacity" values=".2;.95;.2" dur="{r.uniform(3,8):.1f}s" begin="{r.uniform(0,6):.1f}s" repeatCount="indefinite"/>' if i % 3 == 0 else ""
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad}" fill="{color}" opacity=".45">{tw}</circle>'
    return out

def svg(w, h, body, defs="", title="", desc="", fill=IVORY, radius=28, border=True):
    t = f"<title>{title}</title><desc>{desc}</desc>" if title else ""
    bd = f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{radius}" fill="none" stroke="{CHAMP}" stroke-opacity=".35"/>' if border else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">{t}'
            f'<defs>{defs}<clipPath id="card"><rect width="{w}" height="{h}" rx="{radius}"/></clipPath></defs>'
            f'<g clip-path="url(#card)"><rect width="{w}" height="{h}" fill="{fill}"/>{body}</g>{bd}</svg>')

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(s); print(f"{os.path.relpath(path)}  {len(s)/1024:.1f} KB")
