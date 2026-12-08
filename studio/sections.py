import math, os
from kit import *

OUT = os.path.join(HERE, "..", "assets", "sections")

def diamond(x, y, r, fill):
    return f'<path d="M{x},{y-r}L{x+r},{y}L{x},{y+r}L{x-r},{y}Z" fill="{fill}"/>'

# ------------------------------------------------------------------ marquee
def marquee():
    W, H = 1000, 52
    items = ["SOFTWARE ENGINEERING", "FULL-STACK DEVELOPMENT", "BACKEND ENGINEERING", "ARTIFICIAL INTELLIGENCE", "MACHINE LEARNING", "COMPUTER VISION"]
    x = 0; run = ""
    for it in items:
        run += T(it, MONO_M, 13, x, 31, BASALT, 3)
        x += text_width(it, MONO_M, 13, 3) + 34
        run += diamond(x - 17, 26, 4.5, CINNABAR)
    wrun = x
    body = (f'<rect width="{W}" height="{H}" fill="{BONE}"/>'
            f'<g><animateTransform attributeName="transform" type="translate" from="0 0" to="-{wrun:.1f} 0" dur="46s" repeatCount="indefinite"/>'
            f'<g>{run}</g><g transform="translate({wrun:.1f},0)">{run}</g><g transform="translate({2*wrun:.1f},0)">{run}</g></g>'
            f'<rect y="0" width="{W}" height="1.5" fill="{BASALT}"/><rect y="{H-1.5}" width="{W}" height="1.5" fill="{BASALT}"/>')
    write(f"{OUT}/marquee.svg", svg(W, H, body, title="Fields of interest", desc="Software engineering, full-stack development, backend engineering, artificial intelligence, machine learning, computer vision.", bg=BONE, grain=False))

# ------------------------------------------------------------------ divider (a dot travelling a measured line)
def divider(name, color, delay=0, text=""):
    W, H = 1000, 34
    ticks = "".join(f"M{x},{13 if x % 100 else 9}V{21 if x % 100 else 25}" for x in range(40, 961, 20))
    body = (f'<path d="M40,17H960" stroke="{BONE_DIM}" stroke-width="1" opacity=".55"/>'
            f'<path d="{ticks}" stroke="{BONE_DIM}" stroke-width="1" opacity=".55"/>'
            f'<g><animateTransform attributeName="transform" type="translate" values="40 0;960 0;40 0" keyTimes="0;.5;1" dur="16s" begin="-{delay}s" repeatCount="indefinite" calcMode="spline" keySplines=".5 0 .5 1;.5 0 .5 1"/>'
            f'<rect x="-46" y="16" width="46" height="2" fill="url(#tr)"/><circle cy="17" r="4.5" fill="{color}"/><circle cy="17" r="9" fill="none" stroke="{color}" stroke-width="1" opacity=".6"><animate attributeName="r" values="5;14;5" dur="2.4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0;.8" dur="2.4s" repeatCount="indefinite"/></circle></g>')
    defs = f'<linearGradient id="tr" x1="0" x2="1"><stop offset="0" stop-color="{color}" stop-opacity="0"/><stop offset="1" stop-color="{color}"/></linearGradient>'
    write(f"{OUT}/{name}.svg", svg(W, H, body, defs, title="Divider", desc="Decorative divider with a light travelling along a measured line.", grain=False))

# ------------------------------------------------------------------ section header: tiny label, giant outlined numeral, editorial title
def header(name, num, small, serif_word, big_word, right_label, accent):
    W, H = 1000, 300
    num_d = text_path(num, ANTON, 330, 1000 - text_width(num, ANTON, 330) + 40, 300, 0)
    defs = (f'<linearGradient id="sh" gradientUnits="userSpaceOnUse" x1="-600" y1="0" x2="-100" y2="0">'
            f'<stop offset="0" stop-color="{accent}" stop-opacity=".25"/><stop offset=".5" stop-color="{accent}"/><stop offset="1" stop-color="{accent}" stop-opacity=".25"/>'
            f'<animate attributeName="x1" values="-600;1100;1100" keyTimes="0;.6;1" dur="9s" repeatCount="indefinite"/>'
            f'<animate attributeName="x2" values="-100;1600;1600" keyTimes="0;.6;1" dur="9s" repeatCount="indefinite"/></linearGradient>')
    body = (f'<path d="{num_d}" fill="none" stroke="{BONE_DIM}" stroke-width="1.2" opacity=".45"/>'
            f'<path d="{num_d}" fill="none" stroke="url(#sh)" stroke-width="2.2"/>'
            + label(small, 56, 52, BONE_DIM)
            + T(serif_word, SERIF_I, 52, 56, 128, accent)
            + T(big_word, ANTON, 132, 52, 250, BONE, 3)
            + f'<path d="M56,274H944" stroke="{BONE_DIM}" stroke-width="1" opacity=".6"/>'
            + label(right_label, 944, 292, BONE_DIM, anchor="end") + diamond(56, 288, 4, accent)
            + frame_marks(W, H))
    write(f"{OUT}/{name}.svg", svg(W, H, body, defs, title=f"{serif_word} {big_word}", desc=f"Section {num}: {serif_word} {big_word}"))

# ------------------------------------------------------------------ preface
def preface():
    W, H = 1000, 600
    cx, cy, R = 760, 235, 178
    # instrument
    ticks = "".join(f"M{cx + (R-(14 if i%5==0 else 7))*math.cos(math.radians(i*5)):.1f},{cy + (R-(14 if i%5==0 else 7))*math.sin(math.radians(i*5)):.1f}L{cx + R*math.cos(math.radians(i*5)):.1f},{cy + R*math.sin(math.radians(i*5)):.1f}" for i in range(72))
    arm = ""
    for rot, dur, col in [(0, 80, BRASS), (60, 110, BRASS), (120, 140, BRASS)]:
        arm += (f'<g transform="translate({cx},{cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="{360 if rot%120==0 else -360}" dur="{dur}s" repeatCount="indefinite"/>'
                f'<ellipse rx="{R-34}" ry="{(R-34)*0.38:.1f}" transform="rotate({rot})" fill="none" stroke="{col}" stroke-width="1.1" opacity=".75"/></g></g>')
    inst = (f'<circle cx="{cx}" cy="{cy}" r="{R+14}" fill="url(#halo)"/>'
            f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="120s" repeatCount="indefinite"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{BRASS}" stroke-width="1.4"/><path d="{ticks}" stroke="{BRASS}" stroke-width="1" fill="none"/></g>'
            f'<g><animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="70s" repeatCount="indefinite"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R-24}" fill="none" stroke="{VERDIGRIS}" stroke-width="1" stroke-dasharray="3 7"/></g>'
            + arm +
            f'<path d="M{cx-R-14},{cy}H{cx+R+14}M{cx},{cy-R-14}V{cy+R+14}" stroke="{BONE_DIM}" stroke-width=".8" opacity=".5"/>'
            f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="18s" repeatCount="indefinite"/>'
            f'<circle cx="{cx+R-58}" cy="{cy}" r="7" fill="{CINNABAR}"/><circle cx="{cx+R-58}" cy="{cy}" r="13" fill="none" stroke="{CINNABAR}" opacity=".6"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="16" fill="{BONE}"/><circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="{BONE}" stroke-width="1" opacity=".7"><animate attributeName="r" values="20;40;20" dur="5s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0;.8" dur="5s" repeatCount="indefinite"/></circle>')
    defs = f'<radialGradient id="halo"><stop offset=".6" stop-color="{BRASS}" stop-opacity="0"/><stop offset="1" stop-color="{BRASS}" stop-opacity=".09"/></radialGradient>'
    body = inst
    body += label("§ 00 — preface", 56, 56, BRASS)
    body += T("The", SERIF_I, 40, 56, 108, BONE_DIM) + T("CURATOR.", ANTON, 108, 54, 218, BONE, 2)
    body += T("Vyom Gupta", SERIF_I, 44, 56, 282, CINNABAR)
    body += para("I enjoy exploring how things work, experimenting with new technologies and turning ambitious ideas into working products.", MONO, 13.5, 56, 330, 430, 21, BONE, 0.2, 0.92)
    body += f'<path d="M56,408H400" stroke="{BONE_DIM}" stroke-width="1" opacity=".5"/>'
    body += label("education", 56, 432, BRASS) + T("Scaler School of Technology", SERIF, 24, 56, 462, BONE)
    # interests index
    cols = [("I", "Software\nEngineering"), ("II", "Full-stack\nDevelopment"), ("III", "Backend\nEngineering"), ("IV", "AI & Machine\nLearning"), ("V", "Computer\nVision")]
    xs = [56, 236, 416, 596, 806]
    body += label("index of interests", 56, 508, BONE_DIM)
    for (rn, txt), x0 in zip(cols, xs):
        body += f'<path d="M{x0},520H{x0+(150 if x0 != 806 else 138)}" stroke="{BONE_DIM}" stroke-width="1" opacity=".5"/>'
        body += T(rn, SERIF_I, 22, x0, 548, CINNABAR)
        for i, ln in enumerate(txt.split("\n")): body += T(ln.upper(), MONO, 10.5, x0 + 34, 539 + i * 15, BONE, 1.1)
    body += frame_marks(W, H)
    write(f"{OUT}/preface.svg", svg(W, H, body, defs, title="Preface — the curator",
        desc="Vyom Gupta. Student at Scaler School of Technology. Interests: software engineering, full-stack development, backend engineering, artificial intelligence and machine learning, computer vision."))

if __name__ == "__main__":
    marquee()
    divider("divider-a", CINNABAR, 0); divider("divider-b", VERDIGRIS, 7)
    header("h-exhibits", "01", "§ 01 — catalogue of works", "the", "EXHIBITS", "four specimens", CINNABAR)
    header("h-constellation", "02", "§ 02 — technical index", "the", "CONSTELLATION", "fifteen instruments", VERDIGRIS)
    header("h-game", "04", "§ 04 — interactive", "the", "GATES", "four rounds · maths · logic · code", CINNABAR)
    header("h-ledger", "03", "§ 03 — activity record", "the", "LEDGER", "public contributions only", BRASS)
    preface()
