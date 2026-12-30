"""Draws the career tile and the two link buttons. Run: python scripts/panels.py"""
from draw import PAD, T, Tile

STEPS = [("2015", "NIT Trichy", "B.Tech, Computer Science"), ("2020", "Software Engineer", "Optum / UHG"),
         ("2025", "Senior Engineer", "Optum / UHG"), ("Now", "Forward Deployed", "Engineer, Optum / UHG")]
LINKS = [("portfolio", "Open my portfolio", "spark-gate"), ("linkedin", "Connect on LinkedIn", "callward")]


def career(small):
    s = Tile(413 if small else 826, 420 if small else 220, "Career: " + "; ".join(f"{a}, {b}, {c}" for a, b, c in STEPS) + ".",
             "career-small" if small else "career", (.45, .55, .7))
    P = [(PAD + 38, 66 + i * 96) for i in range(4)] if small else [(PAD + 38 + i * 199, 66) for i in range(4)]
    line = f"M{P[0][0]} {P[0][1]}{'V' if small else 'H'}{P[-1][1] if small else P[-1][0]}"
    s.defs.append(f'<linearGradient id="way" gradientUnits="userSpaceOnUse" x1="{P[0][0]}" y1="{P[0][1]}" x2="{P[-1][0]}" y2="{P[-1][1]}"><stop stop-color="{T["blue"]}"/><stop offset=".6" stop-color="{T["ice"]}"/><stop offset="1" stop-color="{T["mint"]}"/></linearGradient>')
    s.add(f'<path d="{line}" stroke="url(#way)" stroke-width="3"/><path class="run" pathLength="1" d="{line}" stroke="#fff" stroke-width="3" stroke-linecap="round"/>')
    for i, ((x, y), (a, b, c)) in enumerate(zip(P, STEPS)):
        now = i == 3
        if now:
            s.add(f'<circle class="live" cx="{x}" cy="{y}" r="10" fill="{T["mint"]}"/>')
        s.add(f'<circle cx="{x}" cy="{y}" r="10" fill="{T["mint"] if now else T["glass"]}" stroke="{[T["blue"], T["ice"], T["ice"], T["mint"]][i]}" stroke-width="3"/>')
        tx, ty = (x + 32, y + 2) if small else (x - 10, y + 52)
        s.text(tx, ty, b, 19 if small else 18.5, face="bold")
        s.text(tx, ty + 24, c, 14.6, fill="soft")
        s.text(413 - PAD - 24 if small else tx, y + 2 if small else ty + 52, a, 15.5, fill="mint" if now else "ice", face="mono", anchor="end" if small else "start")
    s.css.append(".run{stroke-dasharray:.12 1.2;stroke-dashoffset:.12;animation:run 5s infinite ease-in-out}@keyframes run{to{stroke-dashoffset:-1.05}}"
                 ".live{transform-box:fill-box;transform-origin:50% 50%;animation:live 2s infinite ease-out}@keyframes live{from{transform:scale(1);opacity:.7}to{transform:scale(2.6);opacity:0}}")
    s.save("career-small" if small else "career")


def button(slug, label, light):
    s = Tile(413, 82, label, light, (.05, .1, .15))
    s.text(PAD + 26, 48, label, 20, face="bold")
    x = 413 - PAD - 42
    s.add(f'<g class="go"><path d="M{x} 48l14-14M{x + 2} 34h12v12" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')
    s.css.append(".go{animation:go 3s infinite ease-in-out}@keyframes go{0%,60%,100%{transform:none}80%{transform:translate(4px,-4px)}}")
    s.save(slug)


if __name__ == "__main__":
    career(False)
    career(True)
    for link in LINKS:
        button(*link)
