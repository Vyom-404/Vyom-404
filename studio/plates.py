import math, random, os
from kit import *
OUT = os.path.join(HERE, "..", "assets", "sections")
W, H = 1000, 470

def left_col(n, titles, sub, desc, tags, ink, mute, accent, pill):
    x = 56; s = ""; colw = 410
    s += label(f"exhibit {n:02d} / 04", x, 58, accent)
    size = 100 if len(titles) == 1 else 70
    while max(text_width(t, ANTON, size, 2) for t in titles) > colw: size -= 2
    y = 74 + size * 0.84
    for i, t in enumerate(titles):
        s += T(t, ANTON, size, x - 2, y, ink, 2)
        if i < len(titles) - 1: y += size * 0.96
    # lower group is bottom-anchored: big gap under the title, text settles at the foot of the plate
    sl = wrap(sub, SERIF_I, 25, colw); dl = wrap(desc, MONO, 12.5, colw, 0.1)
    rows = 1; tx_ = x
    for tg in tags:
        tw = text_width(tg.upper(), MONO, 10, 1.2) + 20
        if tx_ + tw > x + colw + 20: rows += 1; tx_ = x
        tx_ += tw + 8
    gh = len(sl) * 29 + 22 + len(dl) * 19.5 + 16 + rows * 30
    y = H - 56 - gh
    for ln in sl:
        s += T(ln, SERIF_I, 25, x, y + 22, accent); y += 29
    y += 28
    s += "\n".join(T(l, MONO, 12.5, x, y + i * 19.5, ink, 0.1, opacity=0.86) for i, l in enumerate(dl))
    ty = y + len(dl) * 19.5 + 4
    tx = x
    for tg in tags:
        tw = text_width(tg.upper(), MONO, 10, 1.2) + 20
        if tx + tw > x + colw + 20: tx = x; ty += 30
        s += f'<rect x="{tx:.1f}" y="{ty:.1f}" width="{tw:.1f}" height="23" rx="11.5" fill="none" stroke="{pill}" stroke-width="1"/>' + T(tg.upper(), MONO, 10, tx + 10, ty + 15.5, ink, 1.2)
        tx += tw + 8
    print("  plate", n, "text bottom", round(ty + 23), "of", H)
    return s

# ---------------------------------------------------------------- 1. AAROGYA KEY
def aarogya():
    rnd = random.Random(11)
    defs = (f'<radialGradient id="g1" cx=".72" cy=".5" r=".6"><stop offset="0" stop-color="{VERDIGRIS}" stop-opacity=".22"/><stop offset="1" stop-color="{VERDIGRIS}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="sc" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{VERDIGRIS}" stop-opacity=".35"/><stop offset="1" stop-color="{VERDIGRIS}" stop-opacity="0"/></linearGradient>')
    b = f'<rect width="{W}" height="{H}" fill="url(#g1)"/>'
    b += left_col(1, ["AAROGYA", "KEY"], "Privacy-preserving healthcare data protection.",
                  "Exploring how sensitive healthcare data can be protected: anonymization, pseudonymization and defence against re-identification.",
                  ["Anonymization", "Pseudonymization", "Re-identification"], BONE, BONE_DIM, VERDIGRIS, VERDIGRIS)
    x0, y0 = 528, 82
    b += label("record", x0, 62, BONE_DIM, 9.5) + label("pseudonym", 842, 62, VERDIGRIS, 9.5, "end")
    hexs = "0123456789ABCDEF"
    for r in range(9):
        y = y0 + r * 33
        wn, wv = rnd.randint(92, 150), rnd.randint(50, 96)
        b += f'<path d="M{x0},{y+27}H{842}" stroke="{BONE_DIM}" stroke-width=".7" opacity=".28"/>'
        b += f'<rect x="{x0}" y="{y+7}" width="34" height="9" fill="{BONE_DIM}" opacity=".4"/><rect x="{x0+46}" y="{y+7}" width="{wn}" height="9" fill="{BONE}" opacity=".45"/><rect x="{x0+60+wn}" y="{y+7}" width="{wv}" height="9" fill="{BONE_DIM}" opacity=".3"/>'
        full = 60 + wn
        b += (f'<rect x="{x0-3}" y="{y+3}" width="0" height="17" fill="{VERDIGRIS}"><animate attributeName="width" values="0;{full+6};{full+6};0" keyTimes="0;.14;.86;1" dur="10s" begin="{r*0.5:.1f}s" repeatCount="indefinite"/></rect>')
        for j in range(3):
            tok = "".join(rnd.choice(hexs) for _ in range(2)) + "·" + "".join(rnd.choice(hexs) for _ in range(4)) + "·" + "".join(rnd.choice(hexs) for _ in range(2))
            vals = ["0", "0", "0"]; vals[j] = "1"
            b += f'<g opacity="0">{T(tok, MONO, 11, 842, y + 16, VERDIGRIS, 0.5, "end")}<animate attributeName="opacity" values="{";".join(vals)}" calcMode="discrete" dur="3.6s" begin="{r*0.3:.1f}s" repeatCount="indefinite"/></g>'
    # scan sweep
    b += f'<g><rect x="{x0-8}" y="0" width="{842-x0+16}" height="46" fill="url(#sc)"/><rect x="{x0-8}" y="45" width="{842-x0+16}" height="1.5" fill="{VERDIGRIS}"/><animateTransform attributeName="transform" type="translate" values="0 62;0 396;0 62" keyTimes="0;.5;1" dur="7s" repeatCount="indefinite"/></g>'
    # the key
    key = (f'<circle cx="0" cy="0" r="36" fill="{BASALT2}" stroke="{BRASS}" stroke-width="5"/><circle cx="0" cy="0" r="11" fill="none" stroke="{BRASS}" stroke-width="2.5"/>'
           f'<path d="M36,-5H150V5H36Z M112,5V32H126V5 M134,5V22H146V5" fill="{BASALT2}" stroke="{BRASS}" stroke-width="2.5" stroke-linejoin="round"/>'
           f'<circle cx="0" cy="0" r="46" fill="none" stroke="{BRASS}" stroke-width="1" opacity=".5" stroke-dasharray="2 5"/>')
    b += (f'<g transform="translate(640,262) rotate(-30)"><g><animateTransform attributeName="transform" type="rotate" values="0;9;0;-5;0" dur="9s" repeatCount="indefinite"/>{key}</g></g>')
    b += frame_marks(W, H)
    write(f"{OUT}/plate-1-aarogya.svg", svg(W, H, b, defs, title="Exhibit 01 — Aarogya Key",
          desc="Aarogya Key: privacy-preserving healthcare data protection — anonymization, pseudonymization and protection against re-identification. A key moves across a grid of records while identifiers are redacted and replaced with pseudonyms.", bg=BASALT2))

# ---------------------------------------------------------------- 2. ATTENDX
def attendx():
    cx, cy, R = 748, 236, 150
    rnd = random.Random(5)
    defs = (f'<radialGradient id="g2" cx=".74" cy=".5" r=".55"><stop offset="0" stop-color="{CINNABAR}" stop-opacity=".28"/><stop offset="1" stop-color="{CINNABAR}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="sw" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="{CINNABAR}" stop-opacity=".75"/><stop offset="1" stop-color="{CINNABAR}" stop-opacity="0"/></linearGradient>')
    b = f'<rect width="{W}" height="{H}" fill="url(#g2)"/>'
    b += left_col(2, ["ATTENDX"], "Smarter hostel attendance.",
                  "A hostel attendance application combining college authentication, Wi-Fi verification, geofencing and face-based identity verification.",
                  ["College auth", "Wi-Fi", "Geofencing", "Face verification"], BONE, BONE_DIM, CINNABAR, CINNABAR)
    for r_ in (R, R * .72, R * .44, R * .2):
        b += f'<circle cx="{cx}" cy="{cy}" r="{r_:.1f}" fill="none" stroke="{CINNABAR}" stroke-width="1" opacity=".55" stroke-dasharray="{"none" if r_==R else "4 6"}"/>'
    b += f'<path d="M{cx-R-12},{cy}H{cx+R+12}M{cx},{cy-R-12}V{cy+R+12}" stroke="{BONE_DIM}" stroke-width=".7" opacity=".4"/>'
    # geofence polygon (marching ants)
    pts = [(cx + (R + 16) * math.cos(a) * (1 + .05 * math.sin(3 * a)), cy + (R + 16) * math.sin(a) * (1 + .05 * math.sin(3 * a))) for a in [i * math.pi / 3 + .3 for i in range(6)]]
    b += f'<path d="M{" L".join(f"{x:.1f},{y:.1f}" for x, y in pts)}Z" fill="none" stroke="{BRASS}" stroke-width="1.6" stroke-dasharray="7 6"><animate attributeName="stroke-dashoffset" values="0;-26" dur="1.6s" repeatCount="indefinite"/></path>'
    for (x, y) in pts: b += f'<rect x="{x-3:.1f}" y="{y-3:.1f}" width="6" height="6" fill="{BRASS}"/>'
    # sweep
    b += (f'<g transform="translate({cx},{cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="5s" repeatCount="indefinite"/>'
          f'<path d="M0,0L{R},0A{R},{R} 0 0 0 {R*math.cos(math.radians(-55)):.1f},{R*math.sin(math.radians(-55)):.1f}Z" fill="url(#sw)" opacity=".85" transform="rotate(55)"/>'
          f'<path d="M0,0H{R}" stroke="{CINNABAR}" stroke-width="2"/></g></g>')
    # blips lit when the sweep passes
    for ang, rad in [(20, .6), (110, .82), (200, .5), (290, .74), (330, .3)]:
        px, py = cx + R * rad * math.cos(math.radians(ang)), cy + R * rad * math.sin(math.radians(ang))
        t0 = ang / 360 * 5
        b += (f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="{BONE}" opacity=".15"><animate attributeName="opacity" values="1;.15;.15" keyTimes="0;.5;1" dur="5s" begin="{t0:.2f}s" repeatCount="indefinite"/></circle>'
              f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="none" stroke="{BONE}" opacity="0"><animate attributeName="r" values="4;22" dur="5s" begin="{t0:.2f}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0;0" keyTimes="0;.4;1" dur="5s" begin="{t0:.2f}s" repeatCount="indefinite"/></circle>')
    # face mesh
    P = []
    FS = 1.1
    for i in range(30):  # head outline, tapered towards the chin
        t = 2 * math.pi * i / 30
        taper = 1 - 0.28 * max(0, math.sin(t)) ** 2
        P.append((cx + FS * 50 * math.cos(t) * taper, cy - 4 + FS * 66 * math.sin(t)))
    for sx in (-1, 1):  # eyes + brows
        for k in range(6):
            a = k * math.pi / 3; P.append((cx + sx * FS * 25 + FS * 11 * math.cos(a), cy - 16 + FS * 4.5 * math.sin(a)))
        for k in range(4): P.append((cx + sx * FS * (12 + k * 8), cy - 34 - (3 if k in (1, 2) else 0)))
    P += [(cx, cy - 14), (cx, cy - 2), (cx - 7, cy + 14), (cx, cy + 17), (cx + 7, cy + 14), (cx - 12, cy + 10), (cx + 12, cy + 10)]
    for k in range(9): P.append((cx + FS * 17 * math.cos(math.pi * k / 8), cy + 38 + FS * 5 * math.sin(math.pi * k / 8)))
    for (px_, py_) in [(-44, 0), (44, 0), (-34, 28), (34, 28), (0, -48), (0, -36)]: P.append((cx + px_ * FS, cy + py_ * FS))
    edges = set()
    for i, p in enumerate(P):
        d = sorted(range(len(P)), key=lambda j: (P[j][0] - p[0]) ** 2 + (P[j][1] - p[1]) ** 2)[1:5]
        for j in d: edges.add((min(i, j), max(i, j)))
    b += f'<g opacity=".8"><path d="{"".join(f"M{P[i][0]:.1f},{P[i][1]:.1f}L{P[j][0]:.1f},{P[j][1]:.1f}" for i, j in edges)}" stroke="{BONE}" stroke-width=".7" opacity=".4" fill="none"/>'
    b += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.7" fill="{BONE}"/>' for x, y in P) + '</g>'
    # verification line over the face
    b += (f'<g><rect x="{cx-70}" y="-1" width="140" height="2" fill="{BRASS}"/><animateTransform attributeName="transform" type="translate" values="0 {cy-76};0 {cy+70};0 {cy-76}" dur="3.4s" repeatCount="indefinite"/></g>')
    # wifi arcs
    wx, wy = 548, 392
    for k, r_ in enumerate((14, 26, 38)):
        a0, a1 = math.radians(-135), math.radians(-45)
        b += f'<path d="M{wx+r_*math.cos(a0):.1f},{wy+r_*math.sin(a0):.1f}A{r_},{r_} 0 0 1 {wx+r_*math.cos(a1):.1f},{wy+r_*math.sin(a1):.1f}" fill="none" stroke="{BRASS}" stroke-width="2.4" stroke-linecap="round" opacity=".25"><animate attributeName="opacity" values=".25;1;.25;.25" keyTimes="0;.2;.5;1" dur="2.4s" begin="{k*.3}s" repeatCount="indefinite"/></path>'
    b += f'<circle cx="{wx}" cy="{wy}" r="3" fill="{BRASS}"/>' + label("wi-fi verified", wx + 22, wy + 4, BRASS, 9.5)
    b += label("inside fence", 940, 430, CINNABAR, 9.5, "end")
    b += frame_marks(W, H)
    write(f"{OUT}/plate-2-attendx.svg", svg(W, H, b, defs, title="Exhibit 02 — AttendX",
          desc="AttendX: a hostel attendance application combining college authentication, Wi-Fi verification, geofencing and face-based identity verification. A radar sweeps a geofenced boundary around a face landmark mesh.", bg=BASALT))

# ---------------------------------------------------------------- 3. DEVCONNECT
def devconnect():
    rnd = random.Random(21)
    defs = f'<radialGradient id="g3" cx=".72" cy=".5" r=".6"><stop offset="0" stop-color="{BRASS}" stop-opacity=".2"/><stop offset="1" stop-color="{BRASS}" stop-opacity="0"/></radialGradient>'
    b = f'<rect width="{W}" height="{H}" fill="url(#g3)"/>'
    b += left_col(3, ["DEVCONNECT"], "A platform for developers.",
                  "A developer networking platform, built while exploring backend engineering with Java, Spring Boot and PostgreSQL.",
                  ["Java", "Spring Boot", "PostgreSQL"], BONE, BONE_DIM, BRASS, BRASS)
    nodes = [(742, 214, 15), (620, 120, 8), (860, 112, 9), (940, 236, 7), (884, 342, 10), (720, 372, 8), (590, 290, 9), (560, 188, 6), (800, 196, 6), (690, 62, 6), (930, 150, 6), (800, 292, 7), (640, 204, 6), (870, 410, 5)]
    E = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 7), (1, 9), (2, 9), (2, 10), (3, 10), (3, 4), (4, 13), (5, 6), (6, 7), (0, 8), (8, 2), (8, 11), (11, 4), (11, 5), (12, 0), (12, 6), (12, 1)]
    for k, (i, j) in enumerate(E):
        (x1, y1, _), (x2, y2, _) = nodes[i], nodes[j]
        L = math.hypot(x2 - x1, y2 - y1)
        b += (f'<path d="M{x1},{y1}L{x2},{y2}" stroke="{BRASS}" stroke-width="1.1" fill="none" opacity=".8" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}">'
              f'<animate attributeName="stroke-dashoffset" values="{L:.0f};0;0;{L:.0f}" keyTimes="0;.16;.9;1" dur="12s" begin="{k*.35:.2f}s" repeatCount="indefinite"/></path>')
    # packets
    for k, (i, j) in enumerate(rnd.sample(E, 9)):
        (x1, y1, _), (x2, y2, _) = nodes[i], nodes[j]
        b += f'<circle r="2.8" fill="{BONE}"><animateMotion path="M{x1},{y1}L{x2},{y2}" dur="{2.2 + (k % 4) * .7:.1f}s" begin="{k*.6:.1f}s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.7;1" calcMode="linear"/></circle>'
    for k, (x, y, r) in enumerate(nodes):
        main = k == 0
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BASALT2}" stroke="{BRASS}" stroke-width="{2 if main else 1.4}"/>'
        if main:
            b += f'<circle cx="{x}" cy="{y}" r="5" fill="{BONE}"/>'
        else:
            b += f'<circle cx="{x}" cy="{y}" r="{max(r-4,2)}" fill="{CINNABAR if k%5==2 else BRASS}" opacity=".9"/>'
        if k in (0, 4, 2, 6):
            b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{BRASS}"><animate attributeName="r" values="{r};{r+22}" dur="3s" begin="{k*.5}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="3s" begin="{k*.5}s" repeatCount="indefinite"/></circle>'
    b += label("{ developers connecting }", 940, 424, BRASS, 9.5, "end")
    b += frame_marks(W, H)
    write(f"{OUT}/plate-3-devconnect.svg", svg(W, H, b, defs, title="Exhibit 03 — DevConnect",
          desc="DevConnect: a developer networking platform built while exploring Java, Spring Boot and PostgreSQL. An animated network of developer nodes connecting.", bg=BASALT2))

# ---------------------------------------------------------------- 4. INDIAN RAILWAYS AI (vellum, inverted)
def railways():
    ink = BASALT; line = "#CFC5A6"
    defs = ""
    b = ""
    for gx in range(500, 981, 40): b += f'<path d="M{gx},30V410" stroke="{line}" stroke-width="1"/>'
    for gy in range(30, 411, 40): b += f'<path d="M500,{gy}H980" stroke="{line}" stroke-width="1"/>'
    b += left_col(4, ["INDIAN", "RAILWAYS AI"], "An exploration in train tracking.",
                  "Exploring intelligent train tracking, inspired by flight tracking platforms.",
                  ["Train tracking", "AI", "Exploration"], ink, "#6b6554", CINNABAR, ink)
    main = "M520,360C600,350 640,250 720,236S830,300 880,210S930,120 975,92"
    br1 = "M520,120C610,130 650,190 720,236"
    br2 = "M720,236C760,180 800,130 860,70"
    for p in (br1, br2, main):
        b += f'<path d="{p}" fill="none" stroke="{ink}" stroke-width="3.4"/><path d="{p}" fill="none" stroke="{BONE}" stroke-width="1.2" stroke-dasharray="3 5"/>'
    for (x, y) in [(720, 236), (880, 210), (520, 360), (975, 92), (520, 120), (860, 70)]:
        b += f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="{BONE}" stroke="{ink}" stroke-width="2"/>'
    # predicted path ahead (marching)
    b += f'<path d="M880,210C930,120 950,100 975,92" fill="none" stroke="{CINNABAR}" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"><animate attributeName="stroke-dashoffset" values="0;-16" dur="1.2s" repeatCount="indefinite"/></path>'
    # trail + train riding the same path
    for k in range(7, 0, -1):
        b += f'<circle r="{4.5 - k*.4:.1f}" fill="{CINNABAR}" opacity="{0.55 - k*.07:.2f}"><animateMotion path="{main}" dur="14s" begin="{-k*.22:.2f}s" repeatCount="indefinite" calcMode="linear"/></circle>'
    b += (f'<g><animateMotion path="{main}" dur="14s" repeatCount="indefinite" calcMode="linear"/>'
          f'<circle r="8" fill="none" stroke="{CINNABAR}" stroke-width="1.5"><animate attributeName="r" values="7;34" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="2s" repeatCount="indefinite"/></circle>'
          f'<circle r="7" fill="{CINNABAR}" stroke="{ink}" stroke-width="2"/>'
          f'<path d="M12,-12H28" stroke="{ink}" stroke-width="1.2"/>'
          f'<g transform="translate(14,-58)"><rect width="104" height="44" fill="{ink}"/>'
          + T("TRAIN", MONO_M, 9, 8, 15, BONE, 1.5) + f'<rect x="46" y="8" width="48" height="8" fill="{BONE}" opacity=".35"/>'
          + T("ETA", MONO_M, 9, 8, 33, BONE, 1.5) + f'<rect x="46" y="26" width="34" height="8" fill="{CINNABAR}"/></g></g>')
    b += label("live position  →  estimated arrival", 970, 424, "#6b6554", 9.5, "end")
    b += frame_marks(W, H, ink, op=.5)
    write(f"{OUT}/plate-4-railways.svg", svg(W, H, b, defs, title="Exhibit 04 — Indian Railways AI",
          desc="Indian Railways AI: an exploration into intelligent train tracking, inspired by flight tracking platforms. A train marker travels along a railway map with a fading trail and a predicted path ahead.", bg=BONE, grain=False))

if __name__ == "__main__":
    aarogya(); attendx(); devconnect(); railways()
