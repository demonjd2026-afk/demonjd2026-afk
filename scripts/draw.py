"""Tiny SVG kit. Text is drawn as outlines, because an SVG inside a README cannot load fonts."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TYPE = json.loads((ROOT / "scripts" / "type.json").read_text("utf-8"))

THEMES = {
    "dark": dict(bg="#0b1124", bg2="#111a36", line="#26325a", text="#eef5ff", soft="#a3b1d1",
                 ice="#6cc4ff", red="#ff4d64", dim="#2c3a66", halo=".55"),
    "light": dict(bg="#f1f5fc", bg2="#e3eaf7", line="#c4d0e8", text="#0e1836", soft="#4d5b7e",
                  ice="#1f5fdc", red="#dd2744", dim="#b9c6e2", halo=".25"),
}


class Svg:
    def __init__(self, w, h, theme, title):
        self.w, self.h, self.t, self.title = w, h, THEMES[theme], title
        self.body, self.css, self.defs, self.used = [], [], [], {}

    def add(self, s):
        self.body.append(s)

    def width(self, s, size, face="med"):
        f = TYPE[face]
        return sum(f["g"][c][0] for c in s) * size / f["upm"]

    def text(self, x, y, s, size, fill="text", face="med", anchor="start", extra=""):
        f, k = TYPE[face], size / TYPE[face]["upm"]
        w = self.width(s, size, face)
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        out, cx = [], 0
        for c in s:
            adv, d = f["g"][c]
            if d:
                gid = f"{face[0]}{ord(c)}"
                self.used[gid] = d
                out.append(f'<use href="#{gid}" x="{cx}"/>')
            cx += adv
        self.add(f'<g fill="{self.t.get(fill, fill)}" transform="translate({x:.1f} {y:.1f}) scale({k:.5f} {-k:.5f})" {extra}>{"".join(out)}</g>')
        return x + w

    def wrap(self, x, y, s, size, maxw, lead=1.36, **kw):
        line = ""
        for word in s.split():
            test = f"{line} {word}".strip()
            if line and self.width(test, size, kw.get("face", "med")) > maxw:
                self.text(x, y, line, size, **kw)
                y, line = y + size * lead, word
            else:
                line = test
        self.text(x, y, line, size, **kw)
        return y

    def save(self, name):
        glyphs = "".join(f'<path id="{k}" d="{d}"/>' for k, d in self.used.items())
        t = self.t
        css = "".join(self.css)
        still = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img">'
               f'<title>{self.title}</title><style>{css}{still}</style>'
               f'<defs>{glyphs}{"".join(self.defs)}<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg2"]}"/><stop offset="1" stop-color="{t["bg"]}"/></linearGradient></defs>'
               f'<rect width="{self.w}" height="{self.h}" rx="10" fill="url(#bg)"/>{"".join(self.body)}</svg>')
        (ROOT / "assets" / name).write_text(svg, "utf-8")
