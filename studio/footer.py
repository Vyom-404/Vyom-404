import math, os
from kit import *
OUT = os.path.join(HERE, "..", "assets", "sections")

def footer():
    W, H = 1000, 640
    cx, cy = 735, 292
    defs = (f'<radialGradient id="cor"><stop offset=".45" stop-color="{CINNABAR}" stop-opacity=".9"/><stop offset=".62" stop-color="{CINNABAR}" stop-opacity=".35"/><stop offset="1" stop-color="{CINNABAR}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="cor2"><stop offset=".5" stop-color="{BRASS}" stop-opacity=".5"/><stop offset="1" stop-color="{BRASS}" stop-opacity="0"/></radialGradient>')
    rays = "".join(f"M{cx + 128*math.cos(math.radians(i*7.5)):.1f},{cy + 128*math.sin(math.radians(i*7.5)):.1f}L{cx + (150 + (i % 3) * 14)*math.cos(math.radians(i*7.5)):.1f},{cy + (150 + (i % 3) * 14)*math.sin(math.radians(i*7.5)):.1f}" for i in range(48))
    b = (f'<circle cx="{cx}" cy="{cy}" r="240" fill="url(#cor)"><animate attributeName="r" values="225;262;225" dur="7s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;1;.8" dur="7s" repeatCount="indefinite"/></circle>'
         f'<circle cx="{cx}" cy="{cy}" r="170" fill="url(#cor2)" opacity=".5"><animate attributeName="r" values="160;185;160" dur="5s" repeatCount="indefinite"/></circle>'
         f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="90s" repeatCount="indefinite"/><path d="{rays}" stroke="{BRASS}" stroke-width="1" opacity=".7"/></g>'
         f'<g><animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="60s" repeatCount="indefinite"/><circle cx="{cx}" cy="{cy}" r="196" fill="none" stroke="{BONE}" stroke-width="1" stroke-dasharray="1 9" opacity=".7"/></g>'
         f'<circle cx="{cx-7}" cy="{cy-5}" r="116" fill="{BONE}"/><circle cx="{cx}" cy="{cy}" r="114" fill="{BASALT}"/>'
         f'<circle cx="{cx}" cy="{cy}" r="116" fill="none" stroke="{BONE}" stroke-width="1" opacity=".5"><animate attributeName="r" values="116;150" dur="4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".6;0" dur="4s" repeatCount="indefinite"/></circle>')
    for r_, dur, col, s_ in [(170, 23, VERDIGRIS, 4), (208, 37, BONE, 3), (140, 15, BRASS, 3.4)]:
        b += f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/><circle cx="{cx+r_}" cy="{cy}" r="{s_}" fill="{col}"/></g>'
    b += label("§ 05 — end of transmission", 56, 56, CINNABAR) + label("vyom gupta / the forbidden archive", 944, 56, BONE_DIM, anchor="end")
    b += T("the", SERIF_I, 44, 56, 190, BONE_DIM)
    b += T("ARCHIVE", ANTON, 168, 50, 340, BONE, 4)
    b += T("remains open.", SERIF_I, 96, 52, 440, CINNABAR)
    b += f'<path d="M56,540H944" stroke="{BONE_DIM}" stroke-width="1" opacity=".6"/>'
    b += label("the next commit is always an experiment.", 56, 572, BONE, 11.5)
    b += f'<rect x="878" y="562" width="10" height="10" fill="{CINNABAR}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.2s" repeatCount="indefinite"/></rect>' + label("signal lost", 944, 572, BONE_DIM, 10.5, "end")
    b += frame_marks(W, H)
    write(f"{OUT}/footer.svg", svg(W, H, b, defs, title="The archive remains open", desc="A total eclipse with a pulsing corona, orbiting points and a final statement: the archive remains open."))

def button(name, text, col):
    W, H = 250, 60
    tw = text_width(text, MONO_M, 13, 3)
    arrow = f'<path d="M{W-48},{H/2+6}L{W-30},{H/2-6}M{W-40},{H/2-6}H{W-30}V{H/2+4}" stroke="{col}" stroke-width="2" fill="none"/>'
    b = (f'<rect x="1" y="1" width="{W-2}" height="{H-2}" fill="{BASALT}" stroke="{col}" stroke-width="1.5"/>'
         f'<rect x="1" y="1" width="0" height="{H-2}" fill="{col}" opacity=".16"><animate attributeName="width" values="0;{W-2};{W-2};0" keyTimes="0;.35;.65;1" dur="5s" repeatCount="indefinite"/></rect>'
         + T(text, MONO_M, 13, 26, H / 2 + 4.5, BONE, 3) + arrow)
    write(f"{OUT}/{name}.svg", svg(W, H, b, title=text.title(), desc=f"Link button: {text.title()}", grain=False))

if __name__ == "__main__":
    footer(); button("btn-github", "GITHUB", VERDIGRIS); button("btn-linkedin", "LINKEDIN", BRASS)
