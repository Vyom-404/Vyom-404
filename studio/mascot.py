"""Vee — the tour guide. A small floating robot (Vyom means 'sky'). Pure SVG + SMIL, no external assets."""
from kit import *

MASCOT_DEFS = (f'<linearGradient id="vbody" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFBF2"/><stop offset=".6" stop-color="{IVORY}"/><stop offset="1" stop-color="#DDD1B8"/></linearGradient>'
               f'<radialGradient id="vglow"><stop offset="0" stop-color="{CORAL}" stop-opacity=".9"/><stop offset="1" stop-color="{CORAL}" stop-opacity="0"/></radialGradient>')

def _arm(d, hand, rot=None, dur="1.1s"):
    a = (f'<path d="{d}" fill="none" stroke="{CHAMP}" stroke-width="18" stroke-linecap="round"/>'
         f'<path d="{d}" fill="none" stroke="{IVORY}" stroke-width="13" stroke-linecap="round"/>'
         f'<circle cx="{hand[0]}" cy="{hand[1]}" r="10" fill="{IVORY}" stroke="{CHAMP}" stroke-width="2.5"/>')
    if rot:
        px, py, v = rot
        a = f'<g>{a}<animateTransform attributeName="transform" type="rotate" values="{v[0]} {px} {py};{v[1]} {px} {py};{v[0]} {px} {py}" dur="{dur}" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines=".5 0 .5 1;.5 0 .5 1"/></g>'
    return a

def mascot(cx, cy, s=1.0, pose="wave", mood="happy"):
    """pose: wave | left | right | cheer | hold   mood: happy | open | wink"""
    L, R = (-48, 12), (48, 12)
    down_l = _arm("M-48,12 Q-68,40 -60,68", (-60, 68)); down_r = _arm("M48,12 Q68,40 60,68", (60, 68))
    if pose == "wave":
        arms = down_l + _arm("M48,12 Q86,0 84,-42", (84, -42), (48, 12, (-14, 12)))
    elif pose == "cheer":
        arms = _arm("M-48,12 Q-86,0 -84,-42", (-84, -42), (-48, 12, (12, -14)), "1.3s") + _arm("M48,12 Q86,0 84,-42", (84, -42), (48, 12, (-12, 14)), "1.3s")
    elif pose == "left":
        arms = _arm("M-48,12 L-112,-8", (-112, -8), (-48, 12, (-4, 4)), "2s") + down_r
    elif pose == "right":
        arms = down_l + _arm("M48,12 L112,-8", (112, -8), (48, 12, (4, -4)), "2s")
    else:  # hold: both arms forward, like presenting
        arms = _arm("M-48,14 Q-72,34 -46,52", (-46, 52)) + _arm("M48,14 Q72,34 46,52", (46, 52))
    arc = lambda x0, x1: f'<path d="M{x0},-47 Q{(x0+x1)/2},-59 {x1},-47" fill="none" stroke="{JADE2}" stroke-width="4.6" stroke-linecap="round"/>'
    eye = lambda x: (f'<ellipse cx="{x}" cy="-50" rx="6.5" ry="9.5" fill="{JADE2}"><animate attributeName="ry" values="9.5;9.5;1;9.5;9.5" keyTimes="0;.46;.5;.54;1" dur="4.2s" repeatCount="indefinite"/></ellipse>'
                     f'<circle cx="{x+2}" cy="-54" r="2.2" fill="#fff" opacity=".8"/>')
    eyes = {"happy": arc(-22, -6) + arc(6, 22), "open": eye(-14) + eye(14), "wink": arc(-22, -6) + eye(14)}[mood]
    body = f'''<g transform="translate({cx},{cy}) scale({s})">
<ellipse cx="0" cy="124" rx="44" ry="8" fill="{JADE2}" opacity=".3"><animate attributeName="rx" values="38;50;38" dur="3.2s" repeatCount="indefinite"/><animate attributeName="opacity" values=".18;.38;.18" dur="3.2s" repeatCount="indefinite"/></ellipse>
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -9;0 0" dur="3.2s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"/>
<g transform="translate(0,90)"><g><animateTransform attributeName="transform" type="scale" values="1 1;1 1.4;1 .8;1 1.2;1 1" dur=".6s" repeatCount="indefinite"/><path d="M-13,0 Q0,40 13,0Z" fill="{CORAL}"/><path d="M-6,0 Q0,20 6,0Z" fill="{CHAMP}"/></g></g>
<path d="M0,-94 V-114" stroke="{CHAMP}" stroke-width="3.5" stroke-linecap="round"/><circle cx="0" cy="-120" r="16" fill="url(#vglow)"><animate attributeName="r" values="11;19;11" dur="2s" repeatCount="indefinite"/></circle><circle cx="0" cy="-120" r="7" fill="{CORAL}"/>
{arms}
<rect x="-60" y="-46" width="11" height="36" rx="5.5" fill="{CHAMP}"/><rect x="49" y="-46" width="11" height="36" rx="5.5" fill="{CHAMP}"/>
<path d="M-50,-58 Q-50,-96 0,-96 Q50,-96 50,-58 V44 Q50,92 0,92 Q-50,92 -50,44Z" fill="url(#vbody)" stroke="{CHAMP}" stroke-opacity=".7" stroke-width="1.6"/>
<rect x="-39" y="-78" width="78" height="54" rx="27" fill="{INK}"/><path d="M-26,-70 Q-8,-76 10,-71" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="3" stroke-linecap="round"/>
{eyes}<path d="M-7,-36 Q0,-30 7,-36" fill="none" stroke="{JADE2}" stroke-width="3" stroke-linecap="round"/>
<circle cx="-31" cy="-34" r="4.5" fill="{CORAL}" opacity=".5"/><circle cx="31" cy="-34" r="4.5" fill="{CORAL}" opacity=".5"/>
<rect x="-51" y="-14" width="102" height="15" rx="7.5" fill="{CHAMP}"/><g><animateTransform attributeName="transform" type="rotate" values="-5 26 -6;6 26 -6;-5 26 -6" dur="2.4s" repeatCount="indefinite"/><path d="M20,-2 L34,34 L22,28 L14,34Z" fill="#B48F48"/></g>
<rect x="-23" y="14" width="46" height="26" rx="9" fill="{INK}"/>
<circle cx="-11" cy="27" r="3.4" fill="{CORAL}"><animate attributeName="opacity" values="1;.25;1" dur="1.4s" repeatCount="indefinite"/></circle><circle cx="0" cy="27" r="3.4" fill="{CHAMP}"><animate attributeName="opacity" values="1;.25;1" dur="1.4s" begin=".25s" repeatCount="indefinite"/></circle><circle cx="11" cy="27" r="3.4" fill="{JADE2}"><animate attributeName="opacity" values="1;.25;1" dur="1.4s" begin=".5s" repeatCount="indefinite"/></circle>
</g></g>'''
    return body

def bubble(x, y, w, lines, tail="right", fill=INK, ink=IVORY, size=15, uid="b", cycle=16, tail_at=None):
    """Speech bubble with a typewriter reveal per line. Returns (markup, height)."""
    lh = size * 1.5; h = len(lines) * lh + 30
    ty = tail_at if tail_at is not None else h / 2
    if tail == "right": tl = f'M{x+w-1},{y+ty-10} L{x+w+16},{y+ty} L{x+w-1},{y+ty+10}Z'
    elif tail == "left": tl = f'M{x+1},{y+ty-10} L{x-16},{y+ty} L{x+1},{y+ty+10}Z'
    else: tl = f'M{x+(tail_at or w/2)-10},{y+h-1} L{x+(tail_at or w/2)},{y+h+16} L{x+(tail_at or w/2)+10},{y+h-1}Z'
    m = f'<g><animate attributeName="opacity" values="0;1;1" keyTimes="0;.03;1" dur="{cycle}s" repeatCount="indefinite"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}"/><path d="{tl}" fill="{fill}"/>'
    defs = ""
    for i, ln in enumerate(lines):
        tw = text_width(ln, SANS_M, size) + 6; a = .04 + i * .075; b = a + .06
        cid = f"{uid}c{i}"
        defs += f'<clipPath id="{cid}"><rect x="{x+16}" y="{y}" width="0" height="{h}"><animate attributeName="width" values="0;0;{tw:.0f};{tw:.0f}" keyTimes="0;{a:.3f};{b:.3f};1" dur="{cycle}s" repeatCount="indefinite"/></rect></clipPath>'
        m += T(ln, SANS_M, size, x + 16, y + 26 + i * lh, ink, clip_path=None) if False else f'<g clip-path="url(#{cid})">{T(ln, SANS_M, size, x + 16, y + 26 + i * lh, ink)}</g>'
    m += '</g>'
    return m, defs, h

def stop_header(path, n, title, sub, lines, pose="wave", mood="happy", total=6, desc=""):
    W, H = 1000, 250
    defs = MASCOT_DEFS + f'<linearGradient id="hbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FBF7EE"/><stop offset="1" stop-color="{PAPER}"/></linearGradient>'
    b = f'<rect width="{W}" height="{H}" fill="url(#hbg)"/><circle cx="880" cy="250" r="190" fill="{JADE}" opacity=".08"/><circle cx="930" cy="30" r="110" fill="{CHAMP}" opacity=".1"/>'
    b += label(f"stop {n} / {total}", 48, 56, CHAMP, 11.5, ls=2.6)
    for i in range(total): b += f'<rect x="{48+i*40}" y="70" width="32" height="5" rx="2.5" fill="{JADE if i < n else "#D8CDB5"}"/>'
    b += T(title, SERIF, 64, 46, 152, INK)
    b += para(sub, SANS, 14, 48, 192, 400, 22, MUTE_L)
    bm, bd, bh = bubble(512, 42, 258, lines, "right", INK, IVORY, 15, uid="sh", tail_at=64)
    defs += bd
    b += bm + mascot(872, 128, .8, pose, mood)
    write(path, svg(W, H, b, defs, title=f"Stop {n}: {title}", desc=desc or f"Vee says: {' '.join(lines)}"))
