"""Add orange boxes and text labels to captured screenshots (system Python + Pillow).

    python tools/blender/annotate.py week01 CAPTURE_DIR

Boxes are always paired with a text label, so colour is never the only signal.
Writes finished images to src/assets/screens/.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[2]
SCREENS = REPO / "src" / "assets" / "screens"
ORANGE = (255, 140, 0)
FONT = ImageFont.truetype("arialbd.ttf", 20)

# name: (source png, crop box or None, [(box, label, label position)])
WEEKS = {
    "week01": {
        "w01_interface": ("w01_interface", None, [
            ((6, 82, 1308, 810), "3D Viewport", (560, 440)),
            ((1320, 30, 1594, 180), "Outliner", (1400, 140)),
            ((1320, 190, 1594, 872), "Properties", (1395, 600)),
            ((6, 818, 1308, 874), "Timeline", (900, 832)),
        ]),
        "w01_units": ("w01_units", (1300, 180, 1600, 700), [
            ((52, 240, 292, 300), "Check these two", (110, 306)),
        ]),
        "w01_lantern_done": ("w01_lantern_done", None, [
            ((1044, 382, 1282, 462), "Dimensions", (1100, 470)),
            ((1320, 74, 1598, 182), "Parts parented inside PROPS", (1060, 190)),
            ((60, 148, 182, 236), "Statistics", (196, 200)),
        ]),
        "w01_first_run": ("w01_first_run", None, []),
    },
}


def label(draw, xy, text):
    x, y = xy
    l, t, r, b = draw.textbbox((x, y), text, font=FONT)
    draw.rectangle((l - 6, t - 4, r + 6, b + 4), fill=(20, 20, 20), outline=ORANGE, width=2)
    draw.text((x, y), text, font=FONT, fill=(255, 255, 255))


def main(week, src_dir):
    src_dir = Path(src_dir)
    for out_name, (src, crop, marks) in WEEKS[week].items():
        im = Image.open(src_dir / f"{src}.png").convert("RGB")
        if crop:
            im = im.crop(crop)
        d = ImageDraw.Draw(im)
        for box, text, pos in marks:
            d.rectangle(box, outline=ORANGE, width=4)
            label(d, pos, text)
        im.save(SCREENS / f"{out_name}.png", optimize=True)
        print("wrote", out_name)


if __name__ == "__main__":
    main(*sys.argv[1:3])
