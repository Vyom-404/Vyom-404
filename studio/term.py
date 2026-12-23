"""Terminal-window renderer v2: tabs, powerline status bar, phases (screen clears), typed commands, CRT effects.
Pure SMIL, no JavaScript, GitHub-safe."""
from kit import *

PROMPT = [("vyom", MINT), ("@", DIM), ("archive", CHAMP), (":~$ ", IVORY)]
TABS = ["about", "projects", "stack", "ledger", "bloom"]
BAR = 52; STATUS = 30

def highlight(text):
    runs = []; first = True
    for i, tok in enumerate(text.split(" ")):
        sp = " " if i else ""
        col = MINT if first and tok else CHAMP if tok.startswith("-") else EMBER if tok[:1] in "\"'" else IVORY
        if tok: first = False
        runs.append((sp + tok, col))
    return runs

def f4(x): return f"{x:.4f}"
def vis(D, t_on, t_off=None):
    a = min(max(t_on / D, 0), .999)
    if t_off is None: return f'<animate attributeName="opacity" values="0;1;1" keyTimes="0;{f4(a)};1" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/>'
    b = min(max(t_off / D, a + .0005), .9995)
    return f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;{f4(a)};{f4(b)};1" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/>'

def phase_window(D, t_on, t_off):
    """opacity window for a whole phase; the first phase starts visible"""
    if t_on <= 0: return f'<animate attributeName="opacity" values="1;0;0" keyTimes="0;{f4(t_off/D)};1" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/>' if t_off else ""
    return vis(D, t_on, t_off)

class Term:
    def __init__(s, title="vyom@archive: ~", tab=None, path="~", mode="NORMAL", size=14, lh=23, speed=.045, hold=7.0, w=1000, min_h=0, pad=22, tabs=None):
        s.title, s.size, s.lh, s.speed, s.hold, s.w, s.min_h, s.pad = title, size, lh, speed, hold, w, min_h, pad
        s.tabs = tabs if tabs is not None else TABS; s.active = s.tabs.index(tab) if tab in s.tabs else -1
        s.path, s.mode = path, mode
        s.adv = text_width("M", MONO, size); s.x0 = 34; s.top = BAR + 40
        s.t = .6; s.row = 0; s.maxrow = 0; s.defs = ""; s.uid = 0
        s.items = []; s.phases = []; s.bounds = []; s.flashes = []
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
    def clear(s, gap=.3):
        s.t += gap; s.phases.append(s.items); s.bounds.append(s.t); s.items = []; s.row = 0; s.flashes.append(s.t); s.t += .15; return s
    def cmd(s, text, pause=.45, prompt=True, prefix=None):
        y = s.Y(); runs = text if isinstance(text, list) else highlight(text); plain = "".join(r[0] for r in runs); n = len(plain)
        pr = PROMPT if prompt else (prefix or [])
        if pr: s.items.append(("vis", s.t, None, s._runs(pr, s.x0, y)))
        px = s.x0 + len("".join(p[0] for p in pr)) * s.adv
        t0 = s.t + .15
        s.items.append(("typed", t0, s.speed, n, s._runs(runs, px, y), px, y)); s.t = t0 + n * s.speed + pause; s._bump(); return s
    def out(s, runs, delay=.12):
        if isinstance(runs, str): runs = [(runs, IVORY)]
        s.items.append(("vis", s.t, None, s._runs(runs, s.x0, s.Y()))); s.t += delay; s._bump(); return s
    def outs(s, lines, delay=.12):
        for l in lines: s.out(l, delay)
        return s
    def custom(s, fn, rows=0, t=None):
        s.items.append(("custom", s.t if t is None else t, s.Y(), fn)); s._bump(rows); return s
    def crt_off(s, at=None): s.items.append(("crt", s.t if at is None else at)); return s
    def prompt_only(s): s.items.append(("final", s.t, s.Y())); s._bump(); return s

    def _body(s, items, D, H):
        body = ""; W = s.w
        for it in items:
            k = it[0]
            if k == "vis": body += f'<g opacity="0">{it[3]}{vis(D, it[1], it[2])}</g>'
            elif k == "typed":
                _, t0, dt, n, mk, px, y = it; s.uid += 1; cid = f"tc{s.uid}"
                kt = [0] + [(t0 + i * dt) / D for i in range(n)] + [1]; vals = [0] + [(i + 1) * s.adv for i in range(n)] + [n * s.adv]
                body += (f'<clipPath id="{cid}"><rect x="{px-1:.1f}" y="{y-s.lh}" width="0" height="{s.lh+6}"><animate attributeName="width" values="{";".join(f"{v:.1f}" for v in vals)}" keyTimes="{";".join(f4(k_) for k_ in kt)}" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/></rect></clipPath>'
                         f'<g clip-path="url(#{cid})">{mk}</g>')
                xs = [px] + [px + (i + 1) * s.adv for i in range(n)]; vx = [px] + xs[1:] + [xs[-1]]; b_ = min((t0 + n * dt) / D + .0004, .9996)
                body += (f'<rect y="{y-s.size*.95:.1f}" width="{s.adv*.85:.1f}" height="{s.size*1.15:.1f}" fill="{CHAMP}" opacity="0"><animate attributeName="x" values="{";".join(f"{v:.1f}" for v in vx)}" keyTimes="{";".join(f4(k_) for k_ in kt)}" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/>'
                         f'<animate attributeName="opacity" values="0;.9;0;0" keyTimes="0;{f4(t0/D)};{f4(b_)};1" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/></rect>')
            elif k == "custom": body += it[3](D, it[2], it[1], s)
            elif k == "crt":
                t0 = it[1]; a, b, c = t0 / D, (t0 + .38) / D, (t0 + .75) / D; hh = H / 2
                anim = lambda attr, v: f'<animate attributeName="{attr}" values="{v}" keyTimes="0;{f4(a)};{f4(b)};{f4(c)};1" dur="{D:.2f}s" repeatCount="indefinite"/>'
                body += (f'<rect width="{W}" height="0" fill="#000">{anim("height", f"0;0;{hh};{hh};{hh}")}</rect><rect y="{H}" width="{W}" height="0" fill="#000">{anim("height", f"0;0;{hh};{hh};{hh}")}{anim("y", f"{H};{H};{hh};{hh};{hh}")}</rect>'
                         f'<rect y="{hh-1.5}" width="{W}" height="3" fill="{IVORY}" opacity="0"><animate attributeName="opacity" values="0;0;.95;0;0" keyTimes="0;{f4(b)};{f4((t0+.5)/D)};{f4(c)};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect>')
            elif k == "final":
                _, t0, y = it; px = s.x0 + len("".join(p[0] for p in PROMPT)) * s.adv
                body += (f'<g opacity="0">{s._runs(PROMPT, s.x0, y)}<rect x="{px:.1f}" y="{y-s.size*.95:.1f}" width="{s.adv*.85:.1f}" height="{s.size*1.15:.1f}" fill="{CHAMP}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>{vis(D, t0)}</g>')
        return body

    def _chrome(s, W, H):
        o = (f'<rect width="{W}" height="{BAR}" fill="{OBS2}"/><rect y="{BAR-1}" width="{W}" height="1.5" fill="{OBS4}"/><rect y="{BAR-1.5}" width="{W}" height="2" fill="url(#shim)"/>'
             f'<circle cx="28" cy="26" r="6.5" fill="{EMBER}"/><circle cx="48" cy="26" r="6.5" fill="{CHAMP}"/><circle cx="68" cy="26" r="6.5" fill="{MINT}"/>')
        x = 100
        for i, nm in enumerate(s.tabs):
            tw = text_width(nm, MONO_M, 12) + 34; act = i == s.active
            o += f'<path d="M{x},{BAR}V{22}Q{x},{14} {x+8},{14}H{x+tw-8}Q{x+tw},{14} {x+tw},{22}V{BAR}Z" fill="{OBS if act else OBS3}" opacity="{1 if act else .55}"/>'
            if act: o += f'<rect x="{x+8}" y="14" width="{tw-16}" height="2" fill="{CHAMP}"/>'
            o += T(nm, MONO_M if act else MONO, 12, x + tw / 2, 37, IVORY if act else DIM, 0, "middle"); x += tw + 4
        o += T("vyom@archive", MONO, 11, W - 24, 31, DIM, .4, "end")
        # powerline status bar
        y = H - STATUS; o += f'<rect y="{y}" width="{W}" height="{STATUS}" fill="{OBS2}"/><rect y="{y}" width="{W}" height="1" fill="{OBS4}"/>'
        mc = {"NORMAL": CHAMP, "INSERT": MINT, "VISUAL": EMBER}.get(s.mode, CHAMP)
        w1 = text_width(s.mode, MONO_B, 12, .8) + 26; w2 = text_width(s.path, MONO, 12) + 28
        o += f'<rect y="{y+1}" width="{w1}" height="{STATUS-1}" fill="{mc}"/>' + T(s.mode, MONO_B, 12, 13, y + 20, OBS, .8)
        o += f'<path d="M{w1},{y+1}L{w1+13},{y+15.5}L{w1},{STATUS+y}Z" fill="{mc}"/><rect x="{w1}" y="{y+1}" width="{w2}" height="{STATUS-1}" fill="{OBS3}"/>' + T(s.path, MONO, 12, w1 + 20, y + 20, IVORY)
        o += f'<path d="M{w1+w2},{y+1}L{w1+w2+13},{y+15.5}L{w1+w2},{STATUS+y}Z" fill="{OBS3}"/>'
        r1 = text_width("utf-8  lf", MONO, 12) + 30; r2 = text_width("zsh", MONO_B, 12) + 30
        o += f'<rect x="{W-r2}" y="{y+1}" width="{r2}" height="{STATUS-1}" fill="{MINT}"/>' + T("zsh", MONO_B, 12, W - r2 / 2, y + 20, OBS, 0, "middle")
        o += f'<path d="M{W-r2},{y+1}L{W-r2-13},{y+15.5}L{W-r2},{STATUS+y}Z" fill="{MINT}"/><rect x="{W-r2-r1-0}" y="{y+1}" width="{r1}" height="{STATUS-1}" fill="{OBS3}" transform="translate(-0,0)"/>'
        o += T("utf-8  lf", MONO, 12, W - r2 - r1 / 2 + 6, y + 20, DIM, 0, "middle")
        return o

    def finish(s, path, title, desc, extra_body="", extra_defs=""):
        phases = s.phases + [s.items]; bounds = [0] + s.bounds
        end = s.t; D = end + s.hold; W = s.w
        H = max(s.min_h, int(s.top + (s.maxrow + 1) * s.lh + s.pad + STATUS))
        body = ""
        for k, items in enumerate(phases):
            t_on = bounds[k]; t_off = bounds[k + 1] if k + 1 < len(bounds) else None
            inner = s._body(items, D, H)
            if len(phases) == 1: body += inner
            else: body += f'<g opacity="{1 if k == 0 else 0}">{inner}{phase_window(D, t_on, t_off)}</g>'
        for tf in s.flashes:
            body += f'<rect width="{W}" height="{H}" fill="#fff" opacity="0"><animate attributeName="opacity" values="0;0;.16;0;0" keyTimes="0;{f4((tf-.02)/D)};{f4(tf/D)};{f4((tf+.12)/D)};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect>'
        defs = ('<pattern id="sl" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" opacity=".04"/></pattern>'
                '<radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>'
                f'<linearGradient id="shim" gradientUnits="userSpaceOnUse" x1="-300" y1="0" x2="0" y2="0"><stop offset="0" stop-color="{CHAMP}" stop-opacity="0"/><stop offset=".5" stop-color="{CHAMP}"/><stop offset="1" stop-color="{CHAMP}" stop-opacity="0"/>'
                f'<animate attributeName="x1" values="-300;{W};{W}" keyTimes="0;.7;1" dur="6s" repeatCount="indefinite"/><animate attributeName="x2" values="0;{W+300};{W+300}" keyTimes="0;.7;1" dur="6s" repeatCount="indefinite"/></linearGradient>'
                f'<clipPath id="win"><rect width="{W}" height="{H}" rx="18"/></clipPath>' + s.defs + extra_defs)
        svg_ = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{title}</title><desc>{desc}</desc><defs>{defs}</defs>'
                f'<g clip-path="url(#win)"><rect width="{W}" height="{H}" fill="{OBS}"/>{extra_body}{s._chrome(W, H)}{body}'
                f'<rect width="{W}" height="{H}" fill="url(#sl)"/><rect width="{W}" height="{H}" fill="url(#vg)"/>'
                f'<rect width="{W}" height="{H}" fill="#fff" opacity="0"><animate attributeName="opacity" values="0;.025;0;.012;0" dur="1.3s" repeatCount="indefinite"/></rect></g>'
                f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{CHAMP}" stroke-opacity=".3"/></svg>')
        write(path, svg_); return D, H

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
