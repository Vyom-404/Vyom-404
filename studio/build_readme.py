import os, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
A = "assets/term"
img = lambda p, alt, w="100%": f'<img src="{p}" width="{w}" alt="{alt}"/>'

def build(projects):
    key = lambda n, a: f'<a href="#{a}"><img src="{A}/key{n}.svg" width="126" alt="Key {n}: {a}"/></a>'
    keys = "\n".join(key(n, a) for n, a in [(1, "about"), (2, "projects"), (3, "stack"), (4, "ledger"), (5, "bloom"), (6, "exit")])
    proj = "\n\n".join(img(f"{A}/proj-{p['slug']}.svg", f"{p['name']}: {p['description']}") for p in projects)
    r = f'''<div align="center">

<a name="top"></a>
{img(A+"/hero.svg", "Vyom Gupta. A terminal boots, logs in and opens a tmux dashboard: pixel-art VYOM logo, neofetch summary (BITS Pilani; backend, full-stack, AI/ML, computer vision), live language bars and a scrolling log of real GitHub contributions.")}

<sub><code>$ ./tour --start</code> &nbsp;press a key to jump:</sub>

{keys}

<sub>psst: one session is not in the menu.</sub>

**Extras:** Matrix-rain dividers, plus a hidden session between Session 05 (bloom) and Session 06 (exit). It is not in the keycap menu; the small “psst” line is the only hint.

**Extra craziness:** `ls -a` reveals a `.secrets` folder. The session refuses `sudo make me a sandwich` and `rm -rf /`, then shares a programming fortune and a cow saying “ship it!”

<br/>

<a name="about"></a>
{img(A+"/about.svg", "man vyom: student, builder and tinkerer. I enjoy exploring how things work, experimenting with new technologies and turning ambitious ideas into working products. Education: BITS Pilani. Interests: software engineering, full-stack development, backend engineering, AI and machine learning, computer vision.")}

<a name="projects"></a>
{img(A+"/rain1.svg", "Session 02: projects")}

{proj}

<a name="stack"></a>
{img(A+"/rain2.svg", "Session 03: stack")}

{img(A+"/stack.svg", "Stack as a kubectl pod list: Java, JavaScript, Python, C++, HTML, CSS, React, Spring Boot, Node.js, Express, GSAP, MongoDB, PostgreSQL, MySQL, Docker, Kubernetes, Git, GitHub.")}

<a name="ledger"></a>
{img(A+"/rain3.svg", "Session 04: ledger")}

{img("assets/ledger/contributions.svg", "Public contribution calendar for the last year, from live GitHub data")}

{img("assets/ledger/languages.svg", "Primary language per repository", "49.2%")} {img("assets/ledger/streak.svg", "Contribution streak and last 30 days", "49.2%")}

<a name="bloom"></a>
{img(A+"/rain4.svg", "Session 05: bloom")}

{img("assets/bloom/bloom.svg", "A generative bloom grown from my last 30 days of public contributions. Every dot is a real day. A new one is regrown every two hours.")}

{img(A+"/rain6.svg", "Hidden session")}

{img(A+"/secret.svg", "Hidden easter-egg terminal: ls -a reveals a .secrets folder, sudo make me a sandwich and rm -rf / are refused, a programming fortune and a cow saying ship it.")}

<a name="exit"></a>
{img(A+"/rain5.svg", "Session 06: exit")}

{img(A+"/exit.svg", "Thanks for visiting. See you in the next commit. Connection to archive closed.")}

<br/>

<a href="https://github.com/Vyom-404">{img(A+"/btn-github.svg", "open github", "270")}</a>&nbsp;&nbsp;<a href="https://www.linkedin.com/in/vyom-gupta-448bb5321/">{img(A+"/btn-linkedin.svg", "open linkedin", "270")}</a>

<sub><a href="#top"><code>$ cd ~</code></a></sub>

</div>
'''
    open(os.path.join(ROOT, "README.md"), "w").write(r)

if __name__ == "__main__": build(json.load(open(os.path.join(ROOT, "projects.json"))))
