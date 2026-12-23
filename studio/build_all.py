"""Rebuilds the whole profile from live GitHub data + projects.json.  Run by the workflow every 2 hours and on every push."""
import os, sys, json, time, datetime as dt
t0 = time.time()
import stats, hero, sessions, specimen, build_readme
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
try:
    days, total, langs, n = stats.fetch_all(); cur, longest, active, lastday = stats.streaks(days)
except Exception as e:
    print("could not fetch GitHub data:", e, file=sys.stderr); sys.exit(1)
projects = json.load(open(os.path.join(ROOT, "projects.json")))
for p in projects:
    for k in ("name", "slug", "description"):
        assert p.get(k), f"projects.json: every project needs a '{k}'"
os.makedirs(os.path.join(ROOT, "assets", "ledger"), exist_ok=True)
stats.draw_heatmap(days, total, cur, longest, active); stats.draw_langs(langs, n); stats.draw_streak(days, cur, longest, active, lastday)
specimen.build(days)
hero.build(days, langs, len(projects)); hero.keys(); hero.rains()
sessions.about(); sessions.stack(); sessions.secret(); sessions.exit_(); sessions.buttons()
for i, p in enumerate(projects): sessions.project(p, i)
build_readme.build(projects)
data = {"user": stats.USER, "generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"), "contributions_last_year": total, "current_streak": cur,
        "longest_streak_in_window": longest, "active_days": active, "languages_by_repo": dict(langs), "public_repos_counted": n, "projects": [p["name"] for p in projects]}
json.dump(data, open(os.path.join(ROOT, "assets", "ledger", "data.json"), "w"), indent=1)
print(json.dumps(data)[:400]); print(f"done in {time.time()-t0:.1f}s")
