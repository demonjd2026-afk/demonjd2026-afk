"""Draws the career line and the link buttons. Run: python scripts/panels.py"""
from draw import THEMES, Svg

STEPS = [("2015", "NIT Trichy", "B.Tech, Computer Science"), ("2020", "Software Engineer", "Optum / UHG"),
         ("2025", "Senior Engineer", "Optum / UHG"), ("2026", "Forward Deployed", "Engineer, Optum / UHG")]
LINKS = [("site", "Open my portfolio", 1), ("linkedin", "Connect on LinkedIn", 0)]


def career(theme, small):
    W, H = (420, 372) if small else (836, 190)
    s = Svg(W, H, theme, "Career: " + "; ".join(f"{a}, {b}, {c}" for a, b, c in STEPS) + ".")
    t = s.t
    if small:
        P = [(40, 50 + i * 86) for i in range(4)]
        line = f"M40 50V{P[-1][1]}"
    else:
        P = [(40 + i * 202, 60) for i in range(4)]
        line = f"M40 60H{P[-1][0]}"
    s.add(f'<path d="{line}" stroke="{t["line"]}" stroke-width="3"/><path class="run" pathLength="1" d="{line}" stroke="{t["ice"]}" stroke-width="3" stroke-linecap="round"/>')
    for i, ((x, y), (a, b, c)) in enumerate(zip(P, STEPS)):
        now = i == 3
        if now:
            s.add(f'<circle class="live" cx="{x}" cy="{y}" r="9" fill="{t["red"]}"/>')
        s.add(f'<circle cx="{x}" cy="{y}" r="9" fill="{t["red"] if now else t["bg"]}" stroke="{t["red"] if now else t["ice"]}" stroke-width="3"/>')
        tx, ty = (x + 34, y + 1) if small else (x - 9, y + 48)
        s.text(tx, ty, b, 18 if small else 17, face="bold")
        s.text(tx, ty + 23, c, 14.5, fill="soft")
        yr = "Live now" if now else a
        if small:
            s.text(W - 24, y + 1, yr, 15, fill="red" if now else "ice", face="bold", anchor="end")
        else:
            s.text(tx, ty + 50, yr, 15, fill="red" if now else "ice", face="bold")
    s.css.append(".run{stroke-dasharray:.16 1;stroke-dashoffset:.16;animation:run 6s infinite ease-in-out}@keyframes run{to{stroke-dashoffset:-1}}"
                 ".live{transform-box:fill-box;transform-origin:50% 50%;animation:live 2s infinite ease-out}@keyframes live{from{transform:scale(1);opacity:.7}to{transform:scale(2.7);opacity:0}}")
    s.save(f"career{'-small' if small else ''}-{theme}.svg")


def button(theme, slug, label, solid):
    t = THEMES[theme]
    s = Svg(260, 52, theme, label)
    if solid:
        s.add(f'<rect width="260" height="52" rx="10" fill="{t["ice"]}"/>')
    else:
        s.add(f'<rect x="1" y="1" width="258" height="50" rx="9" fill="none" stroke="{t["ice"]}" stroke-width="2"/>')
    s.text(130, 32, label, 17, fill=("#071022" if theme == "dark" else "#ffffff") if solid else "text", face="bold", anchor="middle")
    s.save(f"link-{slug}-{theme}.svg")


if __name__ == "__main__":
    for theme in THEMES:
        career(theme, False)
        career(theme, True)
        for link in LINKS:
            button(theme, *link)
