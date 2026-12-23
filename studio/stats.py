"""Draws the LEDGER section from LIVE public GitHub data. Nothing is hard-coded or invented.
Run locally or by the scheduled workflow:  python studio/stats.py   (env GH_USER overrides the account)
If GitHub can't be reached the existing SVGs are left untouched and the script exits non-zero."""
import os, re, sys, json, math, html, urllib.request, datetime as dt
from collections import Counter
from kit import *
from term import *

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


TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
LVL = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}

def api(url, data=None):
    hdr = {"User-Agent": "archive-ledger", "Authorization": f"bearer {TOKEN}"}
    if data is not None: hdr["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None, headers=hdr)
    with urllib.request.urlopen(req, timeout=30) as r: return json.loads(r.read().decode())

def parse_graphql(resp):
    cal = resp["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = sorted((d["date"], LVL.get(d["contributionLevel"], 0), d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"])
    return days, cal["totalContributions"]

def contributions_api():
    q = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}}}'
    days, total = parse_graphql(api("https://api.github.com/graphql", {"query": q, "variables": {"u": USER}}))
    if len(days) < 300: raise RuntimeError("graphql calendar too short")
    return days, total

def repos_api():
    langs, count, page = Counter(), 0, 1
    while page < 10:
        rows = api(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner&page={page}")
        if not rows: break
        for r in rows:
            if r.get("fork"): continue
            count += 1
            if r.get("language"): langs[r["language"]] += 1
        if len(rows) < 100: break
        page += 1
    return langs, count

def fetch_all():
    """authenticated API first (reliable on GitHub Actions); public-page scraping as the fallback"""
    errs = []
    if TOKEN:
        try:
            days, total = contributions_api(); langs, n = repos_api(); print("source: GitHub API", file=sys.stderr); return days, total, langs, n
        except Exception as e: errs.append(f"api: {e}")
    try:
        days = contributions(); langs, n = repos_nonfork(); total = HEADLINE if HEADLINE is not None else sum(x[2] for x in days)
        print("source: public pages", file=sys.stderr); return days, total, langs, n
    except Exception as e: errs.append(f"scrape: {e}")
    raise RuntimeError("; ".join(errs))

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

# ---------------------------------------------------------------- drawing (terminal sessions)
LEVELS = [OBS3, "#23524B", "#4FA58F", CHAMP, EMBER]

def draw_heatmap(days, total, cur, longest, active):
    t = Term(title="vyom@archive: ~/ledger", hold=9)
    t.cmd("./ledger --live --since 1y", .3)
    t.out([("source   ", DIM), (f"github.com/{USER}", IVORY), ("  (public contributions only)", DIM)], .2)
    t.out([("refresh  ", DIM), (dt.date.today().isoformat(), IVORY), ("  (re-run automatically every couple of hours)", DIM)], .2)
    t.out([("total    ", DIM), (f"{total:,}", CHAMP, 1), (" contributions in the last year", IVORY)], .3)
    t.out([("streak   ", DIM), (f"{cur}", MINT, 1), (f" days current  /  {longest} longest  /  {active} active days", IVORY)], .5)
    first = dt.date.fromisoformat(days[0][0]); offset = (first.weekday() + 1) % 7; cell, gap = 13, 3.4
    def grid(D, y0, t0, s):
        o = ""; last_m = None; gw = ((len(days) + offset + 6) // 7) * (cell + gap)
        o += f'<clipPath id="gclip"><rect x="0" y="0" width="0" height="600"><animate attributeName="width" values="0;0;{gw+s.x0+10:.0f};{gw+s.x0+10:.0f}" keyTimes="0;{t0/D:.4f};{(t0+2.6)/D:.4f};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect></clipPath><g clip-path="url(#gclip)">'
        for i, (d, lvl, n) in enumerate(days):
            dd = dt.date.fromisoformat(d); idx = i + offset; col, row = idx // 7, idx % 7
            x, y = s.x0 + col * (cell + gap), y0 + 18 + row * (cell + gap)
            o += f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.6" fill="{LEVELS[lvl]}"><title>{n} on {d}</title></rect>'
            if dd.day <= 7 and row == 0 and dd.month != last_m and col < 52: o += T(dd.strftime("%b").lower(), MONO, 10.5, x, y0 + 8, DIM); last_m = dd.month
        o += '</g>'
        ly = y0 + 18 + 7 * (cell + gap) + 12
        o += T("less", MONO, 10.5, s.x0, ly, DIM) + "".join(f'<rect x="{s.x0+34+k*18}" y="{ly-11}" width="13" height="13" rx="2.6" fill="{LEVELS[k]}"/>' for k in range(5)) + T("more", MONO, 10.5, s.x0 + 34 + 5 * 18 + 6, ly, DIM)
        return o
    t.custom(grid, rows=8); t.wait(3.2); t.prompt_only()
    t.finish(f"{OUT}/contributions.svg", "Contribution ledger — terminal", f"{total} public contributions in the last year, drawn as a calendar heatmap. Current streak {cur} days, longest {longest}, {active} active days.")

def draw_langs(langs, nrepos):
    t = Term(title="vyom@archive: ~/langs", w=490, hold=9)
    t.cmd("./langs --by-repo", .3); t.out([("primary language, public non-fork repos", DIM)], .3)
    tot = sum(langs.values()); items = langs.most_common(7)
    cols = [MINT, CHAMP, EMBER, IVORY, "#4FA58F", DIM, "#9AA3B8"]
    def bars(D, y0, t0, s):
        o = ""
        for i, (nm, c) in enumerate(items):
            y = y0 + i * s.lh; ta = t0 + i * .25; w = 150 * c / max(items[0][1], 1)
            o += f'<g opacity="0">{T(nm.lower(), MONO, s.size, s.x0, y, IVORY)}{vis(D, ta)}</g>'
            o += f'<rect x="{s.x0+112}" y="{y-9}" width="0" height="9" rx="2" fill="{cols[i]}"><animate attributeName="width" values="0;0;{w:.0f};{w:.0f}" keyTimes="0;{ta/D:.4f};{(ta+.6)/D:.4f};1" dur="{D:.2f}s" repeatCount="indefinite"/></rect>'
            o += f'<g opacity="0">{T(f"{100*c/tot:.0f}%", MONO_M, s.size, 490 - 34, y, DIM, 0, "end")}{vis(D, ta + .5)}</g>'
        return o
    t.custom(bars, rows=len(items)); t.wait(2.4); t.out([(f"{tot} repos with a language", DIM)], .2); t.prompt_only()
    t.finish(f"{OUT}/languages.svg", "Language distribution — terminal", "Primary language of each public, non-forked repository: " + ", ".join(f"{n} {c}" for n, c in langs.most_common()))

def draw_streak(days, cur, longest, active, lastday):
    t = Term(title="vyom@archive: ~/streak", w=490, hold=9)
    t.cmd("./streak --last 30d", .3)
    t.out([("current  ", DIM), (f"{cur} days", MINT, 1)], .2); t.out([("longest  ", DIM), (f"{longest} days", CHAMP, 1), (" (12 months)", DIM)], .2); t.out([("active   ", DIM), (f"{active} days", IVORY, 1), (" (12 months)", DIM)], .4)
    last = days[-30:]; mx = max([d[2] for d in last] + [1])
    def spark(D, y0, t0, s):
        o = ""; bw = 11; base = y0 + 62
        for i, (d, lvl, n) in enumerate(last):
            h = 3 + 54 * n / mx if n else 2; ta = t0 + i * .06
            o += f'<rect x="{s.x0+i*(bw+3.3):.1f}" y="{base-h:.1f}" width="{bw}" height="{h:.1f}" rx="2" fill="{LEVELS[lvl] if n else OBS4}" transform="translate(0,0)"><animate attributeName="height" values="0;0;{h:.1f};{h:.1f}" keyTimes="0;{ta/D:.4f};{(ta+.4)/D:.4f};1" dur="{D:.2f}s" repeatCount="indefinite"/><animate attributeName="y" values="{base};{base};{base-h:.1f};{base-h:.1f}" keyTimes="0;{ta/D:.4f};{(ta+.4)/D:.4f};1" dur="{D:.2f}s" repeatCount="indefinite"/><title>{n} on {d}</title></rect>'
        return o + T("last 30 days, commits per day", MONO, 10.5, s.x0, base + 20, DIM)
    t.custom(spark, rows=5); t.wait(2.4)
    if lastday: t.out([("last active ", DIM), (lastday.isoformat(), IVORY)], .2)
    t.prompt_only()
    t.finish(f"{OUT}/streak.svg", "Contribution streak — terminal", f"Current streak {cur} days; longest in the last 12 months {longest} days; {active} active days in the last year.")

OUT = os.path.join(HERE, "..", "assets", "ledger")
if __name__ == "__main__":
    try:
        days, total, langs, n = fetch_all(); cur, longest, active, lastday = streaks(days)
    except Exception as e:
        print("could not refresh stats:", e, file=sys.stderr); sys.exit(1)
    draw_heatmap(days, total, cur, longest, active); draw_langs(langs, n); draw_streak(days, cur, longest, active, lastday)
    import specimen; specimen.build(days)
    json.dump({"user": USER, "generated": dt.date.today().isoformat(), "contributions_last_year": total, "current_streak": cur, "longest_streak_in_window": longest,
               "active_days": active, "languages_by_repo": dict(langs), "public_repos_counted": n}, open(os.path.join(OUT, "data.json"), "w"), indent=1)
    print(json.load(open(os.path.join(OUT, "data.json"))))
