"""Draws the project tiles. Each animation shows how that project actually works.
Amber is not proven yet, cyan and mint are proven. Run: python scripts/tiles.py"""
import math
import random

from draw import PAD, T, Tile

I, M, A, B, X, S = T["ice"], T["mint"], T["warn"], T["blue"], T["text"], T["soft"]


def chip(s, x, y, label, colour, cls="", size=13):
    w = s.width(label, size, "bold") + 34
    s.add(f'<g class="{cls}">')
    s.add(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="28" rx="14" fill="{T["glass"]}" fill-opacity=".86" stroke="{colour}" stroke-opacity=".7"/><circle cx="{x + 15}" cy="{y + 14}" r="4" fill="{colour}"/>')
    s.text(x + 25, y + 18.6, label, size, face="bold")
    s.add("</g>")
    return w


# every art function draws inside a 363 x 168 window


def lamplighter(s):
    rnd = random.Random(4)
    def flat(a, b):
        return " ".join(f"L{x} {118 + rnd.uniform(-4, 4):.1f}" for x in range(a, b, 7))
    for y in (42, 80, 118):
        s.add(f'<path d="M18 {y}H345" stroke="{T["dim"]}"/>')
    spike = "M126 118 L136 104 L144 110 L154 56 L162 78 L172 36 L182 64 L190 42 L200 82 L210 62 L220 102 L232 109 L246 118"
    s.defs.append(f'<linearGradient id="hot" x2="0" y2="1"><stop stop-color="{A}" stop-opacity=".5"/><stop offset="1" stop-color="{A}" stop-opacity="0"/></linearGradient>')
    s.add(f'<path d="M18 118 {flat(25, 126)} L126 118" fill="none" stroke="{I}" stroke-width="2.5" stroke-linejoin="round"/><path d="M246 118 {flat(253, 346)}" fill="none" stroke="{I}" stroke-width="2.5" stroke-linejoin="round"/>')
    s.add(f'<g class="sp"><path d="{spike}Z" fill="url(#hot)" class="r"/><path d="{spike}" fill="none" stroke="{A}" stroke-width="2.8" stroke-linejoin="round" vector-effect="non-scaling-stroke" class="r"/><path d="{spike}" fill="none" stroke="{I}" stroke-width="2.8" stroke-linejoin="round" vector-effect="non-scaling-stroke" class="b"/></g>')
    s.add(f'<g class="lamp"><circle r="22" fill="{I}" opacity=".25" filter="url(#gl)"/><circle r="6" fill="#fff"/></g>')
    s.text(18, 28, "latency", 12.5, fill="soft", face="mono")
    chip(s, 172, 11, "Fix holds on live traffic", M, "good", 11.5)
    s.css.append(".sp{transform-origin:186px 118px;animation:sp 7s infinite ease-in-out}@keyframes sp{0%,40%{transform:scaleY(1)}54%,90%{transform:scaleY(.06)}100%{transform:scaleY(1)}}"
                 ".r{animation:r 7s infinite}@keyframes r{0%,44%{opacity:1}54%,90%{opacity:0}100%{opacity:1}}.b{animation:b 7s infinite}@keyframes b{0%,44%{opacity:0}54%,90%{opacity:1}100%{opacity:0}}"
                 ".lamp{animation:lamp 7s infinite ease-in-out}@keyframes lamp{0%{transform:translate(24px,118px);opacity:0}7%{opacity:1}36%,56%{transform:translate(186px,118px);opacity:1}84%{transform:translate(340px,118px);opacity:1}90%,100%{transform:translate(340px,118px);opacity:0}}"
                 ".good{animation:good 7s infinite}@keyframes good{0%,58%{opacity:0}64%,92%{opacity:1}100%{opacity:0}}")


def sparkgate(s):
    # 150 seeded faults; the sweep catches every one
    for c in range(25):
        cells = "".join(f'<rect x="{22 + c * 13}" y="{48 + r * 13}" width="8.5" height="8.5" rx="2.5"/>' for r in range(6))
        s.add(f'<g class="f{c}" fill="{M}">{cells}</g>')
        p = 3.4 + c * 1.56  # the moment the sweep reaches this column
        s.css.append(f".f{c}{{animation:f{c} 7s infinite}}@keyframes f{c}{{0%,{p:.1f}%{{fill:{A}}}{p + 1.2:.1f}%{{fill:#fff}}{p + 4:.1f}%,92%{{fill:{M}}}97%,100%{{fill:{A}}}}}")
    s.add(f'<g class="sw"><rect x="-26" y="40" width="26" height="90" fill="url(#beam)"/><rect y="38" width="2.5" height="94" rx="1" fill="#fff"/></g>')
    s.defs.append(f'<linearGradient id="beam"><stop stop-color="{I}" stop-opacity="0"/><stop offset="1" stop-color="{I}" stop-opacity=".55"/></linearGradient>')
    s.text(22, 28, "150 seeded faults", 12.5, fill="soft", face="mono")
    s.text(342, 28, "all caught", 12.5, fill="mint", face="mono", anchor="end", extra='class="done"')
    s.text(22, 153, "upgrade", 12.5, fill="soft", face="mono")
    s.text(342, 153, "blocked", 12.5, fill="warn", face="mono", anchor="end", extra='class="done"')
    s.css.append(".sw{animation:sw 7s infinite linear}@keyframes sw{0%{transform:translateX(16px);opacity:0}3%{opacity:1}43%{transform:translateX(348px);opacity:1}46%,100%{transform:translateX(352px);opacity:0}}"
                 ".done{animation:done 7s infinite}@keyframes done{0%,46%{opacity:0}52%,88%{opacity:1}94%,100%{opacity:0}}")


def firedrill(s):
    way = "M96 122C128 122 128 52 164 52H214C250 52 250 122 276 122"
    s.add(f'<path d="M22 122H341" stroke="{T["line"]}" stroke-width="3" stroke-linecap="round"/><path d="{way}" fill="none" stroke="{B}" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>')
    s.text(189, 34, "rehearsal", 12.5, fill="soft", face="mono", anchor="middle")
    s.add(f'<circle class="boom" cx="189" cy="52" r="26" fill="{A}" filter="url(#gl)"/><g class="x" stroke="{A}" stroke-width="4.5" stroke-linecap="round"><path d="M180 43l18 18M198 43l-18 18"/></g>')
    s.add(f'<circle cx="96" cy="122" r="8" fill="{T["glass"]}" stroke="{I}" stroke-width="2.5"/>')
    s.add(f'<rect x="304" y="100" width="40" height="44" rx="10" fill="{T["glass"]}" stroke="{M}" stroke-width="2.5"/><path class="ok" d="M314 123l8 8 13-17" fill="none" stroke="{M}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    s.add(f'<circle class="ghost" r="7.5" fill="{A}"/><circle class="real" r="9" fill="#fff"/>')
    s.text(22, 153, "real payment", 12.5, fill="soft", face="mono")
    s.css.append(f'.ghost{{offset-path:path("{way}");offset-rotate:0deg;animation:gh 7s infinite ease-in-out}}@keyframes gh{{0%,12%{{offset-distance:0%;opacity:0}}14%{{opacity:1}}30%,40%{{offset-distance:49%;opacity:1}}56%{{offset-distance:100%;opacity:1}}58%,100%{{offset-distance:100%;opacity:0}}}}'
                 '.real{animation:re 7s infinite ease-in-out}@keyframes re{0%{transform:translate(24px,122px)}12%,58%{transform:translate(96px,122px)}76%,100%{transform:translate(290px,122px)}}'
                 '.x{transform-origin:189px 52px;animation:x 7s infinite}@keyframes x{0%,28%{transform:scale(0)}31%,40%{transform:scale(1)}44%,100%{transform:scale(0)}}.boom{animation:bo 7s infinite}@keyframes bo{0%,28%{opacity:0}31%{opacity:.8}44%,100%{opacity:0}}'
                 '.ok{animation:ok 7s infinite}@keyframes ok{0%,75%{opacity:0}78%,97%{opacity:1}100%{opacity:0}}')


def quern(s):
    # the real example and the real error from the project README
    code = [("pipeline", " credit_exposure {"), ("  from", " orders"), ("  join", " customers on customer_id = ..."), ("  group by", " region { exposure = sum(credit_limit) }")]
    z = 10.9
    for i, (k, rest) in enumerate(code):
        x = s.text(16, 31 + i * 21, k, z, fill="ice", face="mono")
        s.text(x, 31 + i * 21, rest, z, face="mono")
    cw = s.width("a", z, "mono")
    x0 = 16 + cw * len("  group by region { exposure = sum(")
    pts = " L".join(f"{x0 + i * 4:.1f} {100 + (2.4 if i % 2 else -1)}" for i in range(int(cw * len("credit_limit") / 4) + 1))
    s.add(f'<path class="sq" d="M{pts}" fill="none" stroke="{A}" stroke-width="2" stroke-linejoin="round"/>')
    s.add(f'<g class="err"><rect x="12" y="114" width="339" height="42" rx="9" fill="{A}" fill-opacity=".16" stroke="{A}" stroke-opacity=".6"/>')
    s.text(24, 132, "error[E0301]", 11.6, fill="warn", face="mono")
    s.text(24, 148, "sum would count the same values more than once", 11, face="med")
    s.add("</g>")
    s.css.append(".sq{stroke-dasharray:140;animation:sq 7s -3.2s infinite}@keyframes sq{0%,18%{stroke-dashoffset:140}34%,92%{stroke-dashoffset:0;opacity:1}100%{opacity:0;stroke-dashoffset:0}}"
                 ".err{animation:err 7s -3.2s infinite cubic-bezier(.2,.9,.3,1)}@keyframes err{0%,36%{opacity:0;transform:translateY(8px)}44%,92%{opacity:1;transform:none}100%{opacity:0}}")


def knotwatch(s):
    pts = [(182, 30), (276, 84), (182, 138), (88, 84)]
    for i, (x, y) in enumerate(pts):
        x2, y2 = pts[(i + 1) % 4]
        s.add(f'<path d="M{x} {y}L{x2} {y2}" stroke="{T["line"]}" stroke-width="3"/><path pathLength="1" class="e" style="animation-delay:{i * .7:.1f}s" d="M{x} {y}L{x2} {y2}" stroke="{A}" stroke-width="4" stroke-linecap="round"/>')
    s.add(f'<ellipse class="ring" cx="182" cy="84" rx="122" ry="72" fill="{I}" fill-opacity=".07" stroke="{I}" stroke-width="2.5"/>')
    for i, (x, y) in enumerate(pts):
        s.add(f'<rect x="{x - 21}" y="{y - 14}" width="42" height="28" rx="9" fill="{T["glass"]}" stroke="{X}" stroke-opacity=".75" stroke-width="1.8"/>')
        s.text(x, y + 4.5, f"T{i + 1}", 13, face="mono", anchor="middle")
    s.text(182, 88, "deadlock", 12.5, fill="ice", face="mono", anchor="middle", extra='class="ring2"')
    s.css.append(".e{stroke-dasharray:1 2;animation:e 7s infinite}@keyframes e{0%{stroke-dashoffset:1.05;opacity:1}10%,54%{stroke-dashoffset:0;opacity:1}62%,99%{stroke-dashoffset:0;opacity:0}100%{stroke-dashoffset:1.05;opacity:0}}"
                 ".ring{transform-origin:182px 84px;animation:ring 7s infinite ease-out}@keyframes ring{0%,40%{transform:scale(1.06);opacity:0}48%,88%{transform:scale(1);opacity:1}100%{transform:scale(1);opacity:0}}.ring2{animation:r2 7s infinite}@keyframes r2{0%,46%{opacity:0}52%,88%{opacity:1}100%{opacity:0}}")


def callward(s):
    for i in range(14):
        h = [18, 36, 60, 28, 78, 48, 22, 68, 40, 84, 34, 54, 24, 42][i]
        s.add(f'<rect class="w" style="animation-delay:-{(i * 7 % 11) * .13:.2f}s" x="{22 + i * 11}" y="{84 - h / 2}" width="6" height="{h}" rx="3" fill="{A}"/>')
    s.add('<g transform="translate(270 84)">')
    s.add(f'<circle r="26" fill="{I}" opacity=".5" filter="url(#gl)"/>')
    for i, r in enumerate((68, 53, 38, 23)):
        c = 2 * math.pi * r
        s.add(f'<circle r="{r}" fill="none" stroke="{T["line"]}" stroke-width="6"/><circle class="v" style="animation-duration:{18 - i * 3}s;animation-direction:{"reverse" if i % 2 else "normal"}" r="{r}" fill="none" stroke="{[B, I, I, M][i]}" stroke-width="6" stroke-linecap="round" stroke-dasharray="{c * [.62, .7, .78, .9][i]:.0f} {c:.0f}"/>')
    s.add('<circle r="8" fill="#fff"/></g>')
    s.css.append(".w{transform-box:fill-box;transform-origin:50% 50%;animation:w 1.3s infinite ease-in-out alternate}@keyframes w{from{transform:scaleY(.22)}to{transform:scaleY(1)}}.v{animation:v 18s infinite linear}@keyframes v{to{transform:rotate(360deg)}}")


def headroom(s, small=False):
    # two layers of four heads; one is pulled out and the answers lose their footing
    for r in range(2):
        for c in range(4):
            x, y, out = 18 + c * 51, 28 + r * 60, (r, c) == (0, 3)
            col = A if out else I
            cells = "".join(f'<rect x="{x + 6 + i % 3 * 11}" y="{y + 6 + i // 3 * 11}" width="8.5" height="8.5" rx="2" fill="{col}" opacity="{[.25, .9, .4, .6, .25, 1, .45, .75, .3][(i * (c + 2) + r) % 9]}"/>' for i in range(9))
            s.add(f'<g{" class=" + chr(34) + "pull" + chr(34) if out else ""}><rect x="{x}" y="{y}" width="43" height="43" rx="9" fill="{T["glass"]}" stroke="{col if out else "#ffffff44"}" stroke-width="1.8"/>{cells}</g>')
    for i in range(5):
        y = 34 + i * 23
        s.add(f'<rect x="256" y="{y}" width="90" height="10" rx="5" fill="{T["dim"]}"/><rect class="ok2" x="256" y="{y}" width="{[86, 89, 84, 88, 87][i]}" height="10" rx="5" fill="{M}"/><rect class="bad2" x="256" y="{y}" width="{[86, 22, 84, 34, 14][i]}" height="10" rx="5" fill="{A if i in (1, 3, 4) else M}"/>')
    s.text(18, 157, "attention heads", 12, fill="soft", face="mono")
    s.text(346, 157, "answers", 12, fill="soft", face="mono", anchor="end")
    s.css.append(".pull{animation:pull 7s infinite ease-in-out}@keyframes pull{0%,24%{transform:none}36%,72%{transform:translate(20px,-14px)}84%,100%{transform:none}}"
                 ".ok2{animation:o2 7s infinite}@keyframes o2{0%,34%{opacity:1}38%,78%{opacity:0}84%,100%{opacity:1}}.bad2{opacity:0;animation:b2 7s infinite}@keyframes b2{0%,34%{opacity:0}38%,78%{opacity:1}84%,100%{opacity:0}}")


def khetsat(s):
    # 45 seasons; the ones that fail are amber
    rnd, bad = random.Random(11), {6, 15, 22, 33, 40}
    s.defs.append(f'<linearGradient id="crop" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="140" y2="24"><stop stop-color="{B}"/><stop offset=".6" stop-color="{I}"/><stop offset="1" stop-color="{M}"/></linearGradient>')
    for i in range(45):
        h = rnd.uniform(18, 30) if i in bad else rnd.uniform(56, 112)
        s.add(f'<rect class="y" style="animation-delay:{i * .06:.2f}s" x="{18 + i * 7.35:.1f}" y="{138 - h:.0f}" width="5" height="{h:.0f}" rx="2.5" fill="{A if i in bad else "url(#crop)"}"/>')
    s.add(f'<path d="M18 98H347" stroke="#fff" stroke-width="1.5" stroke-dasharray="3 6" opacity=".7"/>')
    s.text(18, 157, "45 seasons", 12, fill="soft", face="mono")
    s.css.append(".y{transform-box:fill-box;transform-origin:50% 100%;animation:y 9s infinite cubic-bezier(.2,.8,.3,1)}@keyframes y{0%{transform:scaleY(0)}9%,92%{transform:scaleY(1)}100%{transform:scaleY(0)}}")


TILES = [
    ("lamplighter", "Lamplighter", "An on-call agent that fixes an outage, then proves the fix on live traffic.", "30 of 30 test runs, 0 wrong actions", lamplighter, 0),
    ("spark-gate", "Spark Gate", "A CI gate that blocks a model upgrade when your agent would behave worse.", "150 of 150 faults caught, 0 false alarms", sparkgate, 0),
    ("headroom", "Headroom", "Step inside a real transformer in XR and pull out one of its attention heads.", "All 1,000,000 possible inputs checked", headroom, 1),
    ("firedrill", "Firedrill", "An agent runtime that rehearses crash recovery before it sends a payment.", "51 crash tests, same end state every time", firedrill, 0),
    ("quern", "Quern", "A typed language for data pipelines, where data bugs are compile errors.", "84 tests, two back ends that must agree", quern, 0),
    ("khetsat", "KhetSat", "Replays crop rotations through NASA weather data and tells farmers which holds up.", "45 years replayed, in seven languages", khetsat, 1),
    ("knotwatch", "knotwatch", "Finds deadlocks on QNX OS 8.0, including ones that have not happened yet.", "Demo deadlock caught 1 second after it hit", knotwatch, 0),
    ("callward", "Callward", "Phone agents that learn from every attempt to con them.", "12 attack types replayed on each guard", callward, 0),
]

if __name__ == "__main__":
    for slug, name, line, proof, art, wide in TILES:
        for small in ((False, True) if wide else (True,)):
            title = f"{name}. {line} {proof}."
            if small:
                s = Tile(413, 330, title, slug + ("-small" if wide else ""))
                s.glass(PAD + 20, PAD + 20, 363, 168)
                s.add(f'<g transform="translate({PAD + 20} {PAD + 20})">')
                art(s)
                s.add("</g>")
                s.text(PAD + 21, 227, name, 25, face="bold")
                s.wrap(PAD + 21, 251, line, 14.8, 362, fill="soft")
                s.text(PAD + 21, 303, proof, 14.8, fill="mint", face="bold")
                s.save(slug + ("-small" if wide else ""))
            else:
                s = Tile(826, 310, title, slug, (.25, .42, .6))
                k = 1.24
                s.glass(PAD + 340, PAD + 46, 363 * k, 168 * k, 18)
                s.add(f'<g transform="translate({PAD + 340} {PAD + 46}) scale({k})">')
                art(s)
                s.add("</g>")
                s.text(PAD + 27, 118, name, 38, face="bold")
                y = s.wrap(PAD + 28, 150, line, 17, 280, fill="text")
                s.wrap(PAD + 28, y + 34, proof, 16, 280, fill="mint", face="bold")
                s.save(slug)
