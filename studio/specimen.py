"""THE SPECIMEN — a one-of-a-kind phyllotaxis bloom, regrown on every run of the workflow.
Every dot is one of the last 30 REAL days of public contributions (coloured by that day's level; dark = dormant).
The geometry (golden-angle drift, dot count) is randomised per run, so no two specimens are alike."""
import os, math, json, random, datetime as dt
from kit import *
OUT = os.path.join(HERE, "..", "assets", "specimen")
LEVELS = [BONE_DIM, "#3F8070", VERDIGRIS, BRASS, CINNABAR]

def build(days):
    os.makedirs(OUT, exist_ok=True)
    dp = os.path.join(OUT, "data.json")
    n = (json.load(open(dp))["count"] if os.path.exists(dp) else 0) + 1
    rnd = random.Random(os.urandom(8))
    last = days[-30:]; active = sum(1 for d in last if d[2] > 0); commits = sum(d[2] for d in last); top = max(d[1] for d in last)
    now = dt.datetime.now(dt.timezone.utc)
    genus = ["Vacua", "Viridia", "Viridia", "Auricula", "Cinnabaris"][top]
    epithet = rnd.choice(["noctis", "archivi", "stratum", "lucens", "cinerea", "vyomii", "oblita"])
    ang = 137.508 + rnd.uniform(-1.6, 1.6); N = rnd.randint(330, 450); R = 232; c = R / math.sqrt(N)
    cx, cy = 655, 290; W, H = 1000, 580
    bands = 9; groups = [[] for _ in range(bands)]
    for i in range(1, N + 1):
        r = c * math.sqrt(i); th = math.radians(i * ang)
        x, y = r * math.cos(th), r * math.sin(th)
        d = last[i % 30]; lvl = d[1]; act = d[2] > 0
        s = 1.1 + 3.0 * (i / N) + (1.6 if act else 0)
        col = LEVELS[lvl] if act else BONE_DIM
        groups[i * bands // (N + 1)].append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s:.1f}" fill="{col}" opacity="{1 if act else .5}"/>')
    b = ""
    for rr in (R + 28, R + 8, R * .66, R * .33):
        b += f'<circle cx="{cx}" cy="{cy}" r="{rr:.0f}" fill="none" stroke="{BONE_DIM}" stroke-width=".8" opacity=".25" stroke-dasharray="2 7"/>'
    b += f'<path d="M{cx-R-40},{cy}H{cx+R+40}M{cx},{cy-R-40}V{cy+R+40}" stroke="{BONE_DIM}" stroke-width=".7" opacity=".3"/>'
    b += f'<g transform="translate({cx},{cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="420s" repeatCount="indefinite"/>'
    for k, g in enumerate(groups):
        b += (f'<g><animateTransform attributeName="transform" type="scale" values="1;1.045;1" dur="6s" begin="{k*.45:.2f}s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .6 1;.4 0 .6 1" keyTimes="0;.5;1"/>'
              + "".join(g) + '</g>')
    b += '</g></g>'
    # three bright motes travelling outwards along the bloom
    for k in range(3):
        b += (f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="{BONE}"><animate attributeName="cx" values="{cx};{cx+R*math.cos(k*2.1):.0f}" dur="{7+k*2}s" begin="{k*1.3}s" repeatCount="indefinite"/>'
              f'<animate attributeName="cy" values="{cy};{cy+R*math.sin(k*2.1):.0f}" dur="{7+k*2}s" begin="{k*1.3}s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="{7+k*2}s" begin="{k*1.3}s" repeatCount="indefinite"/></circle>')
    # text column
    b += label("§ 04 — living plate", 56, 56, CINNABAR)
    b += T(f"No. {n:04d}", ANTON, 104, 52, 170, BONE, 3)
    b += T(f"{genus} {epithet}", SERIF_I, 34, 56, 234, BRASS) + label("catalogued in the forbidden archive", 58, 262, BONE_DIM, 9.5)
    rows = [("collected", now.strftime("%Y-%m-%d  %H:%M UTC")), ("habitat", "public contribution calendar"), ("growth window", "last 30 days"),
            ("active days", f"{active} of 30"), ("commits in window", str(commits)), ("spiral drift", f"{ang:.2f} deg"), ("seeds", str(N))]
    for j, (k_, v) in enumerate(rows):
        y = 318 + j * 30
        b += f'<path d="M56,{y-20}H400" stroke="{BONE_DIM}" stroke-width=".7" opacity=".35"/>' + label(k_, 56, y, BONE_DIM, 9.5) + T(v.upper(), MONO_M, 11.5, 400, y, BONE, 1, "end")
    b += label("every dot is a real day  ·  dark = dormant", 56, H - 56, BONE_DIM, 9.5)
    for j, col in enumerate(LEVELS): b += f'<circle cx="{66+j*18}" cy="{H-34}" r="5" fill="{col}"/>'
    b += label("regrown every two hours", 944, H - 34, CINNABAR, 9.5, "end") + frame_marks(W, H)
    write(f"{OUT}/plate.svg", svg(W, H, b, title=f"Specimen No. {n:04d}: {genus} {epithet}",
          desc=f"A generative bloom grown from my last 30 days of public contributions: {active} active days, {commits} commits. Specimen number {n}, collected {now.strftime('%Y-%m-%d %H:%M UTC')}."))
    json.dump({"count": n, "generated": now.isoformat(timespec="minutes")}, open(dp, "w"))

if __name__ == "__main__":
    import stats; build(stats.contributions())
