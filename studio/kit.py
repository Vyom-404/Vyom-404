"""THE FORBIDDEN ARCHIVE — shared design kit.
Text is converted to vector outlines so every SVG renders identically on GitHub
(SVGs loaded through <img> cannot use web fonts)."""
import json, os, math, random
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
# ---- palette: 5 colours, from oxidised copper, cinnabar pigment, antique brass, vellum and basalt
BASALT = "#0D0E0C"; BASALT2 = "#161815"; BASALT3 = "#23261F"
VERDIGRIS = "#5FB09A"; CINNABAR = "#C23B22"; BRASS = "#CDA24A"; BONE = "#E9E0C9"
BONE_DIM = "#A59E8B"

_fonts = {}
def font(name):
    if name not in _fonts:
        f = TTFont(os.path.join(HERE, "fonts", name))
        _fonts[name] = (f, f.getGlyphSet(), f["cmap"].getBestCmap(), f["head"].unitsPerEm, f["hmtx"])
    return _fonts[name]

ANTON = "Anton-Regular.ttf"; SERIF_I = "DMSerifDisplay-Italic.ttf"; SERIF = "DMSerifDisplay-Regular.ttf"
MONO = "IBMPlexMono-Regular.ttf"; MONO_M = "IBMPlexMono-Medium.ttf"

def text_width(s, fname, size, ls=0):
    f, gs, cmap, upm, hmtx = font(fname)
    w = 0
    for ch in s:
        g = cmap.get(ord(ch)) or cmap.get(ord("?"))
        w += hmtx[g][0] * size / upm + ls
    return w - ls if s else 0

def text_path(s, fname, size, x=0, y=0, ls=0, anchor="start"):
    """Return SVG path data for string s, baseline at y."""
    f, gs, cmap, upm, hmtx = font(fname)
    sc = size / upm
    w = text_width(s, fname, size, ls)
    if anchor == "middle": x -= w / 2
    elif anchor == "end": x -= w
    out = []; cx = x
    for ch in s:
        g = cmap.get(ord(ch)) or cmap.get(ord("?"))
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}")
        tp = TransformPen(pen, (sc, 0, 0, -sc, cx, y))
        gs[g].draw(tp)
        d = pen.getCommands()
        if d: out.append(d)
        cx += hmtx[g][0] * sc + ls
    return "".join(out)

def T(s, fname, size, x, y, fill, ls=0, anchor="start", opacity=None, extra=""):
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return f'<path d="{text_path(s,fname,size,x,y,ls,anchor)}" fill="{fill}"{op} {extra}/>'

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

ICONS = json.load(open(os.path.join(HERE, "icons.json")))
def icon(name, x, y, size, fill):
    ic = ICONS[name]; vb = float(ic["vb"].split()[2]); sc = size / vb
    return f'<g transform="translate({x - size/2:.1f},{y - size/2:.1f}) scale({sc:.4f})" fill="{fill}">' + "".join(f'<path d="{d}"/>' for d in ic["d"]) + "</g>"

def svg(w, h, body, defs="", title="", desc="", bg=BASALT, grain=True):
    g = ""
    if grain:
        defs += '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" stitchTiles="stitch"/><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 0.95  0 0 0 0 0.8  0 0 0 0.55 0"/></filter>'
        g = f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity="0.07"/>'
    t = f"<title>{title}</title><desc>{desc}</desc>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">{t}'
            f'<defs>{defs}</defs><rect width="{w}" height="{h}" fill="{bg}"/>{body}{g}</svg>')

def label(s, x, y, fill=BONE_DIM, size=11, anchor="start", ls=1.6, opacity=None):
    return T(s.upper(), MONO, size, x, y, fill, ls, anchor, opacity)

def frame_marks(w, h, c=BONE_DIM, m=18, l=14, op=0.5):
    """small registration/crop marks in the corners — archival print feel"""
    p = ""
    for (x, y, dx, dy) in [(m, m, 1, 1), (w - m, m, -1, 1), (m, h - m, 1, -1), (w - m, h - m, -1, -1)]:
        p += f'M{x},{y + dy*l}V{y}H{x + dx*l}'
    return f'<path d="{p}" fill="none" stroke="{c}" stroke-width="1" opacity="{op}"/>'

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(s)
    print(f"{os.path.relpath(path)}  {len(s)/1024:.1f} KB")
