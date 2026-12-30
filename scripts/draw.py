"""Tiny SVG kit. Text is drawn as outlines, because an SVG inside a README cannot load fonts."""
import base64
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TYPE = json.loads((ROOT / "scripts" / "type.json").read_text("utf-8"))
T = dict(bg="#070b16", text="#f6f9ff", soft="#a9b8d6", ice="#5fdcff", mint="#b4ffe2", blue="#3a62ff",
         warn="#ffb45e", line="#ffffff24", dim="#ffffff1c", glass="#050916")
PAD, R = 5, 22  # the clear margin makes the gaps between tiles, so tiles sit side by side with no white space


class Tile:
    def __init__(self, w, h, title, light, shade=(.12, .58, .92)):
        self.w, self.h, self.title = w, h, title
        self.body, self.css, self.defs, self.used = [], [], [], {}
        art = base64.b64encode((ROOT / "scripts" / "light" / f"{light}.webp").read_bytes()).decode()
        a, b, c = shade
        self.defs.append(f'<clipPath id="r"><rect x="{PAD}" y="{PAD}" width="{w - 2 * PAD}" height="{h - 2 * PAD}" rx="{R}"/></clipPath>'
                         f'<linearGradient id="sh" x2="0" y2="1"><stop offset="0" stop-color="{T["bg"]}" stop-opacity="{a}"/><stop offset=".5" stop-color="{T["bg"]}" stop-opacity="{b}"/><stop offset=".8" stop-color="{T["bg"]}" stop-opacity="{c}"/><stop offset="1" stop-color="{T["bg"]}" stop-opacity="{c}"/></linearGradient>'
                         f'<linearGradient id="ed" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".4" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity=".16"/></linearGradient>'
                         f'<filter id="gl" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="5"/></filter>')
        self.ground = (f'<g clip-path="url(#r)"><image href="data:image/webp;base64,{art}" x="{PAD}" y="{PAD}" width="{w - 2 * PAD}" height="{h - 2 * PAD}" preserveAspectRatio="xMidYMid slice"/>'
                       f'<rect width="{w}" height="{h}" fill="url(#sh)"/></g>')

    def add(self, s):
        self.body.append(s)

    def glass(self, x, y, w, h, r=14, o=.62):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{T["glass"]}" fill-opacity="{o}"/><rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="{r - .5}" fill="none" stroke="url(#ed)"/>')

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
                gid = f"{face[:2]}{ord(c)}"
                self.used[gid] = d
                out.append(f'<use href="#{gid}" x="{cx}"/>')
            cx += adv
        self.add(f'<g {extra}><g fill="{T.get(fill, fill)}" transform="translate({x:.1f} {y:.1f}) scale({k:.5f} {-k:.5f})">{"".join(out)}</g></g>')
        return x + w

    def wrap(self, x, y, s, size, maxw, lead=1.4, **kw):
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
        still = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
        edge = f'<rect x="{PAD + .5}" y="{PAD + .5}" width="{self.w - 2 * PAD - 1}" height="{self.h - 2 * PAD - 1}" rx="{R - .5}" fill="none" stroke="url(#ed)"/>'
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img">'
               f'<title>{self.title}</title><style>{"".join(self.css)}{still}</style><defs>{glyphs}{"".join(self.defs)}</defs>'
               f'{self.ground}{"".join(self.body)}{edge}</svg>')
        (ROOT / "assets" / f"{name}.svg").write_text(svg, "utf-8")
