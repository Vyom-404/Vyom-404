"""THE LOST WING — a five-room riddle escape that plays inside the README (nested click-to-reveal sections)."""
import os, math, random
from kit import *
OUT = os.path.join(HERE, "..", "assets", "game")
W, H = 1000, 290

ROOMS = [
 dict(n="I", name="THE HALL OF KEYS", riddle="I have keys, but open no locks. I have space, but no room. You can enter, but never go outside.",
      opts=[("a keyboard", 1, ""), ("a vault", 0, "The vault swings open on nothing but dust and a draft."), ("a map", 0, "The map unfolds into a perfectly blank page.")]),
 dict(n="II", name="THE CORRIDOR OF TRACES", riddle="The more of me you take, the more of me you leave behind.",
      opts=[("footsteps", 1, ""), ("coins", 0, "The coins ring out. A trapdoor opens beneath them. Wrong."), ("time", 0, "Time passes. The door does not care.")]),
 dict(n="III", name="THE ROTUNDA", riddle="I repeat myself over and over, until a single condition tells me to stop.",
      opts=[("an echo", 0, "Your answer echoes back. And back. And back."), ("a mirror", 0, "The mirror only shows a very confused face."), ("a loop", 1, "")]),
 dict(n="IV", name="THE MAP ROOM", riddle="I have cities, but no houses. Mountains, but no land. Water, but no fish.",
      opts=[("a dream", 0, "The dream fades before you can write it down."), ("a map", 1, ""), ("a painting", 0, "The painting has no cities, only brushstrokes.")]),
 dict(n="V", name="THE LAST CHAMBER", riddle="The more you take away from me, the bigger I become.",
      opts=[("a hole", 1, ""), ("a debt", 0, "The debt grows, but the door doesn't care."), ("a shadow", 0, "The shadow shrinks at noon. Not it.")]),
]

def key_shape(fill):
    return (f'<circle cx="0" cy="0" r="9" fill="none" stroke="{fill}" stroke-width="3"/><path d="M9,-2H44V3H9Z M34,3V13H39V3 M26,3V9H30V3" fill="{fill}"/>')

def art(i):
    ox, oy = 740, 150; a = ""
    if i == 0:  # keys swinging on a rail
        a += f'<path d="M560,70H930" stroke="{BRASS}" stroke-width="2"/>'
        for k in range(6):
            x = 580 + k * 62
            a += (f'<g transform="translate({x},70)"><g><animateTransform attributeName="transform" type="rotate" values="-9;9;-9" dur="{3+k*.35:.2f}s" begin="{k*.25}s" repeatCount="indefinite"/>'
                  f'<g transform="rotate(90) scale(1.5)">{key_shape([BRASS, BONE, VERDIGRIS, CINNABAR, BONE, BRASS][k])}</g></g></g>')
    elif i == 1:  # footprints fading in along a path
        for k in range(10):
            x = 560 + k * 38; y = 230 - k * 14 + (8 if k % 2 else -8)
            a += (f'<ellipse cx="{x}" cy="{y}" rx="9" ry="15" transform="rotate(-25 {x} {y})" fill="{BONE}" opacity="0"><animate attributeName="opacity" values="0;.9;.9;0;0" keyTimes="0;{.04+k*.06:.2f};{.55:.2f};.8;1" dur="7s" repeatCount="indefinite"/></ellipse>')
    elif i == 2:  # looping ring
        a += f'<circle cx="{ox}" cy="{oy}" r="96" fill="none" stroke="{BONE_DIM}" stroke-dasharray="2 8"/>'
        a += (f'<g><animateTransform attributeName="transform" type="rotate" from="0 {ox} {oy}" to="360 {ox} {oy}" dur="6s" repeatCount="indefinite"/>'
              f'<circle cx="{ox}" cy="{oy}" r="68" fill="none" stroke="{VERDIGRIS}" stroke-width="3" stroke-dasharray="300 130"/><path d="M{ox+68},{oy-12}l12,14l-24,0z" fill="{VERDIGRIS}"/></g>')
        a += (f'<g><animateTransform attributeName="transform" type="rotate" from="360 {ox} {oy}" to="0 {ox} {oy}" dur="9s" repeatCount="indefinite"/>'
              f'<circle cx="{ox}" cy="{oy}" r="96" fill="none" stroke="{CINNABAR}" stroke-width="3" stroke-dasharray="190 410"/></g>')
        a += f'<circle cx="{ox}" cy="{oy}" r="10" fill="{BONE}"/>'
    elif i == 3:  # contour map
        for k in range(9):
            pts = " ".join(f"{560 + x*8:.0f},{60 + k*24 + math.sin(x*.28 + k*.7)*10 + math.sin(x*.1 + k)*6:.1f}" for x in range(0, 48))
            a += f'<polyline points="{pts}" fill="none" stroke="{BRASS if k % 4 == 0 else VERDIGRIS}" stroke-width="1.2" opacity=".75"/>'
        a += (f'<g transform="translate(900,70)"><circle r="22" fill="none" stroke="{BONE}" stroke-width="1.2"/><g><animateTransform attributeName="transform" type="rotate" values="-25;25;-25" dur="5s" repeatCount="indefinite"/>'
              f'<path d="M0,-20L5,0L0,20L-5,0Z" fill="{CINNABAR}"/></g></g>')
    else:  # vortex / hole growing
        for k in range(6):
            a += (f'<ellipse cx="{ox}" cy="{oy}" rx="20" ry="9" fill="none" stroke="{[BONE,BRASS,CINNABAR][k%3]}" stroke-width="2" opacity="0">'
                  f'<animate attributeName="rx" values="20;190" dur="6s" begin="{k}s" repeatCount="indefinite"/><animate attributeName="ry" values="9;78" dur="6s" begin="{k}s" repeatCount="indefinite"/>'
                  f'<animate attributeName="opacity" values="0;.9;0" dur="6s" begin="{k}s" repeatCount="indefinite"/></ellipse>')
        a += f'<ellipse cx="{ox}" cy="{oy}" rx="18" ry="8" fill="{BASALT}"/>'
    return a

def room(i, r):
    b = art(i)
    b += label(f"room {r['n']} / V", 56, 54, BRASS) + T(r["name"], ANTON, 54, 54, 116, BONE, 2)
    b += para(r["riddle"], SERIF_I, 23, 56, 164, 470, 31, BONE_DIM)
    b += label("choose your answer below", 56, 270, CINNABAR, 10) + frame_marks(W, H)
    write(f"{OUT}/room{i+1}.svg", svg(W, H, b, title=f"Room {r['n']}: {r['name']}", desc=f"Riddle: {r['riddle']}"))

def dead(name, line):
    w, h = 520, 78
    b = (f'<rect width="8" height="{h}" fill="{CINNABAR}"/>' + label("dead end", 26, 28, CINNABAR, 10)
         + "\n".join(T(l, SERIF_I, 18, 26, 54 + j * 22, BONE) for j, l in enumerate(wrap(line, SERIF_I, 18, w - 50)))
         + f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" fill="none" stroke="{BONE_DIM}" opacity=".4"/>')
    write(f"{OUT}/{name}.svg", svg(w, h, b, title="Dead end", desc=line, bg=BASALT2, grain=False))

def win():
    b = ""
    for k in range(24):
        a_ = math.radians(-90 + (k - 11.5) * 7)
        b += f'<path d="M740,230L{740+420*math.cos(a_):.0f},{230+420*math.sin(a_):.0f}" stroke="{BRASS}" stroke-width="2" opacity=".35"><animate attributeName="opacity" values=".1;.5;.1" dur="{3+k%4}s" begin="{k*.15:.1f}s" repeatCount="indefinite"/></path>'
    b += f'<path d="M660,260V150A80,80 0 0 1 820,150V260Z" fill="{BONE}"><animate attributeName="opacity" values=".85;1;.85" dur="3s" repeatCount="indefinite"/></path><path d="M690,260V152A50,50 0 0 1 790,152V260Z" fill="{BASALT}"/>'
    b += label("the wing is open", 56, 54, CINNABAR) + T("YOU", ANTON, 70, 54, 130, BONE, 3) + T("escaped.", SERIF_I, 80, 54, 214, BRASS)
    b += label("refresh the page to lock the doors again", 56, 270, BONE_DIM, 10) + frame_marks(W, H)
    write(f"{OUT}/win.svg", svg(W, H, b, title="Escaped", desc="You escaped the Lost Wing."))

def markup():
    def opts(i):
        r = ROOMS[i]; s = ""
        for j, (txt, ok, line) in enumerate(r["opts"]):
            letter = "ABC"[j]
            if ok:
                inner = f'<img src="assets/game/{"win" if i == 4 else f"room{i+2}"}.svg" width="100%" alt="{"You escaped." if i == 4 else "Next room"}"/>' + ("" if i == 4 else "\n" + opts(i + 1))
            else:
                inner = f'<img src="assets/game/dead{i+1}{letter}.svg" width="520" alt="Dead end: {line}"/>'
            s += f'<details><summary><b>{r['n']} · {letter}</b> &nbsp;{txt}</summary>\n{inner}\n</details>\n'
        return s
    return ('<details><summary><b>ENTER THE LOST WING</b></summary>\n<img src="assets/game/room1.svg" width="100%" alt="Room I: The Hall of Keys. '
            + ROOMS[0]["riddle"] + '"/>\n' + opts(0) + '</details>\n')

if __name__ == "__main__":
    for i, r in enumerate(ROOMS):
        room(i, r)
        for j, (txt, ok, line) in enumerate(r["opts"]):
            if not ok: dead(f"dead{i+1}{'ABC'[j]}", line)
    win()
    open(os.path.join(HERE, "game_markup.html"), "w").write(markup())
