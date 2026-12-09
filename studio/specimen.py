"""THE SPECIMEN — a one-of-a-kind phyllotaxis bloom, regrown on every run of the workflow.
Every dot is one of the last 30 REAL days of public contributions (coloured by that day's level; dark = dormant)."""
import os, math, json, random, datetime as dt
from kit import *
from mascot import stop_header
OUT = os.path.join(HERE, "..", "assets", "specimen")
LEVELS = [MUTE_D, "#1F6B5A", JADE2, CHAMP, CORAL]

def build(days):
    os.makedirs(OUT, exist_ok=True)
    dp = os.path.join(OUT, "data.json")
    n = (json.load(open(dp))["count"] if os.path.exists(dp) else 0) + 1
    rnd = random.Random(os.urandom(8))
    last = days[-30:]; active = sum(1 for d in last if d[2] > 0); commits = sum(d[2] for d in last); top = max(d[1] for d in last)
    now = dt.datetime.now(dt.timezone.utc)
    genus = ["Vacua", "Viridia", "Viridia", "Auricula", "Cinnabaris"][top]
    epithet = rnd.choice(["noctis", "caeli", "stratum", "lucens", "cinerea", "vyomii", "aurea"])
    ang = 137.508 + rnd.choice([-1, 1]) * rnd.uniform(.25, 1.2); N = rnd.randint(330, 450); R = 232; c = R / math.sqrt(N)
    cx, cy = 662, 290; W, H = 1000, 580
    bands = 9; groups = [[] for _ in range(bands)]
    for i in range(1, N + 1):
        r = c * math.sqrt(i); th = math.radians(i * ang); x, y = r * math.cos(th), r * math.sin(th)
        d = last[i % 30]; act = d[2] > 0; s = 1.1 + 3.0 * (i / N) + (1.6 if act else 0)
        groups[i * bands // (N + 1)].append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s:.1f}" fill="{LEVELS[d[1]] if act else MUTE_D}" opacity="{1 if act else .45}"/>')
    defs = f'<linearGradient id="bgp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{INK}"/><stop offset="1" stop-color="#1D2A4A"/></linearGradient>'
    b = f'<rect width="{W}" height="{H}" fill="url(#bgp)"/>' + stars(50, W, H, 33)
    for rr in (R + 30, R + 8, R * .66, R * .33): b += f'<circle cx="{cx}" cy="{cy}" r="{rr:.0f}" fill="none" stroke="{CHAMP}" stroke-width=".8" opacity=".25" stroke-dasharray="2 7"/>'
    b += f'<g transform="translate({cx},{cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="420s" repeatCount="indefinite"/>'
    for k, g in enumerate(groups):
        b += (f'<g><animateTransform attributeName="transform" type="scale" values="1;1.045;1" dur="6s" begin="{k*.45:.2f}s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .6 1;.4 0 .6 1" keyTimes="0;.5;1"/>' + "".join(g) + '</g>')
    b += '</g></g>'
    b += label("a living plate", 56, 62, CORAL, 11.5) + T(f"No. {n:04d}", SERIF, 92, 52, 168, IVORY)
    b += T(f"{genus} {epithet}", SERIF_I, 32, 56, 222, CHAMP)
    rows = [("collected", now.strftime("%Y-%m-%d  %H:%M UTC")), ("habitat", "public contribution calendar"), ("growth window", "last 30 days"),
            ("active days", f"{active} of 30"), ("commits in window", str(commits)), ("spiral drift", f"{ang:.2f} deg"), ("seeds", str(N))]
    for j, (k_, v) in enumerate(rows):
        y = 292 + j * 31
        b += f'<path d="M56,{y-21}H404" stroke="{INK3}" stroke-width="1.2"/>' + label(k_, 56, y, MUTE_D, 9.5) + T(v, SANS_M, 12, 404, y, IVORY, .2, "end")
    b += label("every dot is a real day  ·  grey = dormant", 56, H - 58, MUTE_D, 9.5)
    for j, col in enumerate(LEVELS): b += f'<circle cx="{66+j*18}" cy="{H-34}" r="5" fill="{col}"/>'
    b += label("regrown every two hours", 944, H - 34, CORAL, 9.5, "end")
    write(f"{OUT}/plate.svg", svg(W, H, b, defs, fill=INK, title=f"Specimen No. {n:04d}: {genus} {epithet}",
          desc=f"A generative bloom grown from my last 30 days of public contributions: {active} active days, {commits} commits. Specimen number {n}, collected {now.strftime('%Y-%m-%d %H:%M UTC')}."))
    stop_header(f"{OUT}/h5.svg", 5, "The Specimen", "A one-of-a-kind artwork, regrown every couple of hours.", ["Every two hours I grow", "a new specimen from", "Vyom's last 30 days."], "right", "wink")
    json.dump({"count": n, "generated": now.isoformat(timespec="minutes")}, open(dp, "w"))
