"""Week 5 page figures from the build_week05.py renders (system Python + Pillow).

    python tools/templates/make_week05_figures.py RAW_DIR

Copies the piece renders into src/assets/screens/ and makes the labelled
camera-check sheet: every storyboard camera after the Week 5 greybox changes.
"""

import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[2]
SCREENS = REPO / "src" / "assets" / "screens"
RAW = Path(sys.argv[1])
FONT = ImageFont.truetype("arialbd.ttf", 22)

for name in ("door", "window", "room"):
    shutil.copy2(RAW / f"w05_{name}.png", SCREENS / f"w05_{name}.png")

W, H, GAP = 480, 270, 8
sheet = Image.new("RGB", (4 * W + 5 * GAP, 2 * H + 3 * GAP), "white")
d = ImageDraw.Draw(sheet)
for i in range(8):
    tile = Image.open(RAW / f"w05_check_{i + 1:02d}.png").convert("RGB").resize((W, H))
    x, y = GAP + (i % 4) * (W + GAP), GAP + (i // 4) * (H + GAP)
    sheet.paste(tile, (x, y))
    text = f"Shot {i + 1}"
    l, t, r, b = d.textbbox((x + 10, y + 8), text, font=FONT)
    d.rectangle((l - 6, t - 4, r + 6, b + 4), fill=(20, 20, 20))
    d.text((x + 10, y + 8), text, font=FONT, fill="white")
sheet.save(SCREENS / "w05_camera_check.png", optimize=True)
print("wrote w05 figures")
