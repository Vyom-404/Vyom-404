import os, math, json
from kit import *
from term import *
OUT = os.path.join(HERE, "..", "assets", "term")
TOOLS = [("lang", "Java", "java"), ("lang", "JavaScript", "javascript"), ("lang", "Python", "python"), ("lang", "C++", "cpp"), ("lang", "HTML", "html"), ("lang", "CSS", "css"),
         ("fw", "React", "react"), ("fw", "Spring Boot", "spring-boot"), ("fw", "Node.js", "node"), ("fw", "Express", "express"), ("fw", "GSAP", "gsap"),
         ("data", "MongoDB", "mongodb"), ("data", "PostgreSQL", "postgresql"), ("data", "MySQL", "mysql"),
         ("ops", "Docker", "docker"), ("ops", "Kubernetes", "kubernetes"), ("ops", "Git", "git"), ("ops", "GitHub", "github")]

# ------------------------------------------------------------------ about: a man page
def about():
    t = Term(tab="about", path="~/about  (man vyom)", hold=9, speed=.05)
    W = 100
    t.cmd("man vyom", .4)
    t.out([("VYOM(1)".ljust(33) + "User Commands".center(34) + "VYOM(1)".rjust(33), DIM)], .15); t.blank()
    sec = lambda n: t.out([(n, CHAMP, 1)], .12)
    ind = "       "
    sec("NAME"); t.out([(ind, DIM), ("vyom", IVORY, 1), (" - student, builder and tinkerer", IVORY)], .2); t.blank()
    sec("SYNOPSIS"); t.out([(ind, DIM), ("vyom", IVORY, 1), (" [", DIM), ("--backend", MINT), ("] [", DIM), ("--full-stack", MINT), ("] [", DIM), ("--ai-ml", MINT), ("] [", DIM), ("--computer-vision", MINT), ("]", DIM)], .2); t.blank()
    sec("DESCRIPTION")
    for ln in wrap("I enjoy exploring how things work, experimenting with new technologies and turning ambitious ideas into working products.", MONO, 14, 88 * t.adv): t.out([(ind, DIM), (ln, IVORY)], .2)
    t.blank(); sec("EDUCATION"); t.out([(ind, DIM), ("Scaler School of Technology", IVORY)], .2); t.blank()
    sec("INTERESTS")
    for it in ["Software Engineering", "Full-stack Development", "Backend Engineering", "Artificial Intelligence and Machine Learning", "Computer Vision"]: t.out([(ind, DIM), ("* ", CHAMP), (it, IVORY)], .13)
    t.blank(); sec("SEE ALSO"); t.out([(ind, DIM), ("projects", MINT), ("(1), ", DIM), ("stack", MINT), ("(1), ", DIM), ("ledger", MINT), ("(1), ", DIM), ("bloom", MINT), ("(1)", DIM)], .3); t.blank()
    t.out([("Vyom Gupta".ljust(33) + "2026".center(34) + "VYOM(1)".rjust(33), DIM)], .3)
    def end(D, y0, t0, s): return f'<g opacity="0"><rect x="{s.x0}" y="{y0-s.size}" width="{6*s.adv}" height="{s.size+5}" fill="{IVORY}"/>{T("(END)", MONO_B, s.size, s.x0 + .5 * s.adv, y0, OBS)}<rect x="{s.x0+7*s.adv}" y="{y0-s.size*.95:.1f}" width="{s.adv*.85:.1f}" height="{s.size*1.15:.1f}" fill="{CHAMP}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>{vis(D, t0)}</g>'
    t.custom(end, rows=1)
    t.finish(f"{OUT}/about.svg", "About Vyom Gupta — man page", "man vyom. NAME: vyom, student, builder and tinkerer. DESCRIPTION: I enjoy exploring how things work, experimenting with new technologies and turning ambitious ideas into working products. EDUCATION: Scaler School of Technology. INTERESTS: software engineering, full-stack development, backend engineering, artificial intelligence and machine learning, computer vision.")

# ------------------------------------------------------------------ projects
def _readme(t, title, desc):
    t.cmd("cat README.md", .3); t.out([("# ", DIM), (title, CHAMP, 1)], .2)
    for w in wrap(desc, MONO, 14, 100 * t.adv): t.out(w, .2)

def chips(tags, col):
    def fn(D, y0, t0, s):
        o = ""; x = s.x0
        for i, tg in enumerate(tags):
            tw = text_width(tg, MONO_M, 11.5, .4) + 24
            o += f'<g opacity="0"><rect x="{x}" y="{y0-16}" width="{tw:.0f}" height="26" rx="13" fill="none" stroke="{col}" stroke-opacity=".85"/>{T(tg, MONO_M, 11.5, x + 12, y0 + 1, IVORY, .4)}{vis(D, t0 + i * .15)}</g>'
            x += tw + 8
        return o
    return fn

def demo_redact(t):
    t.blank(); t.cmd("./aarogya --demo redact", .3); t.out([("(sample data, illustrative output)", DIM)], .3)
    fields = [("name", "A. Sample", "PSN-7F3A"), ("phone", "+00 00000 00000", "PSN-91C2"), ("patient_id", "ID-000000", "PSN-04BE")]
    def demo(D, y0, t0, s):
        o = s._runs([("field", DIM), ("             ", DIM), ("raw", DIM), ("                    ", DIM), ("protected", DIM)], s.x0, y0)
        for i, (f, raw, tok) in enumerate(fields):
            y = y0 + (i + 1) * s.lh; ta = t0 + .4 + i * 1.5; xr = s.x0 + 14 * s.adv; xp = s.x0 + 34 * s.adv
            o += f'<g opacity="0">{T(f, MONO, s.size, s.x0, y, MINT)}{vis(D, ta)}</g><g opacity="0">{T(raw, MONO, s.size, xr, y, IVORY)}{vis(D, ta, ta + 1.2)}</g>'
            bw = len(raw) * s.adv + 8
            o += f'<rect x="{xr-4:.1f}" y="{y-s.size:.1f}" width="0" height="{s.size+6}" fill="{EMBER}" opacity="0"><animate attributeName="width" values="0;0;{bw:.0f};{bw:.0f}" keyTimes="0;{f4((ta+.5)/D)};{f4((ta+.9)/D)};1" dur="{D:.2f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1" keyTimes="0;{f4((ta+.5)/D)};1" calcMode="discrete" dur="{D:.2f}s" repeatCount="indefinite"/></rect>'
            o += f'<g opacity="0">{T("-> ", MONO, s.size, xp - 3 * s.adv, y, DIM)}{T(tok, MONO_M, s.size, xp, y, MINT)}{vis(D, ta + 1.7)}</g>'
        return o
    t.custom(demo, rows=4); t.wait(5.2)
    t.out([("[  ", DIM), ("OK", MINT, 1), ("  ] ", DIM), ("direct identifiers replaced with pseudonyms", IVORY)], .3)

def demo_verify(t):
    t.blank(); t.cmd("./attendx --verify", .3); t.out([("(illustrative output)", DIM)], .3)
    steps = ["college authentication", "wi-fi verification", "geofence check", "face-based identity verification"]
    def run(D, y0, t0, s):
        o = ""
        for i, nm in enumerate(steps):
            y = y0 + i * s.lh; ta = t0 + .3 + i * 1.3
            o += f'<g opacity="0">{s._runs([(f"[{i+1}/4] ", DIM), (nm + " ", IVORY), ("." * max(2, 46 - len(f"[{i+1}/4] {nm} ")), OBS4)], s.x0, y)}{vis(D, ta)}</g>'
            ox = s.x0 + 52 * s.adv
            if i == 3:
                o += f'<rect x="{ox:.0f}" y="{y-9}" width="120" height="8" rx="4" fill="{OBS3}" opacity="0">{vis(D, ta)}</rect><rect x="{ox:.0f}" y="{y-9}" width="0" height="8" rx="4" fill="{MINT}"><animate attributeName="width" values="0;0;120;120" keyTimes="0;{f4(ta/D)};{f4((ta+.9)/D)};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect>'; ox += 132
            o += f'<g opacity="0">{T("OK", MONO_B, s.size, ox, y, MINT)}{vis(D, ta + (1.0 if i == 3 else .6))}</g>'
        cx, cy, R = 820, y0 - 40, 78
        o += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{EMBER}" stroke-opacity=".7"/><circle cx="{cx}" cy="{cy}" r="{R*.55:.0f}" fill="none" stroke="{EMBER}" stroke-opacity=".4" stroke-dasharray="3 5"/><path d="M{cx-R},{cy}H{cx+R}M{cx},{cy-R}V{cy+R}" stroke="{OBS4}"/>'
        o += f'<g transform="translate({cx},{cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="4s" repeatCount="indefinite"/><path d="M0,0L{R},0A{R},{R} 0 0 0 {R*math.cos(math.radians(-45)):.1f},{R*math.sin(math.radians(-45)):.1f}Z" fill="{EMBER}" opacity=".35" transform="rotate(45)"/><path d="M0,0H{R}" stroke="{EMBER}" stroke-width="2"/></g></g>'
        for a_, r_ in [(30, .6), (150, .75), (250, .4)]:
            px, py = cx + R * r_ * math.cos(math.radians(a_)), cy + R * r_ * math.sin(math.radians(a_))
            o += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="3.5" fill="{IVORY}"><animate attributeName="opacity" values="1;.1;.1" keyTimes="0;.45;1" dur="4s" begin="{a_/360*4:.1f}s" repeatCount="indefinite"/></circle>'
        return o + T("inside geofence", MONO, 11, cx, cy + R + 22, DIM, 1, "middle")
    t.custom(run, rows=5); t.wait(6.3); t.out([("status", MINT), (": ", DIM), ("verified", IVORY)], .3)

def demo_track(t):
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
    t.custom(track, rows=4); t.wait(2.5); t.out([("status", MINT), (": ", DIM), ("exploration", IVORY)], .3)

DEMOS = {"redact": demo_redact, "verify": demo_verify, "track": demo_track}
ACCENT = [MINT, EMBER, CHAMP, IVORY]

def project(p, idx=0):
    t = Term(tab="projects", path=f"~/projects/{p['slug']}", hold=9)
    _readme(t, p["name"], p["description"])
    demo = DEMOS.get(p.get("demo"))
    if demo: demo(t)
    else:
        t.blank(); t.cmd("cat project.json", .35)
        J = lambda s_, c=IVORY: (s_, c)
        t.out([J("{", DIM)], .12); t.out([J("  ", DIM), J('"name"', MINT), J(": ", DIM), J(f'"{p["name"]}"', CHAMP), J(",", DIM)], .12)
        if p.get("status"): t.out([J("  ", DIM), J('"status"', MINT), J(": ", DIM), J(f'"{p["status"]}"', CHAMP), J(",", DIM)], .12)
        if p.get("repo"): t.out([J("  ", DIM), J('"repo"', MINT), J(": ", DIM), J(f'"{p["repo"]}"', CHAMP), J(",", DIM)], .12)
        t.out([J("  ", DIM), J('"tags"', MINT), J(": [", DIM), *[x for i, tg in enumerate(p.get("tags", [])) for x in ([J(f'"{tg}"', CHAMP)] + ([J(", ", DIM)] if i < len(p["tags"]) - 1 else []))], J("]", DIM)], .12)
        t.out([J("}", DIM)], .3)
    if p.get("tags"): t.blank(); t.custom(chips(p["tags"], ACCENT[idx % 4]), rows=1)
    t.prompt_only()
    t.finish(f"{OUT}/proj-{p['slug']}.svg", f"{p['name']} — terminal", f"{p['name']}: {p['description']}" + (" An illustrative terminal demo is shown." if demo else ""))

# ------------------------------------------------------------------ stack: kubectl get pods
def stack():
    t = Term(tab="stack", path="~/stack  (kubectl)", hold=9, speed=.04)
    t.cmd("kubectl get pods -n stack", .4)
    t.out([("NAME".ljust(30), DIM), ("READY".ljust(9), DIM), ("STATUS".ljust(20), DIM), ("RESTARTS", DIM)], .2)
    NS = {"lang": MINT, "fw": CHAMP, "data": EMBER, "ops": IVORY}
    def table(D, y0, t0, s):
        o = ""
        for i, (ns, nm, slug) in enumerate(TOOLS):
            y = y0 + i * s.lh; ta = t0 + .2 + i * .2; xn = s.x0 + 26; xr = s.x0 + 30 * s.adv + 26; xs = xr + 9 * s.adv; xs2 = xs + 20 * s.adv
            o += f'<g opacity="0">{icon(nm, s.x0 + 9, y - 5, 17, NS[ns])}{s._runs([(ns + "/", NS[ns]), (slug, IVORY)], xn, y)}{vis(D, ta - .1)}</g>'
            o += f'<g opacity="0">{T("0/1", MONO, s.size, xr, y, DIM)}{vis(D, ta, ta + 1.0)}</g><g opacity="0">{T("1/1", MONO_M, s.size, xr, y, MINT)}{vis(D, ta + 1.0)}</g>'
            o += f'<g opacity="0">{T("Pending", MONO, s.size, xs, y, EMBER)}{vis(D, ta, ta + .5)}</g><g opacity="0">{T("ContainerCreating", MONO, s.size, xs, y, CHAMP)}{vis(D, ta + .5, ta + 1.0)}</g><g opacity="0">{T("Running", MONO_M, s.size, xs, y, MINT)}{vis(D, ta + 1.0)}</g>'
            o += f'<g opacity="0">{T("0", MONO, s.size, xs2, y, DIM)}{vis(D, ta)}</g>'
        return o
    t.custom(table, rows=len(TOOLS)); t.wait(len(TOOLS) * .2 + 1.6)
    t.out([(f"{len(TOOLS)}/{len(TOOLS)} pods running", MINT, 1), ("  -  ready to build.", IVORY)], .3); t.prompt_only()
    t.finish(f"{OUT}/stack.svg", "Stack — kubectl get pods", "Tools Vyom works with, shown as a Kubernetes pod list: " + ", ".join(n for _, n, _ in TOOLS) + ".")

# ------------------------------------------------------------------ hidden + exit
def secret():
    t = Term(tab=None, path="~/.secrets", hold=10)
    t.cmd("ls -a ~", .3); t.out([(".  ..  ", DIM), (".bashrc  ", IVORY), (".secrets", EMBER, 1), ("  projects  stack", IVORY)], .5)
    t.blank(); t.cmd("cat .secrets/README", .3); t.out("You found the hidden session. Nice.", .3)
    t.out([("There is no flag to capture. ", DIM), ("Just a small thank-you for reading this far.", IVORY)], .5)
    t.blank(); t.cmd("sudo make me a sandwich", .5); t.out([("vyom is not in the sudoers file. This incident will be reported.", EMBER)], .6)
    t.blank(); t.cmd("rm -rf /", .5); t.out([("rm: it is dangerous to operate recursively on '/'", EMBER)], .3); t.out([("nice try.", DIM)], .5)
    t.blank(); t.cmd("fortune", .3)
    for ln in wrap('"There are only two hard things in computer science: cache invalidation, naming things, and off-by-one errors."', MONO, 14, 96 * t.adv): t.out([(ln, CHAMP)], .25)
    t.blank(); t.cmd('cowsay "ship it!"', .3)
    for ln in [" __________", "< ship it! >", " ----------"]: t.out([(ln, CHAMP)], .12)
    BS = chr(92)
    for ln in ["        " + BS + "   ^__^", "         " + BS + "  (oo)" + BS + "_______", "            (__)" + BS + "       )" + BS + "/" + BS, "                ||----w |", "                ||     ||"]: t.out([(ln, IVORY)], .12)
    t.prompt_only()
    t.finish(f"{OUT}/secret.svg", "Hidden session — terminal", "A hidden easter-egg terminal: ls -a reveals a .secrets folder; sudo make me a sandwich and rm -rf / are refused; a programming fortune and a cow saying ship it.")

def exit_():
    t = Term(tab=None, path="~", hold=10)
    t.cmd('echo "thanks for visiting"', .3); t.out("thanks for visiting", .4)
    t.cmd('git commit -m "see you in the next one"', .3); t.out([("[main ", DIM), ("a1b2c3d", CHAMP), ("] ", DIM), ("see you in the next one", IVORY)], .3)
    t.blank(); t.cmd("exit", .5); t.out([("logout", DIM)], .3); t.out([("Connection to archive closed.", DIM)], 1.6); t.crt_off()
    t.finish(f"{OUT}/exit.svg", "Exit — terminal", "Thanks for visiting. See you in the next commit. Connection to archive closed.")

def buttons():
    for name, text, col in [("btn-github", "open github", MINT), ("btn-linkedin", "open linkedin", CHAMP)]:
        W, H = 270, 58
        b = (f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="{OBS}" stroke="{col}" stroke-width="1.6"/>' + T("$ ", MONO_B, 15, 22, 36, DIM) + T(text, MONO_M, 15, 40, 36, col)
             + f'<rect x="{40+text_width(text, MONO_M, 15)+6:.0f}" y="21" width="9" height="17" fill="{col}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>')
        write(f"{OUT}/{name}.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{text}</title><desc>{text}</desc>{b}</svg>')
