import os, math, random
from kit import *
from term import *
OUT = os.path.join(HERE, "..", "assets", "term")

def kv(k, v, kc=MINT, vc=IVORY): return [(k, kc), (v, vc)]

def about():
    t = Term(title="vyom@archive: ~/about", hold=8)
    t.cmd("cat about.txt", .3)
    t.out([("# ", DIM), ("Vyom Gupta", CHAMP, 1)], .2)
    for ln in wrap("I enjoy exploring how things work, experimenting with new technologies and turning ambitious ideas into working products.", MONO, 14, 100 * t.adv): t.out(ln, .22)
    t.blank(); t.cmd("grep -i education profile.yml", .4)
    t.out([("education", MINT), (": ", DIM), ("Scaler School of Technology", IVORY)], .3)
    t.blank(); t.cmd("cat interests.json", .4)
    J = lambda s, c=IVORY: (s, c)
    rows = [[J("{", DIM)], [J("  ", DIM), J('"interests"', MINT), J(": [", DIM)]]
    vals = ["Software Engineering", "Full-stack Development", "Backend Engineering", "Artificial Intelligence & Machine Learning", "Computer Vision"]
    for i, v in enumerate(vals): rows.append([J("    ", DIM), J(f'"{v}"', CHAMP), J("," if i < len(vals) - 1 else "", DIM)])
    rows += [[J("  ]", DIM)], [J("}", DIM)]]
    for r in rows: t.out(r, .16)
    t.prompt_only()
    t.finish(f"{OUT}/about.svg", "About Vyom Gupta — terminal", "cat about.txt: Vyom Gupta. I enjoy exploring how things work, experimenting with new technologies and turning ambitious ideas into working products. Education: Scaler School of Technology. Interests: software engineering, full-stack development, backend engineering, artificial intelligence and machine learning, computer vision.")

def _readme(t, title, lines):
    t.cmd("cat README.md", .3); t.out([("# ", DIM), (title, CHAMP, 1)], .2)
    for ln in lines:
        for w in wrap(ln, MONO, 14, 100 * t.adv): t.out(w, .2)

def aarogya():
    t = Term(title="vyom@archive: ~/projects/aarogya-key", hold=9)
    _readme(t, "Aarogya Key", ["Privacy-preserving healthcare data protection.", "Anonymization, pseudonymization and protection against re-identification."])
    t.blank(); t.cmd("./aarogya --demo redact", .3); t.out([("(sample data, illustrative output)", DIM)], .3)
    fields = [("name", "A. Sample", "PSN-7F3A"), ("phone", "+00 00000 00000", "PSN-91C2"), ("patient_id", "ID-000000", "PSN-04BE")]
    def demo(D, y0, t0, s):
        o = s._runs([("field", DIM), ("             ", DIM), ("raw", DIM), ("                    ", DIM), ("protected", DIM)], s.x0, y0)
        for i, (f, raw, tok) in enumerate(fields):
            y = y0 + (i + 1) * s.lh; ta = t0 + .4 + i * 1.5; xr = s.x0 + 14 * s.adv; xp = s.x0 + 34 * s.adv
            o += f'<g opacity="0">{T(f, MONO, s.size, s.x0, y, MINT)}{vis(D, ta)}</g>'
            o += f'<g opacity="0">{T(raw, MONO, s.size, xr, y, IVORY)}{vis(D, ta, ta + 1.2)}</g>'
            bw = len(raw) * s.adv + 8
            o += f'<rect x="{xr-4:.1f}" y="{y-s.size:.1f}" width="0" height="{s.size+6}" fill="{EMBER}" opacity="0"><animate attributeName="width" values="0;0;{bw:.0f};{bw:.0f}" keyTimes="0;{(ta+.5)/D:.4f};{(ta+.9)/D:.4f};1" dur="{D:.2f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1" keyTimes="0;{(ta+.5)/D:.4f};1" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/></rect>'
            o += f'<g opacity="0">{T("-> ", MONO, s.size, xp - 3 * s.adv, y, DIM)}{T(tok, MONO_M, s.size, xp, y, MINT)}{vis(D, ta + 1.7)}</g>'
        return o
    t.custom(demo, rows=4); t.wait(5.2)
    t.out([("[  ", DIM), ("OK", MINT, 1), ("  ] ", DIM), ("direct identifiers replaced with pseudonyms", IVORY)], .3); t.prompt_only()
    t.finish(f"{OUT}/aarogya.svg", "Aarogya Key — terminal", "Aarogya Key: privacy-preserving healthcare data protection. Anonymization, pseudonymization and protection against re-identification. An illustrative demo shows sample identifiers being redacted and replaced with pseudonyms.")

def attendx():
    t = Term(title="vyom@archive: ~/projects/attendx", hold=9)
    _readme(t, "AttendX", ["A hostel attendance application: college authentication, Wi-Fi verification,", "geofencing and face-based identity verification."])
    t.blank(); t.cmd("./attendx --verify", .3); t.out([("(illustrative output)", DIM)], .3)
    steps = ["college authentication", "wi-fi verification", "geofence check", "face-based identity verification"]
    def run(D, y0, t0, s):
        o = ""
        for i, nm in enumerate(steps):
            y = y0 + i * s.lh; ta = t0 + .3 + i * 1.3
            line = f"[{i+1}/4] {nm} "; dots = "." * max(2, 46 - len(line))
            o += f'<g opacity="0">{s._runs([(f"[{i+1}/4] ", DIM), (nm + " ", IVORY), (dots, OBS4)], s.x0, y)}{vis(D, ta)}</g>'
            ox = s.x0 + 52 * s.adv
            if i == 3:
                o += f'<rect x="{ox:.0f}" y="{y-9}" width="120" height="8" rx="4" fill="{OBS3}" opacity="0">{vis(D, ta)}</rect><rect x="{ox:.0f}" y="{y-9}" width="0" height="8" rx="4" fill="{MINT}"><animate attributeName="width" values="0;0;120;120" keyTimes="0;{ta/D:.4f};{(ta+.9)/D:.4f};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect>'
                ox += 132
            o += f'<g opacity="0">{T("OK", MONO_B, s.size, ox, y, MINT)}{vis(D, ta + (1.0 if i == 3 else .6))}</g>'
        cx, cy, R = 820, y0 - 40, 78
        o += f'<g opacity=".9"><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{EMBER}" stroke-opacity=".7"/><circle cx="{cx}" cy="{cy}" r="{R*.55:.0f}" fill="none" stroke="{EMBER}" stroke-opacity=".4" stroke-dasharray="3 5"/><path d="M{cx-R},{cy}H{cx+R}M{cx},{cy-R}V{cy+R}" stroke="{OBS4}"/>'
        o += f'<g transform="translate({cx},{cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="4s" repeatCount="indefinite"/><path d="M0,0L{R},0A{R},{R} 0 0 0 {R*math.cos(math.radians(-45)):.1f},{R*math.sin(math.radians(-45)):.1f}Z" fill="{EMBER}" opacity=".35" transform="rotate(45)"/><path d="M0,0H{R}" stroke="{EMBER}" stroke-width="2"/></g></g>'
        for a_, r_ in [(30, .6), (150, .75), (250, .4)]:
            px, py = cx + R * r_ * math.cos(math.radians(a_)), cy + R * r_ * math.sin(math.radians(a_))
            o += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="3.5" fill="{IVORY}"><animate attributeName="opacity" values="1;.1;.1" keyTimes="0;.45;1" dur="4s" begin="{a_/360*4:.1f}s" repeatCount="indefinite"/></circle>'
        o += T("inside geofence", MONO, 11, cx, cy + R + 22, DIM, 1, "middle") + "</g>"
        return o
    t.custom(run, rows=5); t.wait(6.3)
    t.out([("status", MINT), (": ", DIM), ("verified", IVORY)], .3); t.prompt_only()
    t.finish(f"{OUT}/attendx.svg", "AttendX — terminal", "AttendX: a hostel attendance application with college authentication, Wi-Fi verification, geofencing and face-based identity verification. An illustrative terminal shows the four verification steps passing next to a radar sweep.")

def devconnect():
    t = Term(title="vyom@archive: ~/projects/devconnect", hold=9)
    _readme(t, "DevConnect", ["A developer networking platform, built while exploring", "Java, Spring Boot and PostgreSQL."])
    t.blank(); t.cmd("./mvnw spring-boot:run", .3); t.out([("(illustrative output)", DIM)], .3)
    L = [("java", "ready"), ("spring boot", "ready"), ("postgresql", "connected"), ("devconnect", "connecting developers")]
    for k, v in L: t.out([("[info] ", DIM), (k.ljust(12, "."), IVORY), (" ", IVORY), (v, MINT if v != "connecting developers" else CHAMP)], .5)
    def net(D, y0, t0, s):
        cx, cy = 820, y0 - 150; nodes = [(cx, cy, 11), (cx - 90, cy - 40, 7), (cx + 80, cy - 50, 8), (cx + 70, cy + 52, 7), (cx - 70, cy + 56, 8), (cx, cy - 86, 5), (cx - 120, cy + 6, 5), (cx + 118, cy + 4, 5)]
        E = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 5), (2, 5), (1, 6), (4, 6), (2, 7), (3, 7)]; o = ""
        for (i, j) in E: o += f'<path d="M{nodes[i][0]},{nodes[i][1]}L{nodes[j][0]},{nodes[j][1]}" stroke="{CHAMP}" stroke-width="1.2" opacity=".6"/>'
        for m, (i, j) in enumerate(E[:7]): o += f'<circle r="2.8" fill="{IVORY}"><animateMotion path="M{nodes[i][0]},{nodes[i][1]}L{nodes[j][0]},{nodes[j][1]}" dur="{2+m*.35:.1f}s" begin="{m*.5}s" repeatCount="indefinite"/></circle>'
        for m, (nx, ny, r_) in enumerate(nodes):
            o += f'<circle cx="{nx}" cy="{ny}" r="{r_}" fill="{OBS}" stroke="{CHAMP}" stroke-width="2"/>'
            if m in (0, 2, 4): o += f'<circle cx="{nx}" cy="{ny}" r="{r_}" fill="none" stroke="{CHAMP}"><animate attributeName="r" values="{r_};{r_+20}" dur="2.8s" begin="{m*.4}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="2.8s" begin="{m*.4}s" repeatCount="indefinite"/></circle>'
        return f'<g opacity="0">{o}{vis(D, t0 - 1.5)}</g>'
    t.custom(net, rows=1); t.out([("developers connected: ", IVORY), ("a growing graph", CHAMP)], .3); t.prompt_only()
    t.finish(f"{OUT}/devconnect.svg", "DevConnect — terminal", "DevConnect: a developer networking platform built while exploring Java, Spring Boot and PostgreSQL. An illustrative terminal shows the stack starting up beside an animated network of developers connecting.")

def railways():
    t = Term(title="vyom@archive: ~/projects/indian-railways-ai", hold=9)
    _readme(t, "Indian Railways AI", ["An exploration into intelligent train tracking,", "inspired by flight tracking platforms."])
    t.blank(); t.cmd("./track --inspired-by flights", .3); t.out([("(illustrative output)", DIM)], .3)
    t.out([("scanning the network ", IVORY), ("....................", OBS4)], .4)
    def track(D, y0, t0, s):
        y = y0 + 34; o = f'<path d="M34,{y}H{s.w-34}" stroke="{IVORY}" stroke-width="3"/><path d="M34,{y}H{s.w-34}" stroke="{OBS}" stroke-width="1.2" stroke-dasharray="2 6"/>'
        for x in range(34, s.w - 34, 22): o += f'<path d="M{x},{y-7}V{y+7}" stroke="{OBS4}" stroke-width="2"/>'
        for x in (34, 330, 640, s.w - 34): o += f'<rect x="{x-6}" y="{y-6}" width="12" height="12" rx="3" fill="{CHAMP}" stroke="{OBS}" stroke-width="2"/>'
        for m in range(6, 0, -1): o += f'<circle cy="{y}" r="{5-m*.5:.1f}" fill="{EMBER}" opacity="{.6-m*.09:.2f}"><animate attributeName="cx" values="34;{s.w-34}" dur="10s" begin="{-m*.14:.2f}s" repeatCount="indefinite"/></circle>'
        o += (f'<g><animateTransform attributeName="transform" type="translate" values="34 0;{s.w-34} 0" dur="10s" repeatCount="indefinite"/><circle cy="{y}" r="8" fill="none" stroke="{EMBER}"><animate attributeName="r" values="7;26" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="1.8s" repeatCount="indefinite"/></circle>'
              f'<rect x="-9" y="{y-8}" width="18" height="16" rx="4" fill="{EMBER}" stroke="{IVORY}" stroke-width="2"/><path d="M0,{y-12}V{y-40}" stroke="{IVORY}" stroke-width="1"/>'
              f'<rect x="-4" y="{y-78}" width="126" height="40" rx="6" fill="{OBS3}" stroke="{CHAMP}" stroke-opacity=".7"/>' + T("TRAIN", MONO_M, 10, 6, y - 60, DIM, 1.2) + f'<rect x="56" y="{y-68}" width="52" height="8" fill="{IVORY}" opacity=".3"/>' + T("ETA", MONO_M, 10, 6, y - 46, DIM, 1.2) + f'<rect x="56" y="{y-54}" width="36" height="8" fill="{EMBER}"/></g>')
        return f'<g opacity="0">{o}{vis(D, t0)}</g>'
    t.custom(track, rows=4); t.wait(2.5)
    t.out([("status", MINT), (": ", DIM), ("exploration", IVORY)], .3); t.prompt_only()
    t.finish(f"{OUT}/railways.svg", "Indian Railways AI — terminal", "Indian Railways AI: an exploration into intelligent train tracking, inspired by flight tracking platforms. An illustrative terminal shows a train moving along a track with a data tag, like a flight tracker.")

def stack():
    t = Term(title="vyom@archive: ~/stack", hold=9)
    t.cmd("./stack --install", .3)
    G = [("languages", MINT, ["Java", "JavaScript", "Python", "HTML", "CSS"]), ("frameworks", CHAMP, ["React", "Spring Boot", "Node.js", "Express", "GSAP"]), ("data & tools", EMBER, ["MongoDB", "PostgreSQL", "MySQL", "Git", "GitHub"])]
    def grid(D, y0, t0, s):
        o = ""
        for c, (nm, col, items) in enumerate(G):
            x = s.x0 + c * 312
            o += f'<g opacity="0">{T("# " + nm, MONO_B, s.size, x, y0, col)}{vis(D, t0 + c * .3)}</g>'
            for r, it in enumerate(items):
                y = y0 + (r + 1) * 31; ta = t0 + .5 + c * .35 + r * .45
                o += f'<g opacity="0">{icon(it, x + 9, y - 5, 18, IVORY)}{T(it, MONO, s.size, x + 28, y, IVORY)}'
                o += f'<rect x="{x+150}" y="{y-9}" width="70" height="6" rx="3" fill="{OBS3}"/><rect x="{x+150}" y="{y-9}" width="0" height="6" rx="3" fill="{col}"><animate attributeName="width" values="0;0;70;70" keyTimes="0;{ta/D:.4f};{(ta+.55)/D:.4f};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect>'
                o += f'{vis(D, ta - .05)}</g><g opacity="0">{T("ok", MONO_B, s.size, x + 234, y, MINT)}{vis(D, ta + .55)}</g>'
        return o
    t.custom(grid, rows=9); t.wait(7.5)
    t.out([("15 tools installed.", MINT, 1), (" ready to build.", IVORY)], .3); t.prompt_only()
    t.finish(f"{OUT}/stack.svg", "Stack — terminal", "Tools Vyom works with: Java, JavaScript, Python, HTML, CSS; React, Spring Boot, Node.js, Express, GSAP; MongoDB, PostgreSQL, MySQL, Git and GitHub.")

def exit_():
    t = Term(title="vyom@archive: ~", hold=10)
    t.cmd('echo "thanks for visiting"', .3); t.out("thanks for visiting", .4)
    t.cmd('git commit -m "see you in the next one"', .3)
    t.out([("[main ", DIM), ("a1b2c3d", CHAMP), ("] ", DIM), ("see you in the next one", IVORY)], .3)
    t.blank(); t.cmd("exit", .5)
    t.out([("logout", DIM)], .3); t.out([("Connection to archive closed.", DIM)], 1.6); t.crt_off()
    t.finish(f"{OUT}/exit.svg", "Exit — terminal", "Thanks for visiting. See you in the next commit. Connection to archive closed.")


def secret():
    t = Term(title="vyom@archive: ~/.secrets", hold=10)
    t.cmd("ls -a ~", .3)
    t.out([(".  ..  ", DIM), (".bashrc  ", IVORY), (".secrets", EMBER, 1), ("  projects  stack", IVORY)], .5)
    t.blank(); t.cmd("cat .secrets/README", .3)
    t.out("You found the hidden session. Nice.", .3)
    t.out([("There is no flag to capture. ", DIM), ("Just a small thank-you for reading this far.", IVORY)], .5)
    t.blank(); t.cmd("sudo make me a sandwich", .5)
    t.out([("vyom is not in the sudoers file. This incident will be reported.", EMBER)], .6)
    t.blank(); t.cmd("fortune", .3)
    for ln in wrap('"There are only two hard things in computer science: cache invalidation, naming things, and off-by-one errors."', MONO, 14, 96 * t.adv): t.out([(ln, CHAMP)], .25)
    t.blank(); t.cmd('cowsay "ship it!"', .3)
    for ln in [" __________", "< ship it! >", " ----------"]: t.out([(ln, CHAMP)], .12)
    for ln in ['        \\   ^__^', '         \\  (oo)\\_______', '            (__)\\       )\\/\\', '                ||----w |', '                ||     ||']: t.out([(ln, IVORY)], .12)
    t.prompt_only()
    t.finish(f"{OUT}/secret.svg", "Hidden session — terminal", "A hidden easter-egg terminal: ls -a reveals a .secrets folder; sudo make me a sandwich is refused; a programming fortune and a cow saying ship it.")

def buttons():
    for name, text, col, url in [("btn-github", "open github", MINT, ""), ("btn-linkedin", "open linkedin", CHAMP, "")]:
        W, H = 270, 58
        b = (f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="{OBS}" stroke="{col}" stroke-width="1.6"/>' + T("$ ", MONO_B, 15, 22, 36, DIM) + T(text, MONO_M, 15, 40, 36, col)
             + f'<rect x="{40+text_width(text, MONO_M, 15)+6:.0f}" y="21" width="9" height="17" fill="{col}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>')
        write(f"{OUT}/{name}.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{text}</title><desc>{text}</desc>{b}</svg>')

if __name__ == "__main__":
    about(); secret(); aarogya(); attendx(); devconnect(); railways(); stack(); exit_(); buttons()
