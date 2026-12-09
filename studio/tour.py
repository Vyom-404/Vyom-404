import os, math, random
from kit import *
from mascot import mascot, bubble, stop_header, MASCOT_DEFS
OUT = os.path.join(HERE, "..", "assets", "tour")
STOPS = ["About", "Projects", "Toolkit", "Numbers", "Specimen", "Contact"]

def sky(w, h, seed):
    return (f'<linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{INK}"/><stop offset="1" stop-color="#1D2A4A"/></linearGradient>', f'<rect width="{w}" height="{h}" fill="url(#sky)"/>' + stars(120, w, h, seed))

# ------------------------------------------------------------------ hero
def hero():
    W, H = 1000, 660
    d, b = sky(W, H, 5)
    defs = MASCOT_DEFS + d + (f'<radialGradient id="pl" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#2E9E87"/><stop offset=".6" stop-color="{JADE}"/><stop offset="1" stop-color="#0D3B34"/></radialGradient>'
                              f'<radialGradient id="halo"><stop offset=".7" stop-color="{JADE2}" stop-opacity=".25"/><stop offset="1" stop-color="{JADE2}" stop-opacity="0"/></radialGradient>')
    b += f'<circle cx="905" cy="800" r="440" fill="url(#halo)"/><circle cx="905" cy="800" r="380" fill="url(#pl)"/><path d="M527,790A380,380 0 0 1 905,420" fill="none" stroke="{CHAMP}" stroke-width="2.5" opacity=".8"/>'
    b += f'<ellipse cx="905" cy="800" rx="520" ry="150" fill="none" stroke="{CHAMP}" stroke-opacity=".35" stroke-dasharray="3 9" transform="rotate(-18 905 800)"/>'
    b += f'<circle cx="930" cy="64" r="22" fill="{CHAMP}" opacity=".9"/><circle cx="938" cy="58" r="19" fill="#141D36"/>'   # crescent
    for k in range(3):  # shooting stars
        b += f'<g opacity="0"><animateTransform attributeName="transform" type="translate" values="{200+k*260} {60+k*30};{20+k*260} {200+k*30}" dur="7s" begin="{k*2.3+1}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.9;0" keyTimes="0;.08;.22" dur="7s" begin="{k*2.3+1}s" repeatCount="indefinite"/><path d="M0,0L-70,50" stroke="url(#tail)" stroke-width="2" stroke-linecap="round"/></g>'
    defs += f'<linearGradient id="tail" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
    b += label("portfolio  ·  2026", 56, 78, CHAMP, 12, ls=3.2) + f'<path d="M56,96H128" stroke="{CHAMP}" stroke-width="1.5"/>'
    b += T("Vyom", SERIF, 196, 50, 318, IVORY) + T("Gupta.", SERIF_I, 196, 54, 492, CHAMP)
    b += para("Student at Scaler School of Technology. Full-stack, backend and AI & ML.", SANS, 17, 58, 556, 430, 27, MUTE_D)
    bm, bd, bh = bubble(560, 58, 312, ["Hi, I'm Vee!", "Hop on. I'll give you a tour", "of Vyom's universe."], "down", IVORY, INK, 17, uid="hb", tail_at=200)
    defs += bd
    b += bm + mascot(790, 360, 1.5, "wave", "happy")
    write(f"{OUT}/hero.svg", svg(W, H, b, defs, title="Vyom Gupta — portfolio", desc="Vyom Gupta. Student at Scaler School of Technology. Full-stack, backend and AI and ML. Vee the robot guide says hello and offers a tour."))

def start_button():
    W, H = 300, 60
    b = (f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="30" fill="{CORAL}"/>' + T("START THE TOUR", SANS_SB, 14, 34, 36, "#fff", 2.2)
         + f'<g transform="translate({W-52},30)"><g><animateTransform attributeName="transform" type="translate" values="0 0;5 0;0 0" dur="1.4s" repeatCount="indefinite"/><path d="M-9,0H9M3,-6L9,0L3,6" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
    write(f"{OUT}/start.svg", svg(W, H, b, title="Start the tour", desc="Start the tour", fill=CORAL, radius=30, border=False))

def pills():
    for i, nm in enumerate(STOPS, 1):
        W, H = 150, 46
        b = (f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="23" fill="{INK}"/><circle cx="25" cy="23" r="12" fill="{CHAMP}"/>' + T(str(i), SANS_SB, 13, 25, 28, INK, 0, "middle")
             + T(nm.upper(), SANS_M, 11.5, 47, 27.5, IVORY, 1.4) + f'<circle cx="25" cy="23" r="12" fill="none" stroke="{CHAMP}"><animate attributeName="r" values="12;20" dur="2.6s" begin="{i*.4}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;0" dur="2.6s" begin="{i*.4}s" repeatCount="indefinite"/></circle>')
        write(f"{OUT}/pill{i}.svg", svg(W, H, b, title=f"Stop {i}: {nm}", desc=f"Jump to stop {i}: {nm}", fill=INK, radius=23, border=False))

def nav(i, text):
    W, H = 300, 52
    b = (f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="26" fill="{INK}" stroke="{CHAMP}" stroke-width="1.5"/>' + T(text.upper(), SANS_SB, 12, 28, 31, IVORY, 2)
         + f'<g transform="translate({W-40},26)"><g><animateTransform attributeName="transform" type="translate" values="0 0;5 0;0 0" dur="1.4s" repeatCount="indefinite"/><path d="M-9,0H9M3,-6L9,0L3,6" fill="none" stroke="{CHAMP}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
    write(f"{OUT}/next{i}.svg", svg(W, H, b, title=text, desc=text, fill=INK, radius=26, border=False))

# ------------------------------------------------------------------ stop 1: about
def about():
    W, H = 1000, 470
    defs = f'<linearGradient id="av" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CHAMP}"/><stop offset="1" stop-color="{CORAL}"/></linearGradient><linearGradient id="bgp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{INK}"/><stop offset="1" stop-color="{INK2}"/></linearGradient>'
    b = f'<rect width="{W}" height="{H}" fill="url(#bgp)"/>' + stars(40, W, H, 9)
    b += f'<circle cx="150" cy="235" r="96" fill="none" stroke="{CHAMP}" stroke-opacity=".4" stroke-dasharray="3 8"><animateTransform attributeName="transform" type="rotate" from="0 150 235" to="360 150 235" dur="40s" repeatCount="indefinite"/></circle>'
    b += f'<circle cx="150" cy="235" r="74" fill="url(#av)"/>' + T("VG", SERIF, 62, 150, 258, INK, 0, "middle")
    b += label("education", 56, 366, CHAMP, 10.5) + T("Scaler School", SERIF, 24, 56, 398, IVORY) + T("of Technology", SERIF_I, 24, 56, 428, MUTE_D)
    x0 = 300
    b += label("about", x0, 72, CHAMP, 11.5) + T("Vyom Gupta", SERIF, 62, x0 - 2, 138, IVORY)
    b += para("I enjoy exploring how things work, experimenting with new technologies and turning ambitious ideas into working products.", SANS, 15.5, x0, 188, 600, 25, "#D9D6CC")
    b += f'<path d="M{x0},250H{x0+80}" stroke="{CORAL}" stroke-width="2.5"/><rect x="{x0}" y="249" width="30" height="3" fill="{IVORY}"><animate attributeName="x" values="{x0};{x0+50};{x0}" dur="3s" repeatCount="indefinite"/></rect>'
    b += label("interests", x0, 292, MUTE_D, 10.5)
    chips = ["Software Engineering", "Full-stack Development", "Backend Engineering", "Artificial Intelligence & ML", "Computer Vision"]
    x, y = x0, 312
    for k, c in enumerate(chips):
        tw = text_width(c, SANS_M, 12.5, .3) + 30
        if x + tw > 950: x = x0; y += 46
        col = [JADE2, CHAMP, CORAL, IVORY, JADE2][k]
        b += f'<rect x="{x}" y="{y}" width="{tw:.0f}" height="34" rx="17" fill="none" stroke="{col}" stroke-width="1.4"/><circle cx="{x+16}" cy="{y+17}" r="3.4" fill="{col}"/>' + T(c, SANS_M, 12.5, x + 28, y + 21.5, IVORY, .3)
        x += tw + 10
    write(f"{OUT}/about.svg", svg(W, H, b, defs, title="About Vyom Gupta", fill=INK, desc="Vyom Gupta, student at Scaler School of Technology. Interests: software engineering, full-stack development, backend engineering, artificial intelligence and machine learning, computer vision."))

# ------------------------------------------------------------------ stop 2: projects
def projects():
    W, H = 1000, 640; CW, CH = 446, 262
    P = [("Aarogya Key", "Privacy-preserving healthcare data protection: anonymization, pseudonymization and defence against re-identification.", ["Anonymization", "Pseudonymization"], JADE2),
         ("AttendX", "Hostel attendance with college authentication, Wi-Fi verification, geofencing and face-based identity verification.", ["Geofencing", "Face verification"], CORAL),
         ("DevConnect", "A developer networking platform, built while exploring Java, Spring Boot and PostgreSQL.", ["Java", "Spring Boot", "PostgreSQL"], CHAMP),
         ("Indian Railways AI", "An exploration into intelligent train tracking, inspired by flight tracking platforms.", ["Exploration"], IVORY)]
    defs = f'<linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{INK2}"/><stop offset="1" stop-color="{INK}"/></linearGradient><linearGradient id="sw" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="{CORAL}" stop-opacity=".7"/><stop offset="1" stop-color="{CORAL}" stop-opacity="0"/></linearGradient>'
    b = f'<rect width="{W}" height="{H}" fill="{PAPER}"/>'
    for k, (nm, desc, tags, col) in enumerate(P):
        x, y = 36 + (k % 2) * (CW + 36), 36 + (k // 2) * (CH + 28)
        b += f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="24" fill="url(#cg)"/><rect x="{x}" y="{y}" width="6" height="{CH}" fill="{col}" opacity=".0"/>'
        b += label(f"0{k+1} / 04", x + 28, y + 42, col, 10.5)
        ty = y + 84
        for ln in wrap(nm, SERIF, 31, 250): b += T(ln, SERIF, 31, x + 26, ty, IVORY); ty += 34
        b += para(desc, SANS, 12.2, x + 28, ty + 8, 262, 19, MUTE_D)
        tx = x + 28; tgy = y + CH - 40
        for tg in tags:
            tw = text_width(tg, SANS_M, 10.5, .4) + 22
            b += f'<rect x="{tx}" y="{tgy}" width="{tw:.0f}" height="24" rx="12" fill="none" stroke="{col}" stroke-opacity=".8"/>' + T(tg, SANS_M, 10.5, tx + 11, tgy + 16, IVORY, .4)
            tx += tw + 6
        cx, cy = x + CW - 100, y + 112
        b += f'<circle cx="{cx}" cy="{cy}" r="70" fill="{col}" opacity=".07"/>'
        if k == 0:   # shield + key, records orbiting and being masked
            b += (f'<path d="M{cx},{cy-48}L{cx+38},{cy-32}V{cy+8}Q{cx+38},{cy+42} {cx},{cy+58}Q{cx-38},{cy+42} {cx-38},{cy+8}V{cy-32}Z" fill="{JADE}" fill-opacity=".35" stroke="{col}" stroke-width="3"><animate attributeName="stroke-opacity" values="1;.4;1" dur="3s" repeatCount="indefinite"/></path>'
                  f'<circle cx="{cx}" cy="{cy-8}" r="9" fill="{CHAMP}"/><path d="M{cx-4},{cy-2}H{cx+4}L{cx+7},{cy+22}H{cx-7}Z" fill="{CHAMP}"/>')
            for j in range(6):
                a_ = j * 60
                b += f'<g transform="rotate({a_} {cx} {cy})"><g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="14s" repeatCount="indefinite"/><rect x="{cx+56}" y="{cy-4}" width="12" height="8" rx="2" fill="{IVORY if j%2 else CORAL}"><animate attributeName="opacity" values="1;.2;1" dur="3s" begin="{j*.4}s" repeatCount="indefinite"/></rect></g></g>'
        elif k == 1:  # radar + face
            b += f'<circle cx="{cx}" cy="{cy}" r="58" fill="none" stroke="{col}" stroke-width="1.6"/><circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="{col}" stroke-dasharray="3 5" opacity=".7"/>'
            b += f'<g transform="translate({cx},{cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="4s" repeatCount="indefinite"/><path d="M0,0L58,0A58,58 0 0 0 {58*math.cos(math.radians(-50)):.1f},{58*math.sin(math.radians(-50)):.1f}Z" fill="url(#sw)" transform="rotate(50)"/></g></g>'
            b += f'<ellipse cx="{cx}" cy="{cy}" rx="17" ry="22" fill="none" stroke="{IVORY}" stroke-width="2"/><circle cx="{cx-6}" cy="{cy-5}" r="2.4" fill="{IVORY}"/><circle cx="{cx+6}" cy="{cy-5}" r="2.4" fill="{IVORY}"/><path d="M{cx-6},{cy+8}Q{cx},{cy+13} {cx+6},{cy+8}" fill="none" stroke="{IVORY}" stroke-width="2"/>'
            b += f'<rect x="{cx-22}" y="0" width="44" height="2" fill="{CHAMP}"><animate attributeName="y" values="{cy-26};{cy+26};{cy-26}" dur="2.6s" repeatCount="indefinite"/></rect>'
        elif k == 2:  # network
            nodes = [(cx, cy, 11), (cx - 52, cy - 34, 7), (cx + 54, cy - 30, 8), (cx + 44, cy + 44, 7), (cx - 42, cy + 46, 8), (cx, cy - 64, 5), (cx - 66, cy + 8, 5)]
            E = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 5), (2, 5), (1, 6), (4, 6), (2, 3)]
            for (i, j) in E: b += f'<path d="M{nodes[i][0]},{nodes[i][1]}L{nodes[j][0]},{nodes[j][1]}" stroke="{col}" stroke-width="1.4" opacity=".7"/>'
            for m, (i, j) in enumerate(E[:6]): b += f'<circle r="2.8" fill="{IVORY}"><animateMotion path="M{nodes[i][0]},{nodes[i][1]}L{nodes[j][0]},{nodes[j][1]}" dur="{2+m*.4:.1f}s" begin="{m*.5}s" repeatCount="indefinite"/></circle>'
            for m, (nx, ny, r_) in enumerate(nodes): b += f'<circle cx="{nx}" cy="{ny}" r="{r_}" fill="{INK}" stroke="{col}" stroke-width="2"/>' + (f'<circle cx="{nx}" cy="{ny}" r="{r_}" fill="none" stroke="{col}"><animate attributeName="r" values="{r_};{r_+16}" dur="2.8s" begin="{m*.4}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="2.8s" begin="{m*.4}s" repeatCount="indefinite"/></circle>' if m in (0, 2, 4) else "")
        else:  # track + train
            path = f"M{cx-70},{cy+44}C{cx-30},{cy+44} {cx-30},{cy-10} {cx+8},{cy-10}S{cx+50},{cy-50} {cx+74},{cy-48}"
            b += f'<path d="{path}" fill="none" stroke="{IVORY}" stroke-width="5" opacity=".9"/><path d="{path}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="2 5"/>'
            for (sx, sy) in [(cx - 70, cy + 44), (cx + 8, cy - 10), (cx + 74, cy - 48)]: b += f'<rect x="{sx-5}" y="{sy-5}" width="10" height="10" rx="2" fill="{CHAMP}" stroke="{INK}" stroke-width="2"/>'
            for m in range(5, 0, -1): b += f'<circle r="{5-m*.5:.1f}" fill="{CORAL}" opacity="{.6-m*.1:.2f}"><animateMotion path="{path}" dur="6s" begin="{-m*.18:.2f}s" repeatCount="indefinite"/></circle>'
            b += f'<g><animateMotion path="{path}" dur="6s" repeatCount="indefinite"/><circle r="9" fill="none" stroke="{CORAL}"><animate attributeName="r" values="7;22" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="1.8s" repeatCount="indefinite"/></circle><circle r="7" fill="{CORAL}" stroke="{IVORY}" stroke-width="2"/></g>'
    write(f"{OUT}/projects.svg", svg(W, H, b, defs, title="Projects", fill=PAPER, desc="Four projects. Aarogya Key: privacy-preserving healthcare data protection. AttendX: hostel attendance with college authentication, Wi-Fi verification, geofencing and face verification. DevConnect: a developer networking platform built with Java, Spring Boot and PostgreSQL. Indian Railways AI: an exploration into intelligent train tracking inspired by flight tracking platforms."))

# ------------------------------------------------------------------ stop 3: toolkit orbit
def orbit():
    W, H = 1000, 660; cx, cy = 320, 330
    defs = (f'<linearGradient id="bgp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{INK}"/><stop offset="1" stop-color="#1D2A4A"/></linearGradient>'
            f'<radialGradient id="core" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#2E9E87"/><stop offset=".7" stop-color="{JADE}"/><stop offset="1" stop-color="#0D3B34"/></radialGradient><radialGradient id="cg2"><stop offset=".5" stop-color="{JADE2}" stop-opacity=".35"/><stop offset="1" stop-color="{JADE2}" stop-opacity="0"/></radialGradient>')
    b = f'<rect width="{W}" height="{H}" fill="url(#bgp)"/>' + stars(70, W, H, 21)
    groups = [("Languages", JADE2, ["Java", "JavaScript", "Python", "HTML", "CSS"], 100, 70, 1), ("Frameworks & libraries", CHAMP, ["React", "Spring Boot", "Node.js", "Express", "GSAP"], 162, 100, -1), ("Data & tooling", CORAL, ["MongoDB", "PostgreSQL", "MySQL", "Git", "GitHub"], 224, 140, 1)]
    b += f'<circle cx="{cx}" cy="{cy}" r="90" fill="url(#cg2)"/>'
    for (nm, col, items, r, dur, dr) in groups:
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-opacity=".45" stroke-dasharray="2 7"/>'
        spin = f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="{360*dr} {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/>'
        for j, it in enumerate(items):
            a_ = math.radians(-90 + j * 72 + (20 if dr < 0 else 0)); x, y = cx + r * math.cos(a_), cy + r * math.sin(a_)
            spin += (f'<g transform="translate({x:.1f},{y:.1f})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="{-360*dr}" dur="{dur}s" repeatCount="indefinite"/>'
                     f'<circle r="25" fill="{INK2}" stroke="{col}" stroke-width="1.6"/>' + icon(it, 0, 0, 28, IVORY) + '</g></g>')
        b += spin + '</g>'
    b += f'<circle cx="{cx}" cy="{cy}" r="52" fill="url(#core)"/><circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="{CHAMP}" stroke-width="1.5"><animate attributeName="r" values="52;70" dur="3.4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="3.4s" repeatCount="indefinite"/></circle>' + T("V", SERIF, 58, cx, cy + 20, IVORY, 0, "middle")
    y = 84
    for (nm, col, items, r, dur, dr) in groups:
        b += f'<circle cx="630" cy="{y-5}" r="5" fill="{col}"/>' + label(nm, 646, y, col, 11.5, ls=2.4)
        for j, it in enumerate(items):
            yy = y + 30 + j * 27
            b += icon(it, 642, yy - 6, 18, IVORY) + T(it, SANS_M, 14.5, 664, yy, IVORY, .2)
        y += 30 + 5 * 27 + 30
    write(f"{OUT}/toolkit.svg", svg(W, H, b, defs, title="The toolkit", fill=INK, desc="Technologies Vyom works with, shown as orbiting icons: Java, JavaScript, Python, HTML, CSS; React, Spring Boot, Node.js, Express, GSAP; MongoDB, PostgreSQL, MySQL, Git and GitHub."))

# ------------------------------------------------------------------ stop 6: farewell + buttons
def farewell():
    W, H = 1000, 540
    d, b = sky(W, H, 12)
    defs = MASCOT_DEFS + d + f'<radialGradient id="pl" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#2E9E87"/><stop offset=".6" stop-color="{JADE}"/><stop offset="1" stop-color="#0D3B34"/></radialGradient>'
    b += f'<circle cx="760" cy="720" r="360" fill="url(#pl)"/><path d="M420,690A360,360 0 0 1 760,360" fill="none" stroke="{CHAMP}" stroke-width="2.5" opacity=".8"/>'
    b += label("stop 6 / 6  ·  end of the tour", 56, 74, CHAMP, 11.5, ls=3)
    for i in range(6): b += f'<rect x="{56+i*40}" y="90" width="32" height="5" rx="2.5" fill="{JADE2}"/>'
    b += T("See you in the", SERIF, 84, 52, 232, IVORY) + T("next commit.", SERIF_I, 100, 54, 336, CHAMP)
    b += para("Thanks for touring Vyom's universe. Say hello, or come back later: the specimen regrows every couple of hours.", SANS, 15, 58, 392, 440, 24, MUTE_D)
    bm, bd, bh = bubble(560, 92, 262, ["Thanks for visiting!", "Come back soon."], "down", IVORY, INK, 17, uid="fb", tail_at=170)
    defs += bd
    b += bm + mascot(748, 300, 1.2, "cheer", "happy")
    write(f"{OUT}/farewell.svg", svg(W, H, b, defs, title="See you in the next commit", desc="Vee waves goodbye. See you in the next commit."))

def link_button(name, text, col):
    W, H = 250, 58
    b = f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="29" fill="{INK}" stroke="{col}" stroke-width="2"/>' + T(text, SANS_SB, 13.5, 34, 35, IVORY, 2.4) + f'<path d="M{W-52},37L{W-36},21M{W-46},21H{W-36}V31" fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
    write(f"{OUT}/{name}.svg", svg(W, H, b, title=text, desc=f"Link: {text}", fill=INK, radius=29, border=False))

if __name__ == "__main__":
    hero(); start_button(); pills()
    stop_header(f"{OUT}/h1.svg", 1, "Who is Vyom?", "A quick introduction to the person behind the profile.", ["Meet Vyom!", "Student, builder,", "endless tinkerer."], "right", "happy")
    stop_header(f"{OUT}/h2.svg", 2, "The Projects", "Four things Vyom has been building and exploring.", ["Four projects.", "Watch them move!"], "cheer", "open")
    stop_header(f"{OUT}/h3.svg", 3, "The Toolkit", "Languages, frameworks and tools Vyom works with, in orbit.", ["Fifteen tools,", "all in orbit."], "left", "wink")
    about(); projects(); orbit(); farewell()
    for i, t in enumerate(["Next: Projects", "Next: Toolkit", "Next: Numbers", "Next: Specimen", "Next: Say hello"], 1): nav(i, t)
    link_button("btn-github", "GITHUB", JADE2); link_button("btn-linkedin", "LINKEDIN", CHAMP)
