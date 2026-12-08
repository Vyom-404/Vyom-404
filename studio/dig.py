"""THE DIG — a game that lives inside the README using click-to-reveal <details> tiles.
Board = your last 16 weeks of REAL public contributions. Four tiles hide the four exhibits.
The relic positions reshuffle daily (seeded by the date); hints are hot/cold distance to the nearest relic."""
import os, random, datetime as dt
from kit import *
OUT = os.path.join(HERE, "..", "assets", "dig")
LEVELS = ["#23261F", "#2F5A4E", VERDIGRIS, BRASS, CINNABAR]
RELICS = [("AAROGYA KEY", "privacy-preserving healthcare data protection"), ("ATTENDX", "hostel attendance: Wi-Fi, geofence, face"),
          ("DEVCONNECT", "a developer networking platform"), ("INDIAN RAILWAYS AI", "an exploration in train tracking")]
W, H1, H2 = 240, 76, 132

def build(days):
    rnd = random.Random(dt.date.today().isoformat())
    chunk = days[-112:]
    weeks = [chunk[i * 7:(i + 1) * 7] for i in range(16)]
    pos = rnd.sample(range(16), 4); relic_at = {p: k for k, p in enumerate(pos)}
    for i, wk in enumerate(weeks):
        r, c = divmod(i, 4)
        start = dt.date.fromisoformat(wk[0][0]).strftime("%d %b").upper()
        total = sum(d[2] for d in wk); lvl = max(d[1] for d in wk)
        coord = "ABCD"[r] + str(c + 1)
        # ---- closed tile: coloured by that week's real activity (reveals nothing about relics)
        b = (f'<rect width="{W}" height="{H1}" fill="{BASALT2}"/><rect width="8" height="{H1}" fill="{LEVELS[lvl]}"/>'
             + label(f"sector {coord}", 24, 28, BONE_DIM, 10) + label(f"week of {start}", 24, 46, BONE_DIM, 9.5)
             + T("DIG", ANTON, 30, W - 28, 48, BONE, 3, "end")
             + f'<rect x="1" y="1" width="{W-2}" height="{H1-2}" fill="none" stroke="{BONE_DIM}" stroke-width="1" opacity=".5"/>'
             f'<rect x="8" y="{H1-3}" width="0" height="2" fill="{BRASS}"><animate attributeName="width" values="0;{W-8};0" dur="4s" begin="{(i*.3)%4:.1f}s" repeatCount="indefinite"/></rect>')
        write(f"{OUT}/c{i:02d}.svg", svg(W, H1, b, title=f"Sector {coord}", desc=f"Unopened tile, sector {coord}, week of {start}. Click to dig.", grain=False))
        # ---- opened tile
        if i in relic_at:
            nm, line = RELICS[relic_at[i]]
            size = 34
            while text_width(nm, ANTON, size, 1.5) > W - 40: size -= 2
            o = (f'<rect width="{W}" height="{H2}" fill="{BASALT}"/><rect x="1.5" y="1.5" width="{W-3}" height="{H2-3}" fill="none" stroke="{BRASS}" stroke-width="2"/>'
                 + label("exhibit recovered", 20, 30, BRASS, 10) + T(nm, ANTON, size, 20, 76, BONE, 1.5)
                 + "\n".join(T(l, SERIF_I, 15, 20, 100 + j * 18, BONE_DIM) for j, l in enumerate(wrap(line, SERIF_I, 15, W - 40)))
                 + f'<path d="M{W-30},22l8,11l-8,11l-8,-11z" fill="{CINNABAR}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></path>')
            desc = f"Exhibit recovered: {nm}."
        else:
            d = min(abs(i // 4 - p // 4) + abs(i % 4 - p % 4) for p in pos)
            tag, col = ("HOT", CINNABAR) if d == 1 else ("WARM", BRASS) if d == 2 else ("COLD", VERDIGRIS)
            o = (f'<rect width="{W}" height="{H2}" fill="{BASALT}"/><rect x="0" y="0" width="8" height="{H2}" fill="{LEVELS[lvl]}"/>'
                 + label(f"sector {coord} · dust", 24, 30, BONE_DIM, 10) + T(f"{total}", ANTON, 52, 24, 88, BONE, 1)
                 + label("real commits this week", 24 + text_width(str(total), ANTON, 52, 1) + 12, 84, BONE_DIM, 9.5)
                 + f'<path d="M24,102H{W-24}" stroke="{BONE_DIM}" stroke-width="1" opacity=".5"/>'
                 + T(tag, ANTON, 22, 24, 124, col, 2) + label(f"{d} tile{'s' if d != 1 else ''} from a relic", W - 20, 122, BONE_DIM, 9, "end", 1.2))
            desc = f"Dust. {total} real commits this week. {tag}: nearest relic {d} tiles away."
        write(f"{OUT}/o{i:02d}.svg", svg(W, H2, o, title=f"Sector {coord} opened", desc=desc, grain=False))
    # victory card
    v = (f'<rect width="{W}" height="{H2}" fill="{BASALT}"/><rect x="1.5" y="1.5" width="{W-3}" height="{H2-3}" fill="none" stroke="{CINNABAR}" stroke-width="2"/>'
         + label("all four recovered", 20, 34, CINNABAR, 10) + T("ARCHIVE", ANTON, 44, 20, 84, BONE, 2) + T("complete.", SERIF_I, 30, 20, 116, BRASS))
    write(f"{OUT}/win.svg", svg(W, H2, v, title="Archive complete", desc="You found all four exhibits."))
