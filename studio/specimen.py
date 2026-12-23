"""THE BLOOM — a one-of-a-kind phyllotaxis bloom, regrown on every run of the workflow.
Every dot is one of the last 30 REAL days of public contributions (coloured by that day's level; grey = dormant)."""
import os, math, json, random, datetime as dt
from kit import *
from term import *
OUT = os.path.join(HERE, "..", "assets", "bloom")
LEVELS = [DIM, "#23524B", MINT, CHAMP, EMBER]

def build(days):
    os.makedirs(OUT, exist_ok=True)
    dp = os.path.join(OUT, "data.json")
    n = (json.load(open(dp))["count"] if os.path.exists(dp) else 0) + 1
    rnd = random.Random(os.urandom(8))
    last = days[-30:]; active = sum(1 for d in last if d[2] > 0); commits = sum(d[2] for d in last); top = max(d[1] for d in last)
    now = dt.datetime.now(dt.timezone.utc)
    genus = ["Vacua", "Viridia", "Viridia", "Auricula", "Cinnabaris"][top]
    epithet = rnd.choice(["noctis", "caeli", "stratum", "lucens", "cinerea", "vyomii", "aurea"])
    ang = 137.508 + rnd.choice([-1, 1]) * rnd.uniform(.04, .3); N = rnd.randint(330, 440); R = 158; c = R / math.sqrt(N)
    cx, cy = 790, 262; bands = 9; groups = [[] for _ in range(bands)]
    for i in range(1, N + 1):
        r = c * math.sqrt(i); th = math.radians(i * ang); x, y = r * math.cos(th), r * math.sin(th)
        d = last[i % 30]; act = d[2] > 0; s_ = 1 + 2.4 * (i / N) + (1.3 if act else 0)
        groups[i * bands // (N + 1)].append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s_:.1f}" fill="{LEVELS[d[1]] if act else DIM}" opacity="{1 if act else .45}"/>')
    t = Term(title="vyom@archive: ~/bloom", hold=9, min_h=480)
    t.cmd("./bloom --grow --window 30d", .4)
    rows = [("specimen", f"No. {n:04d}", CHAMP), ("name", f"{genus} {epithet}", CHAMP), ("collected", now.strftime("%Y-%m-%d %H:%M UTC"), IVORY), ("habitat", "public contribution calendar", IVORY),
            ("window", "last 30 days", IVORY), ("active days", f"{active} of 30", MINT), ("commits", str(commits), MINT), ("spiral drift", f"{ang:.2f} deg", IVORY), ("seeds", str(N), IVORY)]
    for k, v, col in rows: t.out([(k.ljust(14), DIM), (v, col, 1 if k in ("specimen",) else 0)], .22)
    t.blank(); t.out([("every dot is a real day  ", DIM), ("grey = dormant", DIM)], .2)
    def legend(D, y0, t0, s): return "".join(f'<circle cx="{s.x0+8+j*20}" cy="{y0-4}" r="5.5" fill="{col}"/>' for j, col in enumerate(LEVELS))
    t.custom(legend, rows=1); t.out([("regrown every two hours", EMBER)], .2); t.prompt_only()
    def bloom(D, y0, t0, s):
        o = f'<g opacity="0">'
        for rr in (R + 22, R * .66, R * .33): o += f'<circle cx="{cx}" cy="{cy}" r="{rr:.0f}" fill="none" stroke="{CHAMP}" stroke-width=".8" opacity=".3" stroke-dasharray="2 7"/>'
        o += f'<g transform="translate({cx},{cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="420s" repeatCount="indefinite"/>'
        for k, g in enumerate(groups): o += f'<g><animateTransform attributeName="transform" type="scale" values="1;1.045;1" dur="6s" begin="{k*.45:.2f}s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .6 1;.4 0 .6 1" keyTimes="0;.5;1"/>' + "".join(g) + '</g>'
        return o + f'</g></g>{vis(D, 1.2)}</g>'
    t.custom(bloom, rows=0, t=1.2)
    t.finish(f"{OUT}/bloom.svg", f"Bloom No. {n:04d} — terminal", f"A generative bloom grown from my last 30 days of public contributions: {active} active days, {commits} commits. Specimen number {n}, {genus} {epithet}, collected {now.strftime('%Y-%m-%d %H:%M UTC')}.")
    json.dump({"count": n, "generated": now.isoformat(timespec="minutes")}, open(dp, "w"))
