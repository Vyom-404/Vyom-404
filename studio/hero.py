import os, random
from kit import *
from term import *
OUT = os.path.join(HERE, "..", "assets", "term")

def glitch_layers(D, bursts, uid="lg"):
    """two offset colour layers that flash for a few frames at each burst"""
    kt, ve, vm, vo = [0.0], ["0 0"], ["0 0"], ["0"]
    steps = [((-6, 1), (5, -1)), ((5, -2), (-4, 2)), ((-3, 0), (3, 0)), ((0, 0), (0, 0))]
    for b in bursts:
        for k, (e, m) in enumerate(steps):
            kt.append((b + k * .07) / D); ve.append(f"{e[0]} {e[1]}"); vm.append(f"{m[0]} {m[1]}"); vo.append(".85" if k < 3 else "0")
    kt.append(1.0); ve.append("0 0"); vm.append("0 0"); vo.append("0")
    ks = ";".join(f"{k:.4f}" for k in kt)
    mk = lambda col, vv: (f'<use href="#{uid}" fill="{col}" opacity="0"><animateTransform attributeName="transform" type="translate" values="{";".join(vv)}" keyTimes="{ks}" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/>'
                          f'<animate attributeName="opacity" values="{";".join(vo)}" keyTimes="{ks}" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/></use>')
    return mk(EMBER, ve) + mk(MINT, vm)

def hero():
    t = Term(title="vyom@archive: ~ — boot", hold=9.0, min_h=620)
    t.out([("[  ", DIM), ("OK", MINT, 1), ("  ] ", DIM), ("Mounting /dev/vyom ........................ done", IVORY)], .32)
    t.out([("[  ", DIM), ("OK", MINT, 1), ("  ] ", DIM), ("Loading interests: backend, full-stack, ai/ml, vision", IVORY)], .32)
    t.out([("[  ", DIM), ("OK", MINT, 1), ("  ] ", DIM), ("Starting creativity.service", IVORY)], .5)
    t.blank(); t.cmd("neofetch", .5)
    CELL = 22; wd, wpx, hpx = pixel_word("VYOM", CELL)
    info = [[("vyom", MINT, 1), ("@", DIM), ("archive", CHAMP, 1)], [("-" * 36, OBS4)],
            [("school  ", CHAMP), ("Scaler School of Technology", IVORY)], [("focus   ", CHAMP), ("Backend, Full-stack", IVORY)],
            [("        ", CHAMP), ("AI / ML, Computer Vision", IVORY)], [("langs   ", CHAMP), ("Java, JavaScript, Python", IVORY)],
            [("stack   ", CHAMP), ("Spring Boot, React, Node.js", IVORY)], [("data    ", CHAMP), ("PostgreSQL, MySQL, MongoDB", IVORY)],
            [("shell   ", CHAMP), ("curiosity", IVORY)]]
    t0_logo = t.t
    def logo(D, y0, t0, s):
        top = y0 - s.lh + 14; ix = s.x0 + 2
        out = (f'<g clip-path="url(#lclip)"><g transform="translate({ix},{top})"><use href="#lg" fill="url(#lgrad)"/>'
               + f'<g>{glitch_layers(D, [D*.40, D*.62, D*.84])}</g></g></g>')
        for i, runs in enumerate(info):
            out += f'<g opacity="0">{s._runs(runs, s.x0 + wpx + 56, y0 + i * s.lh)}{vis(D, t0 + 1.0 + i * .2)}</g>'
        sx = s.x0 + wpx + 56
        for k, col in enumerate([IVORY, CHAMP, MINT, EMBER, DIM, OBS4]):
            out += f'<rect x="{sx + k*26}" y="{y0 + len(info)*s.lh - 8}" width="22" height="22" rx="4" fill="{col}" opacity="0">{vis(D, t0 + 1.0 + len(info)*.2 + k*.06)}</rect>'
        return out
    t.defs = (f'<g id="lg">{wd}</g><linearGradient id="lgrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CHAMP}"/><stop offset="1" stop-color="{EMBER}"/></linearGradient>')
    # clip reveal for the logo (left -> right scan)
    def clipdef(D, t0):
        return (f'<clipPath id="lclip"><rect x="0" y="0" width="0" height="700"><animate attributeName="width" values="0;0;{wpx+80:.0f};{wpx+80:.0f}" keyTimes="0;{t0/D:.4f};{(t0+.9)/D:.4f};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect></clipPath>')
    t.custom(logo, rows=10); t.wait(3.3)
    t.cmd("./tour --start", .4)
    t.out([("Welcome to Vyom's archive. ", IVORY), ("Press a key below", CHAMP), (", or just keep scrolling.", IVORY)], .3)
    t.prompt_only()
    D = t.t + t.hold
    t.defs += clipdef(D, t0_logo)
    t.finish(f"{OUT}/hero.svg", "Vyom Gupta — terminal boot sequence", "A terminal boots up, prints a pixel-art VYOM logo and a neofetch-style summary: Vyom Gupta, Scaler School of Technology, focus on backend, full-stack, AI/ML and computer vision.")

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

if __name__ == "__main__":
    hero(); keys(); rain("rain1", "session 02 / projects", 1); rain("rain2", "session 03 / stack", 2); rain("rain3", "session 04 / ledger", 3); rain("rain4", "session 05 / bloom", 4); rain("rain5", "session 06 / exit", 5); rain("rain6", "hidden session", 6)
