"""Lays the name over the rendered light and saves the hero. python scripts/hero.py FRAMES_DIR"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

from draw import ROOT

FONT = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "scripts"
Z, PAD, R = 1.8, 5, 26


def build(name, w, h, crop, blocks):
    W, H = round(w * Z), round(h * Z)
    p = round(PAD * Z)
    mask = Image.new("L", (W * 2, H * 2))
    ImageDraw.Draw(mask).rounded_rectangle((p * 2, p * 2, (W - p) * 2, (H - p) * 2), R * Z * 2, fill=255)
    mask = mask.resize((W, H), Image.LANCZOS)
    top = Image.new("RGBA", (W, H))
    shade = Image.new("L", (W, H))
    px = shade.load()
    for y in range(H):                                    # quiet the light behind the words only
        for x in range(0, W):
            px[x, y] = int(150 * max(0, min(1, (y / H - .35) / .6)) * max(0, min(1, 1.25 - x / W)))
    top.paste((3, 6, 24, 255), (0, 0), shade)
    d = ImageDraw.Draw(top)
    for text, x, y, size, face, colour, anchor in blocks:
        d.text((x * Z, y * Z), text, font=ImageFont.truetype(str(FONT / f"{face}.ttf"), size * Z), fill=colour, anchor=anchor)
    edge = Image.new("L", (W * 2, H * 2))
    ImageDraw.Draw(edge).rounded_rectangle((p * 2 + 2, p * 2 + 2, (W - p) * 2 - 2, (H - p) * 2 - 2), R * Z * 2, outline=90, width=4)
    top.paste((255, 255, 255, 70), (0, 0), edge.resize((W, H), Image.LANCZOS))
    out = []
    for f in sorted(pathlib.Path(sys.argv[1]).glob("*.png")):
        im = Image.open(f).convert("RGB")
        a, b, c, e = crop
        im = im.crop((int(a * im.width), int(b * im.height), int(c * im.width), int(e * im.height))).resize((W, H), Image.LANCZOS).convert("RGBA")
        im.alpha_composite(top)
        im.putalpha(mask)
        out.append(im)
    out += out[-2:0:-1]                                   # there and back, so the loop has no jump
    out[18].save(ROOT / "assets" / f"{name}-still.webp", quality=88, method=6)
    out[0].save(ROOT / "assets" / f"{name}.webp", save_all=True, append_images=out[1:], duration=70, loop=0, quality=58, method=4)


ROLE, LINE = "Forward Deployed Engineer at Optum", "I build AI that has to prove its work before it acts."
build("hero", 826, 430, (.015, .02, .985, .98), [
    (ROLE, 39, 52, 18.5, "med", "#ffffffee", "ls"),
    ("Jayanth Dolai", 34, 343, 104, "bold", "#ffffff", "ls"), (LINE, 39, 386, 22.5, "med", "#ffffff", "ls")])
build("hero-small", 413, 440, (.40, .02, .88, .98), [
    (ROLE, 29, 48, 16.5, "med", "#ffffffee", "ls"),
    ("Jayanth", 26, 282, 78, "bold", "#ffffff", "ls"), ("Dolai", 26, 354, 78, "bold", "#ffffff", "ls"),
    ("I build AI that has to prove", 29, 388, 18, "med", "#ffffff", "ls"), ("its work before it acts.", 29, 412, 18, "med", "#ffffff", "ls")])
