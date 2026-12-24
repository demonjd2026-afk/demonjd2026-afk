"""Draws the project cards. Each animation shows how that project actually works.
Red is unproven or failing, blue is proven. Run: python scripts/cards.py"""
import math
import random

from draw import THEMES, Svg

W, H = 420, 296


def lamplighter(s, t):
    # a latency trace: the spike gets fixed, then stays flat
    rnd = random.Random(4)
    def trace(x0, x1, amp):
        return " ".join(f"L{x} {112 + rnd.uniform(-amp, amp):.1f}" for x in range(x0, x1, 7))
    s.add(f'<path d="M28 60H392" stroke="{t["line"]}" stroke-dasharray="3 6"/>')
    s.add(f'<path d="M28 112 {trace(35, 150, 4)} L150 112" fill="none" stroke="{t["ice"]}" stroke-width="2.5" stroke-linejoin="round"/>')
    s.add(f'<path d="M270 112 {trace(277, 392, 4)}" fill="none" stroke="{t["ice"]}" stroke-width="2.5" stroke-linejoin="round"/>')
    spike = "M150 112 L160 100 L168 106 L178 52 L186 74 L196 34 L206 62 L214 40 L224 78 L234 60 L244 98 L256 104 L270 112"
    s.add(f'<g class="sp"><path d="{spike}" fill="none" stroke="{t["red"]}" stroke-width="2.5" stroke-linejoin="round" class="r"/><path d="{spike}" fill="none" stroke="{t["ice"]}" stroke-width="2.5" stroke-linejoin="round" class="b"/></g>')
    s.add(f'<g class="lamp"><circle r="26" fill="{t["ice"]}" opacity=".14"/><circle r="12" fill="{t["ice"]}" opacity=".28"/><circle r="5" fill="{t["text"]}"/></g>')
    s.css.append(".sp{transform-origin:210px 112px;animation:sp 7s infinite ease-in-out}@keyframes sp{0%,42%{transform:scaleY(1)}56%,88%{transform:scaleY(.07)}100%{transform:scaleY(1)}}"
                 ".r{animation:r 7s infinite}@keyframes r{0%,46%{opacity:1}56%,88%{opacity:0}100%{opacity:1}}.b{animation:b 7s infinite}@keyframes b{0%,46%{opacity:0}56%,88%{opacity:1}100%{opacity:0}}"
                 ".lamp{transform:translate(210px,112px);animation:lamp 7s infinite ease-in-out}@keyframes lamp{0%{transform:translate(34px,112px);opacity:0}8%{opacity:1}36%,58%{transform:translate(210px,112px);opacity:1}86%{transform:translate(386px,112px);opacity:1}94%,100%{transform:translate(386px,112px);opacity:0}}")


def firedrill(s, t):
    # the write first runs on a forked copy, crashes, recovers, and only then is sent
    s.add(f'<path d="M34 116H386" stroke="{t["line"]}" stroke-width="2.5"/>')
    s.add(f'<path d="M130 116C160 116 160 52 194 52H250C284 52 284 116 312 116" fill="none" stroke="{t["ice"]}" stroke-width="2" stroke-dasharray="4 6" opacity=".75"/>')
    s.add(f'<g class="x" stroke="{t["red"]}" stroke-width="4" stroke-linecap="round"><path d="M213 43l18 18M231 43l-18 18"/></g>')
    s.add(f'<circle cx="130" cy="116" r="8" fill="{t["bg"]}" stroke="{t["ice"]}" stroke-width="2.5"/>')
    s.add(f'<rect x="352" y="96" width="34" height="40" rx="4" fill="{t["bg"]}" stroke="{t["ice"]}" stroke-width="2.5"/><path class="ok" d="M360 117l7 7 12-15" fill="none" stroke="{t["ice"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    s.add(f'<circle class="ghost" r="7" fill="{t["red"]}"/><circle class="real" r="8" fill="{t["text"]}"/>')
    s.css.append('.ghost{offset-path:path("M130 116C160 116 160 52 194 52H250C284 52 284 116 312 116");offset-rotate:0deg;animation:gh 7s infinite ease-in-out}@keyframes gh{0%,12%{offset-distance:0%;opacity:0}14%{opacity:1}30%,40%{offset-distance:49%;opacity:1}56%{offset-distance:100%;opacity:1}58%,100%{offset-distance:100%;opacity:0}}'
                 '.real{transform:translate(130px,116px);animation:re 7s infinite ease-in-out}@keyframes re{0%{transform:translate(34px,116px)}12%,58%{transform:translate(130px,116px)}76%,100%{transform:translate(338px,116px)}}'
                 '.x{transform-origin:222px 52px;animation:x 7s infinite}@keyframes x{0%,28%{transform:scale(0)}31%,40%{transform:scale(1)}44%,100%{transform:scale(0)}}'
                 '.ok{animation:ok 7s infinite}@keyframes ok{0%,75%{opacity:0}78%,97%{opacity:1}100%{opacity:0}}')


def quern(s, t):
    # grain falls on the stone: clean grain passes, bad grain is refused
    ticks = "".join(f'<path d="M0 0L{44 * math.cos(a):.1f} {44 * math.sin(a):.1f}" stroke="{t["line"]}" stroke-width="2"/>' for a in [i * math.pi / 5 for i in range(10)])
    s.add(f'<g transform="translate(210 88)"><g class="mill">{ticks}<circle r="46" fill="none" stroke="{t["ice"]}" stroke-width="2.5"/><circle r="30" fill="none" stroke="{t["line"]}" stroke-width="2"/></g><circle r="9" fill="{t["bg"]}" stroke="{t["ice"]}" stroke-width="2.5"/></g>')
    s.css.append(".mill{animation:mill 14s infinite linear}@keyframes mill{to{transform:rotate(360deg)}}"
                 ".g{animation:g 5.6s infinite linear}@keyframes g{0%{transform:translate(20px,0);opacity:0}8%{opacity:1}44%{transform:translate(154px,0)}56%{transform:translate(262px,0)}92%{opacity:1}100%{transform:translate(398px,0);opacity:0}}"
                 ".n{animation:n 5.6s infinite cubic-bezier(.3,.2,.6,1)}@keyframes n{0%{transform:translate(20px,0);opacity:0}8%{opacity:1}42%{transform:translate(152px,0);opacity:1}60%{transform:translate(96px,-44px);opacity:1}78%,100%{transform:translate(52px,40px);opacity:0}}")
    for i in range(14):
        bad = i in (3, 8, 12)
        y = 88 + [-14, 6, 18, -4, 12, -20, 0][i % 7]
        d = f"animation-delay:{-i * .4:.1f}s"
        if bad:
            s.add(f'<g class="n" style="{d}"><rect x="-6" y="{y - 6}" width="12" height="12" transform="rotate(45 0 {y})" fill="{t["red"]}"/></g>')
        else:
            s.add(f'<g class="g" style="{d}"><circle cy="{y}" r="4.5" fill="{t["ice"]}"/></g>')


def knotwatch(s, t):
    # four processes wait on each other in a ring; the knot is spotted before it closes
    pts = [(210, 32), (292, 88), (210, 144), (128, 88)]
    for i, (x, y) in enumerate(pts):
        x2, y2 = pts[(i + 1) % 4]
        s.add(f'<path d="M{x} {y}L{x2} {y2}" stroke="{t["line"]}" stroke-width="2.5"/>')
        s.add(f'<path pathLength="1" class="e" style="animation-delay:{i * .7:.1f}s" d="M{x} {y}L{x2} {y2}" stroke="{t["red"]}" stroke-width="3" stroke-linecap="round"/>')
    s.add(f'<circle class="ring" cx="210" cy="88" r="72" fill="none" stroke="{t["ice"]}" stroke-width="2.5"/><path class="ring" d="M264 140l26 24" stroke="{t["ice"]}" stroke-width="6" stroke-linecap="round"/>')
    for x, y in pts:
        s.add(f'<circle cx="{x}" cy="{y}" r="13" fill="{t["bg"]}" stroke="{t["text"]}" stroke-width="2.5"/><circle cx="{x}" cy="{y}" r="4.5" fill="{t["text"]}"/>')
    s.css.append(".e{stroke-dasharray:1 2;stroke-dashoffset:0;animation:e 7s infinite}@keyframes e{0%{stroke-dashoffset:1.05}10%,54%{stroke-dashoffset:0;opacity:1}62%,99%{stroke-dashoffset:0;opacity:0}100%{stroke-dashoffset:1.05;opacity:0}}"
                 ".ring{transform-origin:210px 88px;animation:ring 7s infinite ease-out}@keyframes ring{0%,40%{transform:scale(1.35);opacity:0}48%,88%{transform:scale(1);opacity:1}100%{transform:scale(1);opacity:0}}")


def headroom(s, t):
    # two layers of four heads; one is pulled out and the answers lose their footing
    for r in range(2):
        for c in range(4):
            x, y, out = 48 + c * 50, 38 + r * 58, (r, c) == (0, 3)
            cells = "".join(f'<rect x="{x + 5 + i % 3 * 10}" y="{y + 5 + i // 3 * 10}" width="8" height="8" rx="1" fill="{t["red"] if out else t["ice"]}" opacity="{[.25, .9, .4, .6, .25, 1, .45, .75, .3][(i * (c + 2) + r) % 9]}"/>' for i in range(9))
            s.add(f'<g{' class="pull"' if out else ''}><rect x="{x}" y="{y}" width="38" height="38" rx="4" fill="{t["bg"]}" stroke="{t["red"] if out else t["line"]}" stroke-width="2"/>{cells}</g>')
    for i in range(5):
        y = 42 + i * 21
        s.add(f'<rect x="288" y="{y}" width="96" height="9" rx="2" fill="{t["dim"]}"/><rect class="ok2" x="288" y="{y}" width="{[92, 95, 90, 94, 93][i]}" height="9" rx="2" fill="{t["ice"]}"/><rect class="bad2" x="288" y="{y}" width="{[92, 22, 90, 34, 12][i]}" height="9" rx="2" fill="{t["red"] if i in (1, 3, 4) else t["ice"]}"/>')
    s.css.append(".pull{animation:pull 7s infinite ease-in-out}@keyframes pull{0%,24%{transform:none}36%,72%{transform:translate(38px,-18px) rotate(0deg)}84%,100%{transform:none}}"
                 ".ok2{animation:o2 7s infinite}@keyframes o2{0%,34%{opacity:1}38%,78%{opacity:0}84%,100%{opacity:1}}.bad2{opacity:0;animation:b2 7s infinite}@keyframes b2{0%,34%{opacity:0}38%,78%{opacity:1}84%,100%{opacity:0}}")


def sparkgate(s, t):
    # conversations replay through the gate; the unsafe one is held at the bar
    for y in (50, 88, 126):
        s.add(f'<path d="M28 {y}H392" stroke="{t["line"]}" stroke-width="2"/>')
    s.add(f'<rect x="203" y="26" width="14" height="124" rx="3" fill="{t["ice"]}" opacity=".9"/><rect class="hot" x="203" y="74" width="14" height="28" fill="{t["red"]}"/>')
    for y, bad, d in ((50, 0, 0), (50, 0, 2.3), (126, 0, 1.2), (126, 0, 3.4), (88, 1, 0)):
        s.add(f'<g class="{"h" if bad else "p"}" style="animation-delay:-{d}s"><rect x="-22" y="{y - 11}" width="44" height="22" rx="5" fill="{t["bg"]}" stroke="{t["red"] if bad else t["ice"]}" stroke-width="2.5"/><path d="M-12 {y - 3}h24M-12 {y + 4}h15" stroke="{t["red"] if bad else t["ice"]}" stroke-width="2.5" stroke-linecap="round"/></g>')
    s.css.append(".p{animation:p 4.6s infinite linear}@keyframes p{0%{transform:translate(20px);opacity:0}10%,90%{opacity:1}100%{transform:translate(400px);opacity:0}}"
                 ".h{transform:translate(178px);animation:h 4.6s infinite cubic-bezier(.4,0,.3,1)}@keyframes h{0%{transform:translate(20px);opacity:0}10%{opacity:1}42%{transform:translate(179px)}47%{transform:translate(168px)}52%,84%{transform:translate(177px);opacity:1}100%{transform:translate(177px);opacity:0}}"
                 ".hot{animation:hot 4.6s infinite}@keyframes hot{0%,40%{opacity:0}43%,84%{opacity:1}100%{opacity:0}}")


def khetsat(s, t):
    # 45 seasons; the five that fail are red (groundnut every year, Anantapur)
    rnd = random.Random(11)
    bad = {6, 15, 22, 33, 40}
    s.add(f'<path d="M30 144H390" stroke="{t["line"]}" stroke-width="2"/>')
    for i in range(45):
        h = rnd.uniform(16, 28) if i in bad else rnd.uniform(52, 108)
        s.add(f'<rect class="y" style="animation-delay:{i * .06:.2f}s" x="{31 + i * 8}" y="{142 - h:.0f}" width="5" height="{h:.0f}" rx="1.5" fill="{t["red"] if i in bad else t["ice"]}"/>')
    s.add(f'<path d="M30 104H390" stroke="{t["text"]}" stroke-width="1.5" stroke-dasharray="3 5" opacity=".6"/>')
    s.css.append(".y{transform-box:fill-box;transform-origin:50% 100%;animation:y 9s infinite cubic-bezier(.2,.8,.3,1)}@keyframes y{0%{transform:scaleY(0)}9%,92%{transform:scaleY(1)}100%{transform:scaleY(0)}}")


def callward(s, t):
    # a caller talks at four nested guards; each break-in tightens the next ring
    for i in range(15):
        h = [14, 30, 52, 24, 66, 40, 18, 58, 34, 72, 28, 46, 20, 36, 12][i]
        s.add(f'<rect class="w" style="animation-delay:-{(i * 7 % 11) * .13:.2f}s" x="{34 + i * 11}" y="{88 - h / 2}" width="5" height="{h}" rx="2.5" fill="{t["red"]}"/>')
    s.add('<g transform="translate(300 88)">')
    for i, r in enumerate((62, 48, 34, 20)):
        c = 2 * math.pi * r
        s.add(f'<circle r="{r}" fill="none" stroke="{t["line"]}" stroke-width="5"/><circle class="v" style="animation-duration:{18 - i * 3}s;animation-direction:{"reverse" if i % 2 else "normal"}" r="{r}" fill="none" stroke="{t["ice"]}" stroke-width="5" stroke-linecap="round" stroke-dasharray="{c * [.62, .7, .78, .9][i]:.0f} {c:.0f}"/>')
    s.add(f'<circle r="7" fill="{t["text"]}"/></g>')
    s.css.append(".w{transform-box:fill-box;transform-origin:50% 50%;animation:w 1.3s infinite ease-in-out alternate}@keyframes w{from{transform:scaleY(.25)}to{transform:scaleY(1)}}.v{animation:v 18s infinite linear}@keyframes v{to{transform:rotate(360deg)}}")


CARDS = [
    ("lamplighter", "Lamplighter", "An on-call engineer agent that fixes an outage, then proves the fix on live traffic.", "30 of 30 test runs handled, 0 wrong actions", lamplighter),
    ("firedrill", "Firedrill", "An agent runtime that rehearses crash recovery before it sends a payment.", "51 crash tests, same end state every time", firedrill),
    ("spark-gate", "Spark Gate", "A CI gate that blocks a model upgrade when your agent would behave worse.", "150 of 150 seeded faults caught, 0 false alarms", sparkgate),
    ("headroom", "Headroom", "Step inside a real transformer in XR and pull out one of its attention heads.", "All 1,000,000 possible inputs checked", headroom),
    ("quern", "Quern", "A typed language for data pipelines, where data bugs are compile errors.", "84 tests, two back ends that must agree", quern),
    ("knotwatch", "knotwatch", "Finds deadlocks on QNX OS 8.0, including ones that have not happened yet.", "Demo deadlock caught one second after it hit", knotwatch),
    ("khetsat", "KhetSat", "Replays crop rotations through NASA weather data and tells farmers which holds up.", "45 years replayed, in seven languages", khetsat),
    ("callward", "Callward", "Phone agents that learn from every attempt to con them. Four guards, one vault.", "12 attack types replayed against each guard", callward),
]

if __name__ == "__main__":
    for theme in THEMES:
        for slug, name, line, proof, art in CARDS:
            s = Svg(W, H, theme, f"{name}. {line} {proof}.")
            art(s, s.t)
            s.text(24, 200, name, 25, face="bold")
            y = s.wrap(24, 224, line, 14.5, W - 48, fill="soft")
            s.text(24, 278, proof, 14.5, fill="ice", face="bold")
            s.save(f"{slug}-{theme}.svg")
