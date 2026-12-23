import os, random, datetime as dt
from kit import *
from term import *
OUT = os.path.join(HERE, "..", "assets", "term")
TOOLS = ["Java", "JavaScript", "Python", "C++", "HTML", "CSS", "React", "Spring Boot", "Node.js", "Express", "GSAP", "MongoDB", "PostgreSQL", "MySQL", "Docker", "Kubernetes", "Git", "GitHub"]

def glitch_layers(D, bursts, uid="lg"):
    kt, ve, vm, vo = [0.0], ["0 0"], ["0 0"], ["0"]
    steps = [((-6, 1), (5, -1)), ((5, -2), (-4, 2)), ((-3, 0), (3, 0)), ((0, 0), (0, 0))]
    for b in bursts:
        for k, (e, m) in enumerate(steps):
            kt.append(min((b + k * .07) / D, .999)); ve.append(f"{e[0]} {e[1]}"); vm.append(f"{m[0]} {m[1]}"); vo.append(".85" if k < 3 else "0")
    kt.append(1.0); ve.append("0 0"); vm.append("0 0"); vo.append("0")
    ks = ";".join(f"{k:.4f}" for k in kt)
    mk = lambda col, vv: (f'<use href="#{uid}" fill="{col}" opacity="0"><animateTransform attributeName="transform" type="translate" values="{";".join(vv)}" keyTimes="{ks}" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/>'
                          f'<animate attributeName="opacity" values="{";".join(vo)}" keyTimes="{ks}" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/></use>')
    return mk(EMBER, ve) + mk(MINT, vm)

def pane(x, y, w, h, title, D, t_on):
    tw = text_width(title, MONO_M, 11.5, .6) + 22
    return (f'<g opacity="0"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{OBS2}" fill-opacity=".55" stroke="{OBS4}" stroke-width="1.4"/>'
            f'<rect x="{x+16}" y="{y-9}" width="{tw:.0f}" height="18" rx="9" fill="{OBS}" stroke="{CHAMP}" stroke-opacity=".7"/>' + T(title, MONO_M, 11.5, x + 27, y + 4, CHAMP, .6) + vis(D, t_on) + '</g>')

def build(days, langs, nproj, when=None):
    when = when or dt.datetime.now(dt.timezone.utc)
    H = 706
    t = Term(title="vyom@archive: boot", tab=None, path="tmux: vyom", hold=12, min_h=H, speed=.05)
    # ------------------------------------------------ phase 1: BIOS POST
    t.out([("VYOM BIOS v2.6", CHAMP, 1), ("    (C) Archive Systems, all curiosity reserved", DIM)], .25)
    t.blank()
    t.out([("CPU       ", DIM), ("curiosity-core x8 @ 4.20 GHz", IVORY)], .2)
    def mem(D, y0, t0, s):
        o = f'<g opacity="0">{T("Memory    ", MONO, s.size, s.x0, y0, DIM)}{vis(D, t0)}</g>'
        bx = s.x0 + 10 * s.adv
        o += f'<rect x="{bx}" y="{y0-10}" width="220" height="10" rx="3" fill="{OBS3}" opacity="0">{vis(D, t0)}</rect><rect x="{bx}" y="{y0-10}" width="0" height="10" rx="3" fill="{MINT}"><animate attributeName="width" values="0;0;220;220" keyTimes="0;{f4(t0/D)};{f4((t0+1.3)/D)};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect>'
        for k, pct in enumerate(["0%", "25%", "50%", "75%", "100%"]):
            a = t0 + k * .32; b = t0 + (k + 1) * .32 if k < 4 else None
            o += f'<g opacity="0">{T(pct.rjust(4), MONO_M, s.size, bx + 236, y0, CHAMP)}{vis(D, a, b)}</g>'
        o += f'<g opacity="0">{T("65536K OK", MONO_B, s.size, bx + 236 + 6 * s.adv, y0, MINT)}{vis(D, t0 + 1.5)}</g>'
        return o
    t.custom(mem, rows=1); t.wait(1.7)
    t.out([("Storage   ", DIM), ("/dev/vyom ........ ", IVORY), ("OK", MINT, 1)], .25)
    t.blank(); t.out([("Detecting devices ...", DIM)], .3)
    for d_ in ["keyboard", "editor", "terminal", "coffee"]: t.out([("  [ ", DIM), ("found", MINT), (" ] ", DIM), (d_, IVORY)], .28)
    t.blank(); t.out([("Booting from /dev/vyom ...", CHAMP)], .9)
    # ------------------------------------------------ phase 2: login + motd
    t.clear(.5)
    t.out([("Vyom GNU/Linux 6.1  (tty1)", DIM)], .3); t.blank()
    t.cmd([("vyom", MINT)], .35, prompt=False, prefix=[("archive login: ", IVORY)])
    t.cmd([("********", DIM)], .45, prompt=False, prefix=[("Password: ", IVORY)])
    t.out([(f"Last login: {when.strftime('%a %b %d %H:%M:%S')} UTC on tty1", DIM)], .4); t.blank()
    box = [("+" + "-" * 62 + "+", CHAMP)]
    for ln in ["  Welcome to Vyom's archive.", "  Student at Scaler School of Technology.", "  Backend / Full-stack / AI-ML / Computer Vision."]:
        box.append(("|" + ln.ljust(62) + "|", None))
    box.append(("+" + "-" * 62 + "+", CHAMP))
    for txt, col in box:
        if col: t.out([(txt, col)], .14)
        else: t.out([("|", CHAMP), (txt[1:-1], IVORY), ("|", CHAMP)], .14)
    t.blank(); t.cmd("tmux new -s vyom", .7)
    # ------------------------------------------------ phase 3: tmux dashboard
    t.clear(.5); tD = t.t
    CELL = 15; wd, wpx, hpx = pixel_word("VYOM", CELL)
    last = days[-28:]; items = langs.most_common(6); mx = max([c for _, c in items] + [1]); tot = sum(langs.values()) or 1
    top, bot = BAR + 16, H - STATUS - 14; LW = 470
    def dash(D, y0, t0, s):
        o = ""
        # ---- left pane: neofetch
        o += pane(20, top, LW, bot - top, "neofetch", D, t0)
        lx, ly = 20 + 28, top + 40
        o += (f'<clipPath id="lclip"><rect x="0" y="0" width="0" height="800"><animate attributeName="width" values="0;0;{wpx+120:.0f};{wpx+120:.0f}" keyTimes="0;{f4((t0+.5)/D)};{f4((t0+1.4)/D)};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect></clipPath>'
              f'<g clip-path="url(#lclip)"><g transform="translate({lx},{ly})"><use href="#lg" fill="url(#lgrad)"/>{glitch_layers(D, [D*.5, D*.68, D*.9])}</g></g>')
        info = [[("vyom", MINT, 1), ("@", DIM), ("archive", CHAMP, 1)], [("-" * 30, OBS4)],
                [("school  ", CHAMP), ("Scaler School of Technology", IVORY)], [("focus   ", CHAMP), ("Backend, Full-stack", IVORY)],
                [("        ", CHAMP), ("AI / ML, Computer Vision", IVORY)], [("langs   ", CHAMP), ("Java, JavaScript, Python, C++", IVORY)],
                [("stack   ", CHAMP), ("Spring Boot, React, Node.js", IVORY)], [("ops     ", CHAMP), ("Docker, Kubernetes, Git", IVORY)], [("shell   ", CHAMP), ("curiosity", IVORY)]]
        iy = ly + hpx + 40
        for i, runs in enumerate(info): o += f'<g opacity="0">{s._runs(runs, 20 + 28, iy + i * s.lh)}{vis(D, t0 + 1.2 + i * .12)}</g>'
        sy = iy + len(info) * s.lh - 6
        for k, col in enumerate([IVORY, CHAMP, MINT, EMBER, DIM, OBS4]): o += f'<rect x="{48+k*26}" y="{sy}" width="22" height="22" rx="4" fill="{col}" opacity="0">{vis(D, t0 + 2.4 + k * .06)}</rect>'
        ty = sy + 56
        o += f'<g opacity="0">{T("$ ls ~/stack", MONO, 13, 48, ty - 16, DIM)}{vis(D, t0 + 2.8)}</g>'
        for k, tl in enumerate(TOOLS): o += f'<g opacity="0">{icon(tl, 48 + 12 + k * 24.5, ty + 8, 19, IVORY)}{vis(D, t0 + 3.0 + k * .07)}</g>'
        o += f'<g opacity="0">{T(f"{len(TOOLS)} tools  /  {nproj} projects  /  1 curious human", MONO, 12, 48, bot - 22, DIM)}{vis(D, t0 + 4.4)}</g>'
        # ---- right top: htop-style language bars (real data, bars breathe)
        rx, rw = 20 + LW + 12, 1000 - 40 - LW - 12; rh = 262
        o += pane(rx, top, rw, rh, "htop - languages (live)", D, t0 + .4)
        for i, (nm, c) in enumerate(items):
            y = top + 56 + i * 30; w = 250 * c / mx; ta = t0 + 1.0 + i * .2; col = [MINT, CHAMP, EMBER, IVORY, "#4FA58F", DIM][i % 6]
            o += f'<g opacity="0">{T(nm.lower().ljust(11), MONO, 13, rx + 22, y, IVORY)}{T(f"{100*c/tot:>3.0f}%", MONO_M, 13, rx + rw - 22, y, col, 0, "end")}{vis(D, ta)}</g>'
            o += f'<rect x="{rx+130}" y="{y-11}" width="250" height="11" rx="3" fill="{OBS3}" opacity="0">{vis(D, ta)}</rect>'
            o += (f'<rect x="{rx+130}" y="{y-11}" width="0" height="11" rx="3" fill="{col}"><animate attributeName="width" values="0;0;{w:.0f};{w*.93:.0f};{w*1.04:.0f};{w:.0f}" keyTimes="0;{f4(ta/D)};{f4((ta+.6)/D)};{f4((ta+2)/D)};{f4((ta+4)/D)};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect>')
        # ---- right bottom: tail -f ledger.log (real days, scrolling)
        by = top + rh + 12; bh = bot - by
        o += pane(rx, by, rw, bh, "tail -f ledger.log", D, t0 + .7)
        LH = 21; lines = ""
        seq = list(last) + list(last[:14])
        for blk in range(1):
            for i, (d, lvl, n) in enumerate(seq):
                y = i * LH + LH
                col = [DIM, "#4FA58F", MINT, CHAMP, EMBER][lvl]
                rr = [(d + "  ", DIM)]
                rr += [(f"+{n:<3}", col, 1), (" contributions  ", IVORY), ("#" * min(n, 14), col)] if n else [(" .   ", OBS4), ("no activity", OBS4)]
                lines += s._runs(rr, 0, y)
        cy0, ch = by + 34, bh - 48; total = len(last) * LH
        o += (f'<clipPath id="tailclip"><rect x="{rx+8}" y="{cy0}" width="{rw-16}" height="{ch}"/></clipPath><g clip-path="url(#tailclip)" opacity="0">{vis(D, t0 + 1.2)}'
              f'<g transform="translate({rx+22},{cy0})"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -{total}" dur="{len(last)*.8:.0f}s" repeatCount="indefinite"/>{lines}</g></g></g>')
        return o
    t.defs += f'<g id="lg">{wd}</g><linearGradient id="lgrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CHAMP}"/><stop offset="1" stop-color="{EMBER}"/></linearGradient>'
    t.custom(dash, rows=0, t=tD); t.t = tD + 14; t.maxrow = 24
    return t.finish(f"{OUT}/hero.svg", "Vyom Gupta — terminal boot, login and tmux dashboard",
        "A BIOS boot, a login prompt and a tmux dashboard: a pixel-art VYOM logo with a neofetch summary (Scaler School of Technology; backend, full-stack, AI/ML, computer vision), live language bars and a scrolling log of real GitHub contributions.")

def keys():
    items = [("1", "about"), ("2", "projects"), ("3", "stack"), ("4", "ledger"), ("5", "bloom"), ("6", "exit")]
    for n, name in items:
        W, H = 144, 84
        b = (f'<rect x="3" y="12" width="{W-6}" height="{H-16}" rx="14" fill="{OBS4}"/><rect x="3" y="4" width="{W-6}" height="{H-20}" rx="14" fill="{OBS3}" stroke="{CHAMP}" stroke-opacity=".45"/>'
             + T(n, MONO_B, 28, 30, 50, CHAMP, 0, "middle") + T(name.upper(), MONO_M, 12, 52, 47, IVORY, 1.4)
             + f'<rect x="52" y="54" width="0" height="2" fill="{MINT}"><animate attributeName="width" values="0;{text_width(name.upper(), MONO_M, 12, 1.4):.0f};0" dur="3.2s" begin="{int(n)*.4}s" repeatCount="indefinite"/></rect>')
        write(f"{OUT}/key{n}.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>Key {n}: {name}</title><desc>Jump to {name}</desc>{b}</svg>')

def rain(name, label_text, seed, cols=42):
    W, H = 1000, 100; r = random.Random(seed); chars = "01{}[]<>/=+*#$%&;:"; body = ""
    for c in range(cols):
        x = 12 + c * (W - 24) / (cols - 1); n = r.randint(5, 8); dur = r.uniform(3.4, 7.5); beg = -r.uniform(0, dur)
        col = '<g>' + "".join(T(r.choice(chars), MONO, 14, 0, k * 17, IVORY if k == n - 1 else MINT, 0, "middle", opacity=(1 if k == n - 1 else round(.15 + .6 * k / n, 2))) for k in range(n)) + '</g>'
        body += f'<g transform="translate({x:.0f},0)"><g><animateTransform attributeName="transform" type="translate" values="0 -{n*17};0 {H+20}" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/>{col}</g></g>'
    tw = text_width(label_text.upper(), MONO_M, 12, 2.4) + 56
    body += (f'<rect x="{(W-tw)/2:.0f}" y="34" width="{tw:.0f}" height="32" rx="16" fill="{OBS}" stroke="{CHAMP}" stroke-opacity=".6"/>' + T(label_text.upper(), MONO_M, 12, W / 2, 55, CHAMP, 2.4, "middle"))
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{label_text}</title><desc>Decorative divider: falling code</desc>'
         f'<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{OBS}"/><stop offset=".25" stop-color="{OBS}" stop-opacity="0"/><stop offset=".75" stop-color="{OBS}" stop-opacity="0"/><stop offset="1" stop-color="{OBS}"/></linearGradient></defs>'
         f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{OBS}"/>{body}<rect width="{W}" height="{H}" fill="url(#f)"/></g><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{CHAMP}" stroke-opacity=".22"/></svg>')
    write(f"{OUT}/{name}.svg", s)

def rains():
    for i, (n, l) in enumerate([("rain1", "session 02 / projects"), ("rain2", "session 03 / stack"), ("rain3", "session 04 / ledger"), ("rain4", "session 05 / bloom"), ("rain5", "session 06 / exit"), ("rain6", "hidden session")], 1): rain(n, l, i)

if __name__ == "__main__":
    import stats, collections
    d = [(f"2026-12-{i:02d}", i % 5, (i % 5) * 2) for i in range(1, 30)]
    build(d * 2, collections.Counter({"Java": 3, "JavaScript": 6, "Python": 2, "CSS": 2, "HTML": 2, "C": 1}), 3)
