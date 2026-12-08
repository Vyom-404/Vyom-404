"""Draws the LEDGER section from LIVE public GitHub data. Nothing is hard-coded or invented.
Run locally or by the scheduled workflow:  python studio/stats.py   (env GH_USER overrides the account)
If GitHub can't be reached the existing SVGs are left untouched and the script exits non-zero."""
import os, re, sys, json, math, html, urllib.request, datetime as dt
from collections import Counter
from kit import *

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

# ---------------------------------------------------------------- drawing
LEVELS = [BASALT3, "#2F5A4E", VERDIGRIS, BRASS, CINNABAR]

def draw_heatmap(days, total):
    W, H = 1000, 330
    cell, gap = 14, 3.3; x0, y0 = 56, 118
    first = dt.date.fromisoformat(days[0][0]); offset = (first.weekday() + 1) % 7  # Sunday-first columns
    b = label("contribution strata", 56, 38, BRASS)
    b += T(f"{total:,}", ANTON, 66, 54, 104, BONE, 1) 
    wnum = text_width(f"{total:,}", ANTON, 66, 1)
    b += T("public contributions in the last year", SERIF_I, 22, 54 + wnum + 14, 102, BONE_DIM)
    last_m = None
    for i, (d, lvl, n) in enumerate(days):
        dd = dt.date.fromisoformat(d); idx = i + offset; col, row = idx // 7, idx % 7
        x, y = x0 + col * (cell + gap), y0 + 28 + row * (cell + gap)
        b += f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" fill="{LEVELS[lvl]}"{"" if lvl else " opacity=\".9\""}><title>{n} on {d}</title></rect>'
        if dd.day <= 7 and row == 0 and dd.month != last_m and col < 52:
            b += label(dd.strftime("%b"), x, y0 + 16, BONE_DIM, 9.5); last_m = dd.month
    cols = (len(days) + offset + 6) // 7
    gw = cols * (cell + gap)
    # a band of light sweeps over the strata
    defs = f'<linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="{BONE}" stop-opacity="0"/><stop offset=".5" stop-color="{BONE}" stop-opacity=".22"/><stop offset="1" stop-color="{BONE}" stop-opacity="0"/></linearGradient>'
    b += f'<rect x="{x0-60}" y="{y0+24}" width="60" height="{7*(cell+gap)+4}" fill="url(#beam)"><animate attributeName="x" values="{x0-60};{x0+gw};{x0+gw}" keyTimes="0;.75;1" dur="9s" repeatCount="indefinite"/></rect>'
    lx = W - 56 - 5 * 20 - 90
    b += label("less", lx, 312, BONE_DIM, 9.5)
    for k in range(5): b += f'<rect x="{lx+34+k*20}" y="302" width="14" height="14" fill="{LEVELS[k]}"/>'
    b += label("more", lx + 34 + 5 * 20 + 6, 312, BONE_DIM, 9.5)
    b += label(f"source: github.com/{USER} · refreshed {dt.date.today().isoformat()}", 56, 312, BONE_DIM, 9.5, opacity=.8)
    b += frame_marks(W, H)
    write(f"{OUT}/contributions.svg", svg(W, H, b, defs, title="Contribution strata", desc=f"{total} public contributions in the last year, drawn as a calendar heatmap."))

def draw_languages(langs, nrepos):
    W, H = 490, 330
    b = label("core sample · languages", 40, 52, VERDIGRIS) + T("primary language per repository", SERIF_I, 20, 40, 84, BONE_DIM)
    tot = sum(langs.values())
    if not tot:
        b += T("no language data yet", SERIF_I, 26, 40, 160, BONE)
    else:
        items = langs.most_common(6); rest = tot - sum(c for _, c in items)
        if rest: items.append(("Other", rest))
        cols = [VERDIGRIS, BRASS, CINNABAR, BONE, "#2F5A4E", BONE_DIM, BASALT3]
        bw, bx, by = 410, 40, 112; x = bx
        for i, (nm, c) in enumerate(items):
            w = bw * c / tot
            b += f'<rect x="{x:.1f}" y="{by}" width="0" height="34" fill="{cols[i]}"><animate attributeName="width" from="0" to="{max(w-2,1):.1f}" dur="1.2s" begin="{i*.15:.2f}s" fill="freeze"/></rect>'
            x += w
        for i, (nm, c) in enumerate(items):
            y = 184 + i * 20
            b += f'<rect x="40" y="{y-9}" width="9" height="9" fill="{cols[i]}"/>' + label(nm, 58, y, BONE, 10.5, ls=1.2) + label(f"{c} repo{'s' if c != 1 else ''}  ·  {100*c/tot:.0f}%", 450, y, BONE_DIM, 10.5, "end", 1.0)
    b += frame_marks(W, H, m=12, l=10)
    write(f"{OUT}/languages.svg", svg(W, H, b, title="Language distribution", desc="Primary language of each public, non-forked repository: " + ", ".join(f"{n} {c}" for n, c in langs.most_common()) ))

def draw_streak(cur, longest, active, lastday):
    W, H = 490, 330
    cx, cy, R = 112, 200, 64
    arc = min(cur / max(longest, 1), 1)
    circ = 2 * math.pi * R
    b = label("streak", 40, 52, CINNABAR) + T("consecutive days, public", SERIF_I, 20, 40, 84, BONE_DIM)
    b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{BASALT3}" stroke-width="9"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{CINNABAR}" stroke-width="9" stroke-dasharray="0 {circ:.1f}" transform="rotate(-90 {cx} {cy})" stroke-linecap="butt"><animate attributeName="stroke-dasharray" from="0 {circ:.1f}" to="{circ*arc:.1f} {circ:.1f}" dur="1.6s" fill="freeze"/></circle>'
    b += f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="30s" repeatCount="indefinite"/><circle cx="{cx}" cy="{cy}" r="{R+16}" fill="none" stroke="{BRASS}" stroke-dasharray="1 7" opacity=".8"/></g>'
    b += T(str(cur), ANTON, 58, cx, cy + 20, BONE, 0, "middle") + label("current", cx, cy + 40, BONE_DIM, 9.5, "middle")
    rx = 250
    for i, (num, lab, col) in enumerate([(longest, "longest · 12 months", BRASS), (active, "active days · 12 months", VERDIGRIS)]):
        y = 148 + i * 84
        b += T(str(num), ANTON, 46, rx, y + 30, col, 0.5) + label(lab, rx + text_width(str(num), ANTON, 46, .5) + 14, y + 26, BONE_DIM, 9.5)
        b += f'<path d="M{rx},{y+44}H450" stroke="{BONE_DIM}" stroke-width="1" opacity=".4"/>'
    if lastday: b += label(f"last active {lastday.isoformat()}", 250, 316, BONE_DIM, 9.5, opacity=.85)
    b += frame_marks(W, H, m=12, l=10)
    write(f"{OUT}/streak.svg", svg(W, H, b, title="Contribution streak", desc=f"Current streak {cur} days; longest in the last 12 months {longest} days; {active} active days in the last year."))

if __name__ == "__main__":
    try:
        days = contributions(); langs, n = repos_nonfork(); cur, longest, active, lastday = streaks(days)
    except Exception as e:
        print("could not refresh stats:", e, file=sys.stderr); sys.exit(1)
    total = HEADLINE if HEADLINE is not None else sum(x[2] for x in days)
    os.makedirs('../game', exist_ok=True) if False else None
    gp = os.path.join(HERE, '..', 'game', 'data.json'); os.makedirs(os.path.dirname(gp), exist_ok=True)
    json.dump({'user': USER, 'generated': dt.date.today().isoformat(), 'days': [[d, l, n] for d, l, n in days]}, open(gp, 'w'))
    draw_heatmap(days, total); draw_languages(langs, n); draw_streak(cur, longest, active, lastday)
    json.dump({"user": USER, "generated": dt.date.today().isoformat(), "contributions_last_year": total, "current_streak": cur, "longest_streak_in_window": longest,
               "active_days": active, "languages_by_repo": dict(langs), "public_repos_counted": n}, open(os.path.join(OUT, "data.json"), "w"), indent=1)
    print(json.load(open(os.path.join(OUT, "data.json"))))
