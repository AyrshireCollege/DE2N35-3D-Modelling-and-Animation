"""Week 6 page figures from the build_week06.py renders and gui_capture.py (system Python + Pillow).

    python tools/templates/make_week06_figures.py RAW_DIR CAPTURE_DIR

Copies the lantern renders into src/assets/screens/ and makes three labelled
figures: the modifier stack on the base (three steps), Week 1 beside Week 6,
and the finished lantern beside its wireframe (the portfolio pair).
"""

import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[2]
SCREENS = REPO / "src" / "assets" / "screens"
RAW, CAP = Path(sys.argv[1]), Path(sys.argv[2])
FONT = ImageFont.truetype("arialbd.ttf", 24)


def tag(d, xy, text):
    l, t, r, b = d.textbbox(xy, text, font=FONT)
    d.rectangle((l - 8, t - 5, r + 8, b + 5), fill=(20, 20, 20))
    d.text(xy, text, font=FONT, fill="white")


def strip(tiles, labels, out, gap=8):
    w = sum(t.width for t in tiles) + gap * (len(tiles) + 1)
    h = max(t.height for t in tiles) + 2 * gap
    sheet = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(sheet)
    x = gap
    for t, text in zip(tiles, labels):
        sheet.paste(t, (x, gap))
        tag(d, (x + 14, gap + 12), text)
        x += t.width + gap
    sheet.save(SCREENS / out, optimize=True)


def crop_to_subject(im, pad=40, bg=None):
    """Crop a render to the non-background area plus padding."""
    rgb = im.convert("RGB")
    bg = bg or rgb.getpixel((2, 2))
    px = rgb.load()
    xs, ys = [], []
    for y in range(0, rgb.height, 2):
        for x in range(0, rgb.width, 2):
            if sum(abs(a - b) for a, b in zip(px[x, y], bg)) > 24:
                xs.append(x)
                ys.append(y)
    box = (max(min(xs) - pad, 0), max(min(ys) - pad, 0), min(max(xs) + pad, rgb.width), min(max(ys) + pad, rgb.height))
    return rgb.crop(box)


for name in ("bars", "roof_under", "handle", "candle"):
    shutil.copy2(RAW / f"w06_{name}.png", SCREENS / f"w06_{name}.png")

stack = [crop_to_subject(Image.open(RAW / f"w06_stack_{i}.png"), pad=60) for i in (1, 2, 3)]
hh = max(t.height for t in stack)
stack = [t.resize((round(t.width * 420 / hh), round(t.height * 420 / hh))) for t in stack]
strip(stack, ["1  Base mesh: 60", "2  + Bevel: 124", "3  + Smooth by Angle: 124"], "w06_stack.png")

pair = [crop_to_subject(Image.open(RAW / f"w06_compare_{v}.png")) for v in ("v001", "v002")]
hh = max(p.height for p in pair)
pair = [p.resize((round(p.width * hh / p.height), hh)) for p in pair]
strip(pair, ["Week 1 · 604", "Week 6 · 708"], "w06_compare.png")

shaded = crop_to_subject(Image.open(RAW / "w06_lantern_done.png"), pad=70)
wire = crop_to_subject(Image.open(CAP / "w06_wire_render.png"), pad=70)
hh = 720
shaded = shaded.resize((round(shaded.width * hh / shaded.height), hh))
wire = wire.resize((round(wire.width * hh / wire.height), hh))
strip([shaded, wire], ["Shaded", "Wireframe · 708 triangles"], "w06_portfolio.png")
print("wrote w06 figures")
