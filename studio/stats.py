"""Draws the LEDGER section from LIVE public GitHub data. Nothing is hard-coded or invented.
Run locally or by the scheduled workflow:  python studio/stats.py   (env GH_USER overrides the account)
If GitHub can't be reached the existing SVGs are left untouched and the script exits non-zero."""
import os, re, sys, json, math, html, urllib.request, datetime as dt
from collections import Counter
from kit import *
from mascot import stop_header

USER = os.environ.get("GH_USER", "Vyom-404"); HEADLINE = None
OUT = os.path.join(HERE, "..", "assets", "stats")

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (archive-ledger)"})
    with urllib.request.urlopen(req, timeout=30) as r: return r.read().decode("utf-8", "replace")

# ---------------------------------------------------------------- scrape
def contributions():
    global HEADLINE
    h = get(f"https://github.com/users/{USER}/contributions")
    hm = re.search(r'([\d,]+)\s*contributions?\s*in the last year', h)
    HEADLINE = int(hm.group(1).replace(',', '')) if hm else None
    cells = {m.group(2): (m.group(1), int(m.group(3))) for m in re.finditer(r'data-date="([\d-]+)" id="([^"]+)" data-level="(\d)"', h)}
    tips = {}
    for m in re.finditer(r'for="(contribution-day-component[^"]+)"[^>]*>\s*([^<]*)', h):
        t = m.group(2).strip(); n = re.match(r"(\d+) contribution", t)
        tips[m.group(1)] = int(n.group(1)) if n else 0
    days = sorted((d, lvl, tips.get(i, 0)) for i, (d, lvl) in cells.items())
    if len(days) < 300: raise RuntimeError("contribution calendar not parsed")
    return days

def repos_nonfork():
    langs, count, page = Counter(), 0, 1
    while page < 10:
        h = get(f"https://github.com/{USER}?tab=repositories&page={page}")
        for m in re.finditer(r'<li class="([^"]*)"[^>]*itemprop="owns"(.*?)(?=<li class="[^"]*"[^>]*itemprop="owns"|</ul>)', h, re.S):
            cls, blk = m.group(1), m.group(2)
            if " fork" in " " + cls + " ": continue
            count += 1
            lg = re.search(r'itemprop="programmingLanguage">([^<]+)', blk)
            if lg: langs[lg.group(1)] += 1
        if 'rel="next"' not in h: break
        page += 1
    return langs, count

# ---------------------------------------------------------------- streaks
def streaks(days):
    today = dt.date.today()
    active = {dt.date.fromisoformat(d) for d, _, n in days if n > 0}
    ds = sorted(d for d, _, _ in days); first = dt.date.fromisoformat(ds[0]); last = min(dt.date.fromisoformat(ds[-1]), today)
    longest = run = 0; best_end = None; d = first
    while d <= last:
        run = run + 1 if d in active else 0
        if run > longest: longest, best_end = run, d
        d += dt.timedelta(days=1)
    cur = 0; d = last
    if d not in active: d -= dt.timedelta(days=1)   # GitHub's rule: today may still be empty
    while d in active: cur += 1; d -= dt.timedelta(days=1)
    return cur, longest, len(active), (max(active) if active else None)

# ---------------------------------------------------------------- drawing (card style, new palette)
LEVELS = ["#232E49", "#1F6B5A", "#3FA68E", CHAMP, CORAL]

def draw_heatmap(days, total):
    W, H = 1000, 340
    cell, gap = 14, 3.3; x0, y0 = 56, 126
    first = dt.date.fromisoformat(days[0][0]); offset = (first.weekday() + 1) % 7
    defs = f'<linearGradient id="bgp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{INK}"/><stop offset="1" stop-color="{INK2}"/></linearGradient><linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="{JADE2}" stop-opacity="0"/><stop offset=".5" stop-color="{JADE2}" stop-opacity=".32"/><stop offset="1" stop-color="{JADE2}" stop-opacity="0"/></linearGradient>'
    b = f'<rect width="{W}" height="{H}" fill="url(#bgp)"/>' + label("contribution calendar", 56, 52, CHAMP, 11.5)
    b += T(f"{total:,}", SERIF, 62, 54, 106, IVORY); wnum = text_width(f"{total:,}", SERIF, 62)
    b += T("public contributions in the last year", SERIF_I, 22, 54 + wnum + 16, 104, MUTE_D)
    last_m = None
    for i, (d, lvl, n) in enumerate(days):
        dd = dt.date.fromisoformat(d); idx = i + offset; col, row = idx // 7, idx % 7
        x, y = x0 + col * (cell + gap), y0 + 24 + row * (cell + gap)
        b += f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="3.5" fill="{LEVELS[lvl]}"><title>{n} on {d}</title></rect>'
        if dd.day <= 7 and row == 0 and dd.month != last_m and col < 52:
            b += label(dd.strftime("%b"), x, y0 + 12, MUTE_D, 9.5); last_m = dd.month
    gw = ((len(days) + offset + 6) // 7) * (cell + gap)
    b += f'<rect x="{x0-70}" y="{y0+20}" width="70" height="{7*(cell+gap)+4}" fill="url(#beam)"><animate attributeName="x" values="{x0-70};{x0+gw};{x0+gw}" keyTimes="0;.75;1" dur="9s" repeatCount="indefinite"/></rect>'
    lx = W - 56 - 5 * 20 - 90
    b += label("less", lx, 314, MUTE_D, 9.5)
    for k in range(5): b += f'<rect x="{lx+36+k*20}" y="304" width="14" height="14" rx="3.5" fill="{LEVELS[k]}"/>'
    b += label("more", lx + 36 + 5 * 20 + 6, 314, MUTE_D, 9.5)
    b += label(f"source: github.com/{USER}  ·  refreshed {dt.date.today().isoformat()}", 56, 314, MUTE_D, 9.5, opacity=.85)
    write(f"{OUT}/contributions.svg", svg(W, H, b, defs, fill=INK, title="Contribution calendar", desc=f"{total} public contributions in the last year, drawn as a calendar heatmap."))

def draw_languages(langs, nrepos):
    W, H = 490, 340; cx, cy, R, SW = 126, 196, 76, 30
    b = label("languages", 40, 52, JADE2, 11.5) + T("primary language per repo", SERIF_I, 20, 40, 84, MUTE_D)
    tot = sum(langs.values()); circ = 2 * math.pi * R
    cols = [JADE2, CHAMP, CORAL, IVORY, "#1F6B5A", MUTE_D, "#3A4668"]
    b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK3}" stroke-width="{SW}"/>'
    if tot:
        items = langs.most_common(6); rest = tot - sum(c for _, c in items)
        if rest: items.append(("Other", rest))
        acc = 0
        for i, (nm, c) in enumerate(items):
            ln = circ * c / tot
            b += (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{cols[i]}" stroke-width="{SW}" transform="rotate(-90 {cx} {cy})" stroke-dashoffset="{-acc:.1f}" stroke-dasharray="0 {circ:.1f}">'
                  f'<animate attributeName="stroke-dasharray" from="0 {circ:.1f}" to="{max(ln-2,1):.1f} {circ-max(ln-2,1):.1f}" dur="1.1s" begin="{i*.18:.2f}s" fill="freeze"/></circle>')
            acc += ln
        b += T(str(tot), SERIF, 44, cx, cy + 10, IVORY, 0, "middle") + label("repos", cx, cy + 32, MUTE_D, 9.5, "middle")
        for i, (nm, c) in enumerate(items):
            y = 140 + i * 26
            b += f'<circle cx="262" cy="{y-5}" r="5" fill="{cols[i]}"/>' + T(nm, SANS_M, 13, 276, y, IVORY, .2) + T(f"{100*c/tot:.0f}%", SANS, 12, 450, y, MUTE_D, 0, "end")
    write(f"{OUT}/languages.svg", svg(W, H, b, f'<linearGradient id="bgp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{INK}"/><stop offset="1" stop-color="{INK2}"/></linearGradient>', fill="url(#bgp)", title="Language distribution", desc="Primary language of each public, non-forked repository: " + ", ".join(f"{n} {c}" for n, c in langs.most_common())))

def draw_streak(cur, longest, active, lastday):
    W, H = 490, 340; cx, cy, R = 126, 196, 76
    arc = min(cur / max(longest, 1), 1); circ = 2 * math.pi * R
    b = label("streak", 40, 52, CORAL, 11.5) + T("consecutive days, public", SERIF_I, 20, 40, 84, MUTE_D)
    b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK3}" stroke-width="14"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{CORAL}" stroke-width="14" stroke-linecap="round" transform="rotate(-90 {cx} {cy})" stroke-dasharray="0 {circ:.1f}"><animate attributeName="stroke-dasharray" from="0 {circ:.1f}" to="{circ*arc:.1f} {circ:.1f}" dur="1.5s" fill="freeze"/></circle>'
    b += f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="36s" repeatCount="indefinite"/><circle cx="{cx}" cy="{cy}" r="{R+22}" fill="none" stroke="{CHAMP}" stroke-opacity=".6" stroke-dasharray="1 8"/></g>'
    b += T(str(cur), SERIF, 66, cx, cy + 18, IVORY, 0, "middle") + label("current", cx, cy + 42, MUTE_D, 9.5, "middle")
    for i, (num, lab, col) in enumerate([(longest, "longest streak", CHAMP), (active, "active days", JADE2)]):
        y = 150 + i * 86
        b += T(str(num), SERIF, 48, 262, y + 30, col) + label(lab + " · 12 mo", 262 + text_width(str(num), SERIF, 48) + 14, y + 26, MUTE_D, 9.5)
        b += f'<path d="M262,{y+46}H450" stroke="{INK3}" stroke-width="1.5"/>'
    if lastday: b += label(f"last active {lastday.isoformat()}", 262, 322, MUTE_D, 9.5, opacity=.85)
    write(f"{OUT}/streak.svg", svg(W, H, b, f'<linearGradient id="bgp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{INK}"/><stop offset="1" stop-color="{INK2}"/></linearGradient>', fill="url(#bgp)", title="Contribution streak", desc=f"Current streak {cur} days; longest in the last 12 months {longest} days; {active} active days in the last year."))

def draw_header(total, active, cur):
    lines = [f"{total:,} public commits", "in the last year,", f"on {active} active days!"]
    stop_header(f"{OUT}/h4.svg", 4, "The Numbers", "Live from GitHub's public data, refreshed every couple of hours.", lines, "left", "open",
                desc=f"Vee says: {total} public contributions in the last year, on {active} active days. Current streak {cur} days.")

if __name__ == "__main__":
    try:
        days = contributions(); langs, n = repos_nonfork(); cur, longest, active, lastday = streaks(days)
    except Exception as e:
        print("could not refresh stats:", e, file=sys.stderr); sys.exit(1)
    total = HEADLINE if HEADLINE is not None else sum(x[2] for x in days)
    draw_header(total, active, cur); draw_heatmap(days, total); draw_languages(langs, n); draw_streak(cur, longest, active, lastday)
    import specimen; specimen.build(days)
    json.dump({"user": USER, "generated": dt.date.today().isoformat(), "contributions_last_year": total, "current_streak": cur, "longest_streak_in_window": longest,
               "active_days": active, "languages_by_repo": dict(langs), "public_repos_counted": n}, open(os.path.join(OUT, "data.json"), "w"), indent=1)
    print(json.load(open(os.path.join(OUT, "data.json"))))
