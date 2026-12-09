import math, random, os
from kit import *
OUT = os.path.join(HERE, "..", "assets", "sections")

def constellation():
    W, H = 1000, 690
    rnd = random.Random(8)
    LANG, FW, DATA, TOOL = BRASS, VERDIGRIS, CINNABAR, BONE
    N = {  # name: (x, y, colour, category)
        "Java": (150, 190, LANG), "Spring Boot": (335, 130, FW), "JavaScript": (520, 250, LANG), "React": (690, 140, FW),
        "GSAP": (880, 120, FW), "Node.js": (705, 345, FW), "Express": (868, 262, FW), "Python": (120, 380, LANG),
        "HTML": (300, 350, LANG), "CSS": (420, 480, LANG), "PostgreSQL": (600, 540, DATA), "MySQL": (790, 520, DATA),
        "MongoDB": (905, 400, DATA), "Git": (170, 540, TOOL), "GitHub": (318, 590, TOOL)}
    E = [("Java", "Spring Boot"), ("Java", "Python"), ("Spring Boot", "JavaScript"), ("JavaScript", "React"), ("JavaScript", "Node.js"), ("Node.js", "Express"),
         ("React", "GSAP"), ("JavaScript", "HTML"), ("HTML", "CSS"), ("Spring Boot", "PostgreSQL"), ("Express", "MongoDB"), ("PostgreSQL", "MySQL"),
         ("MySQL", "MongoDB"), ("Git", "GitHub"), ("Git", "HTML"), ("CSS", "PostgreSQL"), ("Python", "HTML")]
    b = ""
    # star dust
    for i in range(110):
        x, y = rnd.uniform(10, 990), rnd.uniform(10, 640); r = rnd.choice([.6, .8, 1, 1.4])
        tw = f'<animate attributeName="opacity" values=".15;.9;.15" dur="{rnd.uniform(3,8):.1f}s" begin="{rnd.uniform(0,6):.1f}s" repeatCount="indefinite"/>' if i % 4 == 0 else ""
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{BONE}" opacity=".35">{tw}</circle>'
    # edges + travelling pulses
    for k, (a, c) in enumerate(E):
        (x1, y1, ca), (x2, y2, cb) = N[a], N[c]
        b += f'<path d="M{x1},{y1}L{x2},{y2}" stroke="{BONE_DIM}" stroke-width="1" opacity=".42" stroke-dasharray="2 5"/>'
        d = 3 + (k % 5) * 1.1
        b += f'<circle r="2.4" fill="{ca}"><animateMotion path="M{x1},{y1}L{x2},{y2}" dur="{d + 4:.1f}s" begin="{k*.9:.1f}s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.6;1" calcMode="linear"/></circle>'
    # stars
    for k, (name, (x, y, col)) in enumerate(N.items()):
        b += (f'<circle cx="{x}" cy="{y}" r="34" fill="{BASALT2}" stroke="{col}" stroke-width="1.3"/>'
              f'<circle cx="{x}" cy="{y}" r="44" fill="none" stroke="{col}" stroke-width=".8" stroke-dasharray="1 5" opacity=".7"><animateTransform attributeName="transform" type="rotate" from="0 {x} {y}" to="{360 if k%2 else -360}  {x} {y}" dur="{40+k*3}s" repeatCount="indefinite"/></circle>'
              f'<circle cx="{x}" cy="{y}" r="34" fill="none" stroke="{col}"><animate attributeName="r" values="34;54" dur="4.5s" begin="{(k*.73)%4.5:.2f}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".55;0" dur="4.5s" begin="{(k*.73)%4.5:.2f}s" repeatCount="indefinite"/></circle>'
              + icon(name, x, y, 30, BONE) + label(name, x, y + 64, BONE, 10.5, "middle", 1.4))
    # legend
    lx = 56
    for nm, col in [("languages", LANG), ("frameworks & libraries", FW), ("databases", DATA), ("tooling", TOOL)]:
        b += f'<circle cx="{lx+4}" cy="40" r="4" fill="{col}"/>' + label(nm, lx + 16, 44, BONE_DIM, 10)
        lx += 28 + text_width(nm.upper(), MONO, 10, 1.6) + 18
    b += frame_marks(W, H)
    write(f"{OUT}/constellation.svg", svg(W, H, b, title="The technology constellation",
          desc="Technologies Vyom works with, drawn as a constellation: Java, JavaScript, Python, React, Spring Boot, Node.js, Express, MongoDB, PostgreSQL, MySQL, HTML, CSS, GSAP, Git and GitHub."))

if __name__ == "__main__": constellation()
