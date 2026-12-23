"""Terminal-window renderer: SMIL-animated typing, printed output, blinking cursor, CRT glow. No JS, GitHub-safe."""
from kit import *

PROMPT = [("vyom", MINT), ("@", DIM), ("archive", CHAMP), (":~$ ", IVORY)]

def highlight(text):
    """tiny shell syntax highlighter -> runs"""
    runs = []; first = True
    for i, tok in enumerate(text.split(" ")):
        sp = " " if i else ""
        col = MINT if first and tok else CHAMP if tok.startswith("-") else EMBER if tok[:1] in "\"'" else IVORY
        if tok: first = False
        runs.append((sp + tok, col))
    return runs

def vis(D, t_on, t_off=None):
    a = min(max(t_on / D, 0), .999)
    if t_off is None: return f'<animate attributeName="opacity" values="0;1;1" keyTimes="0;{a:.4f};1" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/>'
    b = min(max(t_off / D, a + .0005), .9995)
    return f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;{a:.4f};{b:.4f};1" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/>'

class Term:
    def __init__(s, title="vyom@archive: ~", size=14, lh=23, speed=.045, hold=7.0, w=1000, min_h=0, pad=22):
        s.title, s.size, s.lh, s.speed, s.hold, s.w, s.min_h, s.pad = title, size, lh, speed, hold, w, min_h, pad
        s.adv = text_width("M", MONO, size); s.x0 = 34; s.top = 88
        s.t = .6; s.row = 0; s.maxrow = 0; s.items = []; s.defs = ""; s.uid = 0
    def Y(s, row=None): return s.top + (s.row if row is None else row) * s.lh
    def _runs(s, runs, x, y):
        out = ""; col = 0
        for r in runs:
            txt, c = r[0], r[1]; f = MONO_M if len(r) > 2 and r[2] else MONO
            if txt.strip(): out += T(txt, f, s.size, x + col * s.adv, y, c)
            col += len(txt)
        return out
    def _bump(s, rows=1): s.row += rows; s.maxrow = max(s.maxrow, s.row)
    def wait(s, sec): s.t += sec; return s
    def blank(s, n=1): s._bump(n); return s
    def cmd(s, text, pause=.45):
        y = s.Y(); runs = text if isinstance(text, list) else highlight(text); plain = "".join(r[0] for r in runs); n = len(plain)
        s.items.append(("vis", s.t, None, s._runs(PROMPT, s.x0, y)))
        px = s.x0 + len("".join(p[0] for p in PROMPT)) * s.adv
        t0 = s.t + .15; dt = s.speed
        s.items.append(("typed", t0, dt, n, s._runs(runs, px, y), px, y))
        s.t = t0 + n * dt + pause; s._bump(); return s
    def out(s, runs, delay=.12):
        if isinstance(runs, str): runs = [(runs, IVORY)]
        s.items.append(("vis", s.t, None, s._runs(runs, s.x0, s.Y()))); s.t += delay; s._bump(); return s
    def outs(s, lines, delay=.12):
        for l in lines: s.out(l, delay)
        return s
    def custom(s, fn, rows=0, t=None):
        s.items.append(("custom", s.t if t is None else t, s.Y(), fn)); s._bump(rows); return s
    def crt_off(s, at=None):
        s.items.append(("crt", s.t if at is None else at)); return s
    def prompt_only(s):
        y = s.Y(); s.items.append(("final", s.t, y)); s._bump(); return s
    def finish(s, path, title, desc, extra_body="", extra_defs=""):
        D = s.t + s.hold; W = s.w
        H = max(s.min_h, int(s.top + (s.maxrow + 1) * s.lh + s.pad))
        body = ""
        for it in s.items:
            k = it[0]
            if k == "vis": body += f'<g opacity="0">{it[3]}{vis(D, it[1], it[2])}</g>'
            elif k == "typed":
                _, t0, dt, n, mk, px, y = it; s.uid += 1; cid = f"tc{s.uid}"
                kt = [0] + [(t0 + i * dt) / D for i in range(n)] + [1]
                vals = [0] + [(i + 1) * s.adv for i in range(n)] + [n * s.adv]
                body += (f'<clipPath id="{cid}"><rect x="{px-1:.1f}" y="{y-s.lh}" width="0" height="{s.lh+6}"><animate attributeName="width" values="{";".join(f"{v:.1f}" for v in vals)}" keyTimes="{";".join(f"{k_:.4f}" for k_ in kt)}" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/></rect></clipPath>'
                         f'<g clip-path="url(#{cid})">{mk}</g>')
                xs = [px] + [px + (i + 1) * s.adv for i in range(n)]
                kt2 = [0] + [(t0 + i * dt) / D for i in range(n)] + [1]
                vx = [px] + xs[1:] + [xs[-1]]
                b_ = min((t0 + n * dt) / D + .0004, .9996)
                body += (f'<rect y="{y-s.size*.95:.1f}" width="{s.adv*.85:.1f}" height="{s.size*1.15:.1f}" fill="{CHAMP}" opacity="0"><animate attributeName="x" values="{";".join(f"{v:.1f}" for v in vx)}" keyTimes="{";".join(f"{k_:.4f}" for k_ in kt2)}" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/>'
                         f'<animate attributeName="opacity" values="0;.9;0;0" keyTimes="0;{t0/D:.4f};{b_:.4f};1" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/></rect>')
            elif k == "custom": body += it[3](D, it[2], it[1], s)
            elif k == "crt":
                t0 = it[1]; a = t0 / D; b = (t0 + .38) / D; c = (t0 + .75) / D; hh = H / 2
                body += (f'<rect width="{W}" height="0" fill="#000"><animate attributeName="height" values="0;0;{hh};{hh};{hh}" keyTimes="0;{a:.4f};{b:.4f};{c:.4f};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect>'
                         f'<rect y="{H}" width="{W}" height="0" fill="#000"><animate attributeName="height" values="0;0;{hh};{hh};{hh}" keyTimes="0;{a:.4f};{b:.4f};{c:.4f};1" dur="{D:.2f}s" repeatCount="indefinite"/><animate attributeName="y" values="{H};{H};{hh};{hh};{hh}" keyTimes="0;{a:.4f};{b:.4f};{c:.4f};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect>'
                         f'<rect y="{hh-1.5}" width="{W}" height="3" fill="{IVORY}" opacity="0"><animate attributeName="opacity" values="0;0;.95;0;0" keyTimes="0;{b:.4f};{(t0+.5)/D:.4f};{c:.4f};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect>')
            elif k == "final":
                _, t0, y = it; px = s.x0 + len("".join(p[0] for p in PROMPT)) * s.adv
                body += (f'<g opacity="0">{s._runs(PROMPT, s.x0, y)}<rect x="{px:.1f}" y="{y-s.size*.95:.1f}" width="{s.adv*.85:.1f}" height="{s.size*1.15:.1f}" fill="{CHAMP}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>{vis(D, t0)}</g>')
        defs = ('<pattern id="sl" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" opacity=".04"/></pattern>'
                '<radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>'
                f'<clipPath id="win"><rect width="{W}" height="{H}" rx="18"/></clipPath>' + s.defs + extra_defs)
        chrome = (f'<rect width="{W}" height="48" fill="{OBS2}"/><path d="M0,48.5H{W}" stroke="{OBS4}"/>'
                  f'<circle cx="30" cy="24" r="6.5" fill="{EMBER}"/><circle cx="52" cy="24" r="6.5" fill="{CHAMP}"/><circle cx="74" cy="24" r="6.5" fill="{MINT}"/>'
                  + T(s.title, MONO_M, 12, W / 2, 28.5, DIM, .4, "middle") + T("zsh", MONO, 11, W - 28, 28, DIM, 0, "end"))
        svg_ = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{title}</title><desc>{desc}</desc><defs>{defs}</defs>'
                f'<g clip-path="url(#win)"><rect width="{W}" height="{H}" fill="{OBS}"/>{extra_body}{chrome}{body}'
                f'<rect width="{W}" height="{H}" fill="url(#sl)"/><rect width="{W}" height="{H}" fill="url(#vg)"/>'
                f'<rect width="{W}" height="{H}" fill="#fff" opacity="0"><animate attributeName="opacity" values="0;.025;0;.012;0" dur="1.3s" repeatCount="indefinite"/></rect></g>'
                f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{CHAMP}" stroke-opacity=".28"/></svg>')
        write(path, svg_); return D, H

# ---------------------------------------------------------------- pixel logo
GLYPHS = {"V": ["10001","10001","10001","10001","10001","01010","00100"], "Y": ["10001","10001","01010","00100","00100","00100","00100"],
          "O": ["01110","10001","10001","10001","10001","10001","01110"], "M": ["10001","11011","10101","10001","10001","10001","10001"]}
def pixel_word(word, cell, gap=1, r=2.5):
    out = ""; x = 0
    for ch in word:
        for ry, row in enumerate(GLYPHS[ch]):
            for rx, v in enumerate(row):
                if v == "1": out += f'<rect x="{x+rx*cell:.0f}" y="{ry*cell:.0f}" width="{cell-gap}" height="{cell-gap}" rx="{r}"/>'
        x += 5 * cell + cell
    return out, x - cell, 7 * cell
