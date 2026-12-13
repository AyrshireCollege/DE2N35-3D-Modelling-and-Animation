"""Week 7 page figures from the build_week07.py renders and gui_capture.py (system Python + Pillow).

    python tools/templates/make_week07_figures.py RAW_DIR CAPTURE_DIR

Makes: Week 5 greybox beside the Week 7 kit room (same camera), the room after
Parts B, C and E, the labelled kit sheet, the stair and set-dressing close-ups,
the eight-shot camera check, and the shaded + wireframe portfolio pair.
"""

import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[2]
SCREENS = REPO / "src" / "assets" / "screens"
RAW, CAP = Path(sys.argv[1]), Path(sys.argv[2])
FONT = ImageFont.truetype("arialbd.ttf", 24)
SMALL = ImageFont.truetype("arialbd.ttf", 20)
STATS = json.loads((REPO / "examples" / "last-light" / "stats.json").read_text())


def tag(d, xy, text, font=FONT):
    l, t, r, b = d.textbbox(xy, text, font=font)
    d.rectangle((l - 8, t - 5, r + 8, b + 5), fill=(20, 20, 20))
    d.text(xy, text, font=font, fill="white")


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


def height(im, h):
    return im.resize((round(im.width * h / im.height), h))


w5, w7 = STATS["week05"]["env_tris"], STATS["week07"]["final_env_tris"]
before = Image.open(RAW / "w07_room_w05.png").convert("RGB")
after = Image.open(RAW / "w07_room_E.png").convert("RGB")
strip([height(before, 540), height(after, 540)], [f"Week 5 greybox · {w5}", f"Week 7 kit · {w7}"], "w07_compare.png")

parts = [height(Image.open(RAW / f"w07_room_{p}.png").convert("RGB"), 360) for p in "BCE"]
strip(parts, ["After Part B: five pieces", "After Part C: the room", "After Part E: dressed"], "w07_progress.png")

# Kit sheet with each piece's name and triangle count under it
kit = Image.open(RAW / "w07_kit_sheet.png").convert("RGB")
spots = json.loads((RAW / "w07_kit_sheet.json").read_text())
wk = STATS["week07"]
counts = {"SM_kit_floor_1m": wk["partA_floor_tile"]["tris"], "SM_kit_wall_1m": wk["partA_wall"]["tris"],
          "SM_kit_wall_window_1m": wk["partB_window"]["tris"], "SM_kit_wall_door_2m": wk["partB_door"]["tris"],
          "SM_kit_corner": wk["partB_corner"]["tris"], "SM_stair": wk["stair"]["tris"],
          "SM_crate": wk["crate"]["tris"], "SM_barrel": wk["barrel"]["tris"], "SM_table": wk["table"]["tris"]}
short = {"SM_kit_floor_1m": "floor_1m", "SM_kit_wall_1m": "wall_1m", "SM_kit_wall_window_1m": "wall_window_1m",
         "SM_kit_wall_door_2m": "wall_door_2m", "SM_kit_corner": "corner", "SM_stair": "stair",
         "SM_crate": "crate", "SM_barrel": "barrel", "SM_table": "table"}
d = ImageDraw.Draw(kit)
for i, (name, (x, y)) in enumerate(spots.items()):
    text = f"{short[name]} · {counts[name]}"
    w = d.textbbox((0, 0), text, font=SMALL)[2]
    tag(d, (x - w // 2, y + (26 if i % 2 == 0 else 62)), text, SMALL)
kit.save(SCREENS / "w07_kit_sheet.png", optimize=True)

crop_to_subject(Image.open(RAW / "w07_stair.png"), pad=50).save(SCREENS / "w07_stair.png", optimize=True)
crop_to_subject(Image.open(RAW / "w07_props.png"), pad=50).save(SCREENS / "w07_props.png", optimize=True)

# Every storyboard camera (as Week 5)
W, H, GAP = 480, 270, 8
sheet = Image.new("RGB", (4 * W + 5 * GAP, 2 * H + 3 * GAP), "white")
d = ImageDraw.Draw(sheet)
for i in range(8):
    tile = Image.open(RAW / f"w07_check_{i + 1:02d}.png").convert("RGB").resize((W, H))
    x, y = GAP + (i % 4) * (W + GAP), GAP + (i // 4) * (H + GAP)
    sheet.paste(tile, (x, y))
    tag(d, (x + 10, y + 8), f"Shot {i + 1}", SMALL)
sheet.save(SCREENS / "w07_camera_check.png", optimize=True)

shaded = crop_to_subject(Image.open(CAP / "w07_shaded_render.png"), pad=50)
wire = crop_to_subject(Image.open(CAP / "w07_wire_render.png"), pad=50)
strip([height(shaded, 620), height(wire, 620)], ["Shaded", f"Wireframe · {w7} triangles"], "w07_portfolio.png")
print("wrote w07 figures")
