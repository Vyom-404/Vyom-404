"""THE GATES — pick ONE topic (maths / logic / code), then answer five simple questions in a row.
Plays inside the README with nested click-to-reveal sections. A README cannot run code, so variety comes from:
(1) the player's topic choice, and (2) this script, which the workflow re-runs every couple of hours to draw a fresh
five questions per topic from a pool of ten and shuffle the wrong answers."""
import os, re, math, random, html, shutil
from kit import *
OUT = os.path.join(HERE, "..", "assets", "game")
README = os.path.join(HERE, "..", "README.md")
PER = 5
CORRECT_LAST = True   # keeps the board tidy: nothing is left dangling under the next question.  Set False to randomise the position.
PROFILE = "https://github.com/Vyom-404"
CATS = [("MATHS", BRASS), ("LOGIC", VERDIGRIS), ("CODE", CINNABAR)]
K = "MLC"

# (question, code-or-None, correct, [wrong, wrong], explanation)
POOL = {
"MATHS": [
 ("What is 7 x 8?", None, "56", ["54", "64"], "7 x 8 = 56."),
 ("What is 15% of 200?", None, "30", ["15", "25"], "10% of 200 is 20, 5% is 10, so 15% is 30."),
 ("What comes next?  2, 4, 8, 16, ...", None, "32", ["24", "30"], "Each number doubles, so 16 x 2 = 32."),
 ("What is binary 101 in decimal?", None, "5", ["3", "7"], "4 + 0 + 1 = 5."),
 ("If x + 7 = 19, what is x?", None, "12", ["11", "13"], "19 - 7 = 12."),
 ("What is the average of 4, 8 and 12?", None, "8", ["6", "10"], "(4 + 8 + 12) / 3 = 24 / 3 = 8."),
 ("What is 2 to the power of 10?", None, "1024", ["512", "2048"], "2^10 = 1024, the famous 'kilo' of computing."),
 ("What is the smallest prime number?", None, "2", ["0", "1"], "2 is the first (and only even) prime."),
 ("What is 100 / 4 + 5?", None, "30", ["20", "5"], "100 / 4 = 25, then + 5 = 30."),
 ("What is the perimeter of a square with side 6?", None, "24", ["12", "36"], "4 sides x 6 = 24."),
],
"LOGIC": [
 ("All cats are animals. Tom is a cat. So Tom is...", None, "an animal", ["a dog", "can't tell"], "If all cats are animals, every cat, including Tom, is one."),
 ("If it rains, the ground gets wet. The ground is dry. So...", None, "it did not rain", ["it rained", "can't tell"], "If it had rained the ground would be wet, so it did not rain."),
 ("What comes next?  A, C, E, G, ...", None, "I", ["H", "J"], "Every other letter: A C E G I."),
 ("Which is the odd one out?  2, 4, 6, 9", None, "9", ["2", "6"], "9 is the only odd number."),
 ("A bat and a ball cost 1.10 together. The bat costs 1.00 more than the ball. The ball costs...", None, "0.05", ["0.10", "0.15"], "Ball 0.05 + bat 1.05 = 1.10."),
 ("Which is heavier: 1 kg of iron or 1 kg of feathers?", None, "they weigh the same", ["iron", "feathers"], "Both are 1 kg."),
 ("How many months of the year have 28 days?", None, "all 12", ["just 1", "2"], "Every month has at least 28 days."),
 ("What is  TRUE AND FALSE ?", None, "FALSE", ["TRUE", "ERROR"], "AND needs both sides to be true."),
 ("What is  NOT (NOT TRUE) ?", None, "TRUE", ["FALSE", "NULL"], "Two negations cancel out."),
 ("If A > B and B > C, then...", None, "A > C", ["C > A", "A = C"], "Greater-than chains: A beats B, B beats C, so A beats C."),
],
"CODE": [
 ("What does this print?", "print(2 + 3 * 4)", "14", ["20", "24"], "Multiplication first: 3 * 4 = 12, then 2 + 12 = 14."),
 ("What does this print?", "for i in range(3): print(i)", "0 1 2", ["1 2 3", "0 1 2 3"], "range(3) counts 0, 1, 2."),
 ("Which data structure is LIFO (last in, first out)?", None, "a stack", ["a queue", "an array"], "A stack, like a pile of plates."),
 ("What is x at the end?", "x = 5\nx += 2", "7", ["52", "10"], "x += 2 means x = x + 2."),
 ("What does this print?", "print(len(\"code\"))", "4", ["3", "5"], "\"code\" has 4 characters."),
 ("In most languages, arrays start counting at...", None, "0", ["1", "-1"], "The first element sits at index 0."),
 ("Which keyword repeats code while a condition is true?", None, "while", ["if", "def"], "while loops until the condition turns false."),
 ("What does this print in Python?", "print(\"5\" + \"5\")", "55", ["10", "an error"], "Strings join together, so \"5\" + \"5\" = \"55\"."),
 ("What does this print?", "print(10 % 3)", "1", ["3", "0"], "% is the remainder: 10 = 3*3 + 1."),
 ("Which HTTP status code means 'page not found'?", None, "404", ["200", "500"], "404 Not Found."),
],
}
DEAD = ["Not quite. Off by one, maybe? Try another answer.", "Compile error: wrong answer. Try another.", "Segmentation fault. Pick again."]

def art(cat, col):
    x, y = 872, 124
    if cat == "MATHS":
        return (f'<circle cx="{x}" cy="{y}" r="62" fill="none" stroke="{col}" stroke-width="1.5" opacity=".6"/><circle cx="{x}" cy="{y}" r="38" fill="none" stroke="{col}" stroke-dasharray="3 6"/>'
                f'<g><animateTransform attributeName="transform" type="rotate" from="0 {x} {y}" to="360 {x} {y}" dur="9s" repeatCount="indefinite"/><path d="M{x},{y}L{x+62},{y}" stroke="{col}" stroke-width="2.4"/><circle cx="{x+62}" cy="{y}" r="5" fill="{BONE}"/></g>')
    if cat == "LOGIC":
        return (f'<circle cx="{x-24}" cy="{y}" r="44" fill="none" stroke="{col}" stroke-width="2"/><circle cx="{x+24}" cy="{y}" r="44" fill="none" stroke="{col}" stroke-width="2"/>'
                f'<path d="M{x},{y-37}A44,44 0 0 1 {x},{y+37}A44,44 0 0 1 {x},{y-37}Z" fill="{col}" opacity=".35"><animate attributeName="opacity" values=".15;.6;.15" dur="3s" repeatCount="indefinite"/></path>')
    return (f'<path d="M{x-30},{y-30}L{x-62},{y}L{x-30},{y+30} M{x+30},{y-30}L{x+62},{y}L{x+30},{y+30} M{x+8},{y-40}L{x-8},{y+40}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="{x+44}" y="{y+22}" width="14" height="22" fill="{BONE}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>')


def question_svg(ci, n, q):
    cat, col = CATS[ci]; text, code, ok, bad, expl = q
    W, H = 1000, 270
    b = art(cat, col) + label(f"question {n} / {PER} · {cat}", 56, 52, col)
    lines = wrap(text, SERIF, 32, 700)
    for j, ln in enumerate(lines): b += T(ln, SERIF, 32, 54, 106 + j * 40, BONE)
    if code:
        cl = code.split("\n"); top = 106 + len(lines) * 40 + 6; h = 22 + len(cl) * 28
        b += f'<rect x="56" y="{top}" width="640" height="{h}" fill="{BASALT3}"/><rect x="56" y="{top}" width="4" height="{h}" fill="{col}"/>'
        for j, ln in enumerate(cl): b += T(ln, MONO_M, 19, 78, top + 33 + j * 28, VERDIGRIS if cat == "CODE" else BONE)
    # progress pips
    for p in range(PER): b += f'<rect x="{56+p*34}" y="{H-44}" width="26" height="5" fill="{col if p < n else BASALT3}"/>'
    b += label("choose your answer below", 56, H - 18, BONE_DIM, 10) + frame_marks(W, H)
    write(f"{OUT}/q{K[ci]}{n}.svg", svg(W, H, b, title=f"Question {n}: {cat}", desc=text + (" " + code.replace("\n", "; ") if code else "")))

def explain_svg(ci, n, q):
    w, h = 700, 78
    ls = wrap(q[4], SERIF_I, 18, w - 60)
    b = (f'<rect width="8" height="{h}" fill="{VERDIGRIS}"/>' + label("correct", 26, 28, VERDIGRIS, 10)
         + "\n".join(T(l, SERIF_I, 18, 26, 54 + j * 22, BONE) for j, l in enumerate(ls)) + f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" fill="none" stroke="{BONE_DIM}" opacity=".4"/>')
    write(f"{OUT}/e{K[ci]}{n}.svg", svg(w, h, b, title="Correct", desc=q[4], bg=BASALT2, grain=False))

def picker_svg():
    W, H = 1000, 190
    b = label("choose your topic", 56, 56, BRASS) + T("PICK A", ANTON, 52, 54, 118, BONE, 2) + T("gate.", SERIF_I, 56, 56, 170, BONE_DIM)
    for k, (cat, col) in enumerate(CATS):
        x = 520 + k * 150
        b += (f'<path d="M{x},150V70A45,45 0 0 1 {x+90},70V150Z" fill="{BASALT3}" stroke="{col}" stroke-width="2"/>'
              f'<path d="M{x+14},150V72A31,31 0 0 1 {x+76},72V150Z" fill="{col}" opacity=".18"><animate attributeName="opacity" values=".08;.4;.08" dur="{3+k*.6:.1f}s" begin="{k*.5}s" repeatCount="indefinite"/></path>'
              + label(cat, x + 45, 174, col, 10.5, "middle"))
    b += frame_marks(W, H)
    write(f"{OUT}/picker.svg", svg(W, H, b, title="Pick a gate", desc="Choose a topic: maths, logic or code. Five questions each."))

def door_svg(ci):
    cat, col = CATS[ci]; W, H = 1000, 100
    b = (f'<rect x="1" y="1" width="{W-2}" height="{H-2}" fill="{BASALT2}" stroke="{col}" stroke-width="2"/>'
         f'<path d="M40,88V44A26,26 0 0 1 92,44V88Z" fill="{BASALT3}" stroke="{col}" stroke-width="2"/>'
         f'<path d="M50,88V46A16,16 0 0 1 82,46V88Z" fill="{col}" opacity=".25"><animate attributeName="opacity" values=".1;.5;.1" dur="2.6s" repeatCount="indefinite"/></path>'
         + label(f"gate {ci+1} · {PER} questions", 130, 36, col, 10.5) + T(cat, ANTON, 44, 128, 82, BONE, 3)
         + label("click to start  →", W - 40, 60, col, 12, "end")
         + f'<rect x="1" y="{H-5}" width="0" height="4" fill="{col}"><animate attributeName="width" values="0;{W-2};0" keyTimes="0;.5;1" dur="5s" begin="{ci*.8}s" repeatCount="indefinite"/></rect>')
    write(f"{OUT}/door{K[ci]}.svg", svg(W, H, b, title=f"Gate: {cat}", desc=f"Start the {cat} gate: {PER} questions", bg=BASALT2, grain=False))

def ans_svg(ci, n, k, text):
    cat, col = CATS[ci]; w, h = 520, 56
    size = 20
    while text_width(text, MONO_M, size, .5) > w - 150 and size > 12: size -= 1
    b = (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" fill="{BASALT3}" stroke="{col}" stroke-width="1.5" rx="4"/>'
         f'<rect x="1" y="1" width="46" height="{h-2}" fill="{col}" rx="4"/>' + T("ABC"[k], ANTON, 28, 24, 40, BASALT, 0, "middle")
         + T(text, MONO_M, size, 64, 36, BONE, .5) + label(f"Q{n}", w - 16, 34, BONE_DIM, 10, "end"))
    write(f"{OUT}/a{K[ci]}{n}{k}.svg", svg(w, h, b, title=f"Answer {'ABC'[k]}: {text}", desc=f"Answer {'ABC'[k]}: {text}", bg=BASALT2, grain=False))

def dead_svg(i):
    w, h = 520, 70
    b = (f'<rect width="8" height="{h}" fill="{CINNABAR}"/>' + label("not quite", 26, 28, CINNABAR, 10)
         + "\n".join(T(l, SERIF_I, 18, 26, 54 + j * 22, BONE) for j, l in enumerate(wrap(DEAD[i], SERIF_I, 18, w - 50)))
         + f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" fill="none" stroke="{BONE_DIM}" opacity=".4"/>')
    write(f"{OUT}/dead{i}.svg", svg(w, h, b, title="Wrong answer", desc=DEAD[i], bg=BASALT2, grain=False))

def done_svg(ci):
    cat, col = CATS[ci]; W, H = 1000, 250; b = ""
    for k in range(24):
        a_ = math.radians(-90 + (k - 11.5) * 7)
        b += f'<path d="M800,230L{800+380*math.cos(a_):.0f},{230+380*math.sin(a_):.0f}" stroke="{col}" stroke-width="2" opacity=".3"><animate attributeName="opacity" values=".08;.45;.08" dur="{3+k%4}s" begin="{k*.15:.1f}s" repeatCount="indefinite"/></path>'
    b += f'<path d="M730,240V150A70,70 0 0 1 870,150V240Z" fill="{BONE}"/><path d="M756,240V152A44,44 0 0 1 844,152V240Z" fill="{BASALT}"/>'
    b += label(f"{cat} gate cleared", 56, 54, col) + T("ALL FIVE", ANTON, 66, 54, 126, BONE, 3) + T("answered.", SERIF_I, 64, 56, 196, BRASS)
    b += frame_marks(W, H)
    write(f"{OUT}/done{K[ci]}.svg", svg(W, H, b, title=f"{cat} gate cleared", desc=f"You answered all {PER} {cat} questions correctly."))

def again_svg():
    w, h = 280, 60
    b = (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" fill="{BASALT}" stroke="{BRASS}" stroke-width="2"/>'
         f'<g transform="translate(34,30)"><g><animateTransform attributeName="transform" type="rotate" from="0" to="-360" dur="4s" repeatCount="indefinite"/>'
         f'<path d="M0,-11A11,11 0 1 1 -11,0" fill="none" stroke="{BRASS}" stroke-width="3"/><path d="M-17,-4L-11,6L-5,-4Z" fill="{BRASS}"/></g></g>'
         + T("PLAY AGAIN", MONO_M, 15, 64, 36, BONE, 3))
    write(f"{OUT}/again.svg", svg(w, h, b, title="Play again", desc="Play again", bg=BASALT, grain=False))

def main():
    shutil.rmtree(OUT, ignore_errors=True)
    rnd = random.SystemRandom()
    for i in range(3): dead_svg(i)
    picker_svg(); again_svg()
    qs = {}
    for ci, (cat, col) in enumerate(CATS):
        door_svg(ci); done_svg(ci)
        for n, idx in enumerate(rnd.sample(range(10), PER), 1):
            q = POOL[cat][idx]; qs[(ci, n)] = q
            question_svg(ci, n, q); explain_svg(ci, n, q)

    def chain(ci, n):
        if n > PER:
            return (f'<img src="assets/game/done{K[ci]}.svg" width="100%" alt="Gate cleared: all {PER} answered."/>\n'
                    f'<a href="{PROFILE}"><img src="assets/game/again.svg" width="280" alt="Play again"/></a>\n')
        text, code, ok, bad, expl = qs[(ci, n)]
        opts = [(w, False) for w in bad]; rnd.shuffle(opts)
        opts = opts + [(ok, True)] if CORRECT_LAST else (lambda o: (rnd.shuffle(o), o)[1])(opts + [(ok, True)])
        s = f'<img src="assets/game/q{K[ci]}{n}.svg" width="100%" alt="{html.escape(text + (" " + code.replace(chr(10), "; ") if code else ""), quote=True)}"/>\n'
        for k, (txt, good) in enumerate(opts):
            ans_svg(ci, n, k, txt)
            inner = (f'<img src="assets/game/e{K[ci]}{n}.svg" width="520" alt="Correct. {html.escape(expl, quote=True)}"/>\n' + chain(ci, n + 1)) if good \
                    else f'<img src="assets/game/dead{rnd.randrange(3)}.svg" width="520" alt="Not quite. Try another answer."/>'
            s += f'<details><summary><img src="assets/game/a{K[ci]}{n}{k}.svg" width="520" alt="Answer {"ABC"[k]}: {html.escape(txt, quote=True)}"/></summary>\n{inner}\n</details>\n'
        return s

    game = '<img src="assets/game/picker.svg" width="100%" alt="Pick a gate: maths, logic or code. Five questions each."/>\n'
    for ci, (cat, col) in enumerate(CATS):
        game += f'<details><summary><img src="assets/game/door{K[ci]}.svg" width="100%" alt="Start the {cat} gate"/></summary>\n{chain(ci, 1)}</details>\n'
    # the game block is left-aligned (closes the centred wrapper, then re-opens it) so every button lines up
    block = '<!--GATES:START-->\n</div>\n\n' + game + '\n<div align="center">\n<!--GATES:END-->'
    r = open(README).read()
    r = re.sub(r"<!--GATES:START-->.*?<!--GATES:END-->", lambda m: block, r, flags=re.S)
    open(README, "w").write(r)
    print("README game block:", round(len(block) / 1024), "KB")

if __name__ == "__main__": main()
