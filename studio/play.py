import os
from kit import *
OUT = os.path.join(HERE, "..", "assets", "sections")
def play():
    W, H = 1000, 300
    g = 220
    cols = ""
    import random; r = random.Random(3)
    for i in range(60):
        lv = 0 if r.random() > .16 else r.randint(1, 4)
        cols += f'<rect x="{i*30}" y="{g}" width="28" height="80" fill="{["#23261F","#2F5A4E",VERDIGRIS,BRASS,CINNABAR][lv]}" opacity="{.55 if lv==0 else .9}"/>'
        if lv: cols += f'<path d="M{i*30+14},{g-20-lv*14-9}l7,9l-7,9l-7,-9z" fill="{[BONE,"#2F5A4E",VERDIGRIS,BRASS,CINNABAR][lv]}"/>'
    bug = "".join(f'<path d="M{x},{g}l11,-22l11,22z" fill="{CINNABAR}"/>' for x in (330, 690, 1110))
    b = (f'<g><animateTransform attributeName="transform" type="translate" from="0 0" to="-600 0" dur="6s" repeatCount="indefinite"/>{cols}'
         f'<g transform="translate(600,0)">{cols}</g>{bug}<g transform="translate(600,0)">{bug}</g></g>'
         f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -70;0 0;0 0" keyTimes="0;.12;.24;1" dur="1.5s" repeatCount="indefinite" calcMode="spline" keySplines=".3 .6 .5 1;.5 0 .7 .4;0 0 1 1"/>'
         f'<path d="M150,{g-34}l12,17l-12,17l-12,-17z" fill="{BONE}"/></g>'
         f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
    defs = f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{BASALT}" stop-opacity=".92"/><stop offset=".55" stop-color="{BASALT}" stop-opacity=".1"/><stop offset="1" stop-color="{BASALT}" stop-opacity="0"/></linearGradient>'
    b += label("§ 04 — interactive", 56, 56, BRASS) + T("play", SERIF_I, 40, 56, 104, BONE_DIM) + T("THE DESCENT", ANTON, 84, 54, 190, BONE, 2)
    b += T("your commit history, playable.", SERIF_I, 24, 58, 232, CINNABAR)
    b += f'<rect x="56" y="250" width="180" height="32" fill="none" stroke="{BRASS}" stroke-width="1.4"/>' + T("PRESS PLAY  →", MONO_M, 12, 76, 271, BRASS, 2.2)
    b += label("opens in your browser", 944, 282, BONE_DIM, 9.5, "end") + frame_marks(W, H)
    write(f"{OUT}/play.svg", svg(W, H, b, defs, title="Play The Descent", desc="Play The Descent: a small runner game whose terrain is built from Vyom's real public contribution calendar."))
play()
