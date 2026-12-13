"""Lay out the Week 3 Last Light storyboard, reference sheets and diagrams.

    python tools/templates/make_week03_sheets.py RAW_DIR

RAW_DIR holds the renders from build_week03.py (board_NN, turn_*, lantern_*,
room_*, size_*). Writes A4 sheets (150 dpi) to public/examples/ for download
and page-sized copies to src/assets/screens/. Every measurement printed on a
sheet is a value the build set or measured; the pixel scales follow from the
orthographic scales in build_week03.py.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[2]
RAW = Path(sys.argv[1])
EXAMPLES = REPO / "public" / "examples"
SCREENS = REPO / "src" / "assets" / "screens"
EXAMPLES.mkdir(parents=True, exist_ok=True)

INK = (25, 25, 25)
GUIDE = (0, 110, 160)
ORANGE = (230, 110, 0)
PAPER = (255, 255, 255)


def font(size, bold=False):
    return ImageFont.truetype("arialbd.ttf" if bold else "arial.ttf", size)


def on_white(path):
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, PAPER + (255,))
    bg.alpha_composite(im)
    return bg.convert("RGB")


def title_block(d, w, title, sub):
    d.text((60, 50), title, font=font(44, True), fill=INK)
    d.text((60, 108), sub, font=font(24), fill=(80, 80, 80))
    d.line((60, 150, w - 60, 150), fill=INK, width=3)


def footer(d, w, h, text):
    d.line((60, h - 80, w - 60, h - 80), fill=INK, width=2)
    d.text((60, h - 66), text, font=font(20), fill=(80, 80, 80))


def arrow(d, a, b, width=6, fill=ORANGE, head=22):
    import math
    d.line((a, b), fill=fill, width=width)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (-0.45, 0.45):
        d.line((b, (b[0] - head * math.cos(ang + s), b[1] - head * math.sin(ang + s))), fill=fill, width=width)


def dim_h(d, x1, x2, y, text, f=None):
    """Horizontal dimension line with end ticks and a centred label."""
    f = f or font(22)
    d.line((x1, y, x2, y), fill=INK, width=2)
    for x in (x1, x2):
        d.line((x, y - 12, x, y + 12), fill=INK, width=2)
    tw = d.textlength(text, font=f)
    d.rectangle(((x1 + x2 - tw) / 2 - 6, y - 16, (x1 + x2 + tw) / 2 + 6, y + 14), fill=PAPER)
    d.text(((x1 + x2 - tw) / 2, y - 14), text, font=f, fill=INK)


def dim_v(d, x, y1, y2, text, f=None):
    f = f or font(22)
    d.line((x, y1, x, y2), fill=INK, width=2)
    for y in (y1, y2):
        d.line((x - 12, y, x + 12, y), fill=INK, width=2)
    d.text((x + 16, (y1 + y2) / 2 - 12), text, font=f, fill=INK)


# --- Storyboard (A4 landscape) ------------------------------------------------------
BOARD = [
    (1, "0:00–0:03", "3 s", "Wide · 24 mm", "Dark room. The door creaks open.", "PUSH IN"),
    (2, "0:03–0:05", "2 s", "Medium · 50 mm", "The keeper appears in the doorway.", None),
    (3, "0:05–0:09", "4 s", "High angle, medium wide · 35 mm", "The keeper steps in and looks round.", None),
    (4, "0:09–0:12", "3 s", "Over the shoulder · 24 mm", "The keeper spots the lantern.", None),
    (5, "0:12–0:15", "3 s", "Medium · 50 mm", "The keeper walks to the table.", None),
    (6, "0:15–0:18", "3 s", "Close-up · 85 mm", "A hand lifts the dusty lantern.", None),
    (7, "0:18–0:25", "7 s", "Wide · 24 mm", "It lights. Warm light fills the room.", "PULL BACK"),
    (8, "0:25–0:30", "5 s", "Low angle · 24 mm", "Up the stair into darkness. Title.", "TILT UP"),
]


def mark_move(d, box, move):
    l, t, r, b = box
    cx, cy = (l + r) / 2, (t + b) / 2
    if move == "PUSH IN":
        for sx, sy in ((l + 30, t + 30), (r - 30, t + 30), (l + 30, b - 30), (r - 30, b - 30)):
            arrow(d, (sx, sy), (sx + (cx - sx) * 0.22, sy + (cy - sy) * 0.22), width=5, head=16)
    elif move == "PULL BACK":
        for sx, sy in ((l + 30, t + 30), (r - 30, t + 30), (l + 30, b - 30), (r - 30, b - 30)):
            arrow(d, (sx + (cx - sx) * 0.22, sy + (cy - sy) * 0.22), (sx, sy), width=5, head=16)
    elif move == "TILT UP":
        arrow(d, (r - 40, b - 30), (r - 40, t + 40), width=5, head=16)
    f = font(20, True)
    tw = d.textlength(move, font=f)
    mx = (l + r - tw) / 2
    d.rectangle((mx - 6, b - 36, mx + tw + 6, b - 8), fill=ORANGE)
    d.text((mx, b - 33), move, font=f, fill=PAPER)


def storyboard():
    W, H = 1754, 1240
    sheet = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(sheet)
    title_block(d, W, "Last Light · Storyboard v001",
                "Announcement teaser · 30 s · 720 frames at 24 fps · 8 shots · 3D greybox frames from Blender 5.3")
    pw, ph = 380, 214
    for i, (n, tc, length, kind, action, move) in enumerate(BOARD):
        col, row = i % 4, i // 4
        x = 60 + col * (pw + 34)
        y = 180 + row * (ph + 290)
        frame = Image.open(RAW / f"board_{n:02d}.png").convert("RGB").resize((pw, ph))
        sheet.paste(frame, (x, y))
        d.rectangle((x - 1, y - 1, x + pw, y + ph), outline=INK, width=3)
        if move:
            mark_move(d, (x, y, x + pw, y + ph), move)
        if n == 8:
            d.text((x + 18, y + 18), "LAST LIGHT", font=font(34, True), fill=PAPER)
            d.text((x + 20, y + 60), "Wishlist now", font=font(18), fill=PAPER)
        d.text((x, y + ph + 12), f"Shot {n}", font=font(26, True), fill=INK)
        d.text((x + 120, y + ph + 16), f"{tc}  ({length})", font=font(21), fill=INK)
        d.text((x, y + ph + 50), kind, font=font(21, True), fill=(60, 60, 60))
        d.text((x, y + ph + 82), action, font=font(21), fill=INK)
        for k in range(3):  # ruled lines for sound / notes, as on the template
            d.line((x, y + ph + 132 + k * 34, x + pw, y + ph + 132 + k * 34), fill=(200, 200, 200), width=1)
        d.text((x, y + ph + 108), "Sound:", font=font(18), fill=(120, 120, 120))
    footer(d, W, H, "Orange arrows and labels show camera moves. Beats: hook 1–2 · hero 3–4 · key object 5–6 · reveal 7 · title 8.")
    sheet.save(EXAMPLES / "LastLight_Storyboard_v001.png", optimize=True)
    sheet.save(SCREENS / "w03_storyboard.png", optimize=True)


# --- Keeper turnaround (A4 portrait) ------------------------------------------------
def keeper_sheet():
    W, H = 1240, 1754
    sheet = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(sheet)
    title_block(d, W, "Last Light · Keeper turnaround v001", "Character reference · front and side · orthographic")
    # renders: 2 m across 1080 px (540 px per m), camera at z 0.8 m -> row 540
    PXM = 540

    def row(z):
        return 540 - (z - 0.8) * PXM

    crop_top, crop_bot = row(1.75), row(-0.05)
    tiles = []
    for name in ("front", "side"):
        im = on_white(RAW / f"turn_{name}.png").crop((300, int(crop_top), 780, int(crop_bot)))
        tiles.append(im)
    # Same-scale front and side images, ready to load as Blender reference images (Week 8).
    for name, im in zip(("front", "side"), tiles):
        im.save(EXAMPLES / f"LastLight_Ref_Keeper_{name}.png", optimize=True)
    y0, xs = 300, (60, 560)
    for x, im, label in zip(xs, tiles, ("FRONT", "SIDE (facing left)")):
        sheet.paste(im, (x, y0))
        d.text((x + 10, y0 - 50), label, font=font(26, True), fill=INK)

    def sy(z):
        return y0 + (row(z) - crop_top)

    GUIDES = [(1.60, "top of hat 1.60 m"), (1.37, "hat brim 1.37 m"), (1.25, "shoulders 1.25 m"),
              (1.05, "chin 1.05 m"), (0.30, "coat hem 0.30 m"), (0.0, "ground 0 m")]
    for z, text in GUIDES:
        y = sy(z)
        for xx in range(60, 1180, 24):
            d.line((xx, y, xx + 12, y), fill=GUIDE, width=2)
        d.text((1180 - d.textlength(text, font=font(20)), y - 26), text, font=font(20), fill=GUIDE)
    # widths (front view): coat hem 0.66 m, arms 0.815 m (measured)
    cx = xs[0] + 240
    dim_h(d, cx - 0.33 * PXM, cx + 0.33 * PXM, sy(0) + 70, "coat 0.66 m")
    dim_h(d, cx - 0.4075 * PXM, cx + 0.4075 * PXM, sy(0) + 130, "overall 0.82 m")
    d.text((60, sy(0) + 190), "Height 1.6 m · 196 triangles in the blockout · origin on the floor between the feet",
           font=font(22), fill=INK)
    d.text((60, sy(0) + 226), "Shapes: B’s square head and hat (steady, reliable) + a flared coat (C’s outline).",
           font=font(22), fill=INK)
    # scale bar
    d.rectangle((120, H - 150, 120 + PXM // 2, H - 136), fill=INK)
    d.text((120 + PXM // 2 + 14, H - 158), "0.5 m", font=font(22), fill=INK)
    footer(d, W, H, "Guide lines line up across both views: anything on a line is the same height in front and side.")
    sheet.save(EXAMPLES / "LastLight_Ref_Keeper_v001.png", optimize=True)
    sheet.save(SCREENS / "w03_ref_keeper.png", optimize=True)


# --- Lantern prop sheet --------------------------------------------------------------
def lantern_sheet():
    W, H = 1240, 1754
    sheet = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(sheet)
    title_block(d, W, "Last Light · Lantern (hero prop) v001", "Prop reference · front, side and top · orthographic")
    # renders: 0.4 m across 1080 px (2700 px per m); scaled by 0.5 on the sheet -> 1350 px per m
    PXM = 1350
    views = {}
    for name in ("front", "side", "top"):
        views[name] = on_white(RAW / f"lantern_{name}.png").resize((540, 540))
    y0 = 260
    sheet.paste(views["front"], (80, y0))
    sheet.paste(views["side"], (640, y0))
    sheet.paste(views["top"], (360, 980))
    for (x, y), label in (((90, y0 - 40), "FRONT"), ((650, y0 - 40), "SIDE"), ((370, 940), "TOP")):
        d.text((x, y), label, font=font(26, True), fill=INK)
    # front view: camera z 0.175 at row 270 of the 540 tile; floor at z 0
    floor = y0 + 270 + 0.175 * PXM
    top = floor - 0.35 * PXM
    dim_v(d, 80 + 270 + 0.12 * PXM, top, floor, "0.35 m")
    dim_h(d, 80 + 270 - 0.085 * PXM, 80 + 270 + 0.085 * PXM, floor + 40, "0.17 m (roof)")
    dim_h(d, 80 + 270 - 0.08 * PXM, 80 + 270 + 0.08 * PXM, floor + 90, "0.16 m (base)")
    notes = ["604 triangles (Week 1 blockout) · hero-prop budget: aim 300–800, never over 1,000",
             "Origin on the floor at the centre of the base",
             "Parts: base, glass, 4 bars, roof, knob, ring handle"]
    for i, n in enumerate(notes):
        d.text((80, 1560 + i * 36), n, font=font(22), fill=INK)
    footer(d, W, H, "Sizes from build_week01.py, Blender 5.3.1.")
    sheet.save(EXAMPLES / "LastLight_Ref_Lantern_v001.png", optimize=True)
    sheet.save(SCREENS / "w03_ref_lantern.png", optimize=True)


# --- Room environment sheet -----------------------------------------------------------
def room_sheet():
    W, H = 1240, 1754
    sheet = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(sheet)
    title_block(d, W, "Last Light · Lighthouse room v001", "Environment reference · plan from above and front elevation")
    # renders: 5 m across 1080 px; shown at 720 px -> 144 px per m
    S, PXM = 720, 144
    plan = on_white(RAW / "room_plan.png").resize((S, S))
    elev = on_white(RAW / "room_elevation.png").resize((S, S))
    px0, py0 = 260, 230
    sheet.paste(plan, (px0, py0))
    d.text((px0, py0 - 10), "PLAN (from above, back wall at the top)", font=font(24, True), fill=INK)

    def P(x, y):
        return px0 + S / 2 + x * PXM, py0 + S / 2 - y * PXM

    dim_h(d, P(-2.2, 0)[0], P(2.2, 0)[0], P(0, -2.2)[1] + 30, "4.4 m")
    dim_v(d, P(2.2, 0)[0] + 30, P(0, 2.2)[1], P(0, -2.2)[1], "4.4 m")
    for (x, y), text in (((-1.2, 0.95), "table 1.0 × 0.6 m"), ((1.3, 0.35), "stair Ø 1.2 m"),
                         ((0, 1.7), "door 1.0 m"), ((-0.55, 0.05), "keeper")):
        tx, ty = P(x, y)
        tw = d.textlength(text, font=font(20, True))
        d.rectangle((tx - tw / 2 - 5, ty - 14, tx + tw / 2 + 5, ty + 12), fill=PAPER, outline=INK)
        d.text((tx - tw / 2, ty - 12), text, font=font(20, True), fill=INK)

    ex0, ey0 = 260, 1000
    # elevation camera at z 1.6: crop the useful band (z -0.2 .. 3.2)
    band = elev.crop((0, int(S / 2 - 1.6 * PXM), S, int(S / 2 + 1.8 * PXM)))
    sheet.paste(band, (ex0, ey0))
    d.text((ex0, ey0 - 40), "FRONT ELEVATION (looking at the back wall)", font=font(24, True), fill=INK)

    # The band starts 1.6 m above the camera (z 3.2 m), so z maps to ey0 + (3.2 - z) * PXM.
    def ez(z):
        return ey0 + (3.2 - z) * PXM

    dim_v(d, ex0 + S + 20, ez(3.0), ez(0), "walls 3.0 m")
    dim_v(d, ex0 + S / 2 + 0.5 * PXM + 14, ez(2.1), ez(0), "2.1 m")
    dim_h(d, ex0 + S / 2 - 0.5 * PXM, ex0 + S / 2 + 0.5 * PXM, ez(2.1) - 26, "door 1.0 m")
    dim_v(d, ex0 - 80, ez(0.75), ez(0), "0.75 m")
    d.text((ex0 - 150, ez(0.75) - 50), "table", font=font(20, True), fill=INK)
    notes = ["Greybox: 7 boxes and a cylinder, 186 triangles · walls 0.2 m thick",
             "Landmark: the spiral stair (3.0 m tall) · kit pieces planned in Week 7: floor, wall, doorway"]
    for i, n in enumerate(notes):
        d.text((80, 1560 + i * 36), n, font=font(22), fill=INK)
    footer(d, W, H, "Sizes from build_week03.py, Blender 5.3.1. 1 m = 144 px on this sheet.")
    sheet.save(EXAMPLES / "LastLight_Ref_Room_v001.png", optimize=True)
    sheet.save(SCREENS / "w03_ref_room.png", optimize=True)


# --- 180° rule diagram ------------------------------------------------------------------
def rule_180():
    im = on_white(RAW / "room_plan_wide.png")
    d = ImageDraw.Draw(im)
    PXM = 1080 / 7.4

    def P(x, y):
        return 540 + (x - 0.3) * PXM, 540 - (y + 0.4) * PXM

    a, b = P(-3.3, 0.6), P(3.9, 0.6)
    for xx in range(int(a[0]), int(b[0]), 28):
        d.line((xx, a[1], xx + 16, a[1]), fill=ORANGE, width=6)
    lx, ly = P(-0.2, 0.15)
    text = "the line: keeper ↔ lantern"
    tw = d.textlength(text, font=font(26, True))
    d.rectangle((lx - 8, ly - 6, lx + tw + 8, ly + 32), fill=PAPER, outline=ORANGE, width=3)
    d.text((lx, ly - 2), text, font=font(26, True), fill=(170, 80, 0))
    for (x, y), text in (((0.4, -1.8), "Shot 5"), ((-0.7, -0.7), "Shot 6"), ((2.6, -2.8), "Shot 7")):
        cx, cy = P(x, y)
        d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=GUIDE, outline=INK, width=2)
        d.text((cx + 22, cy - 14), text, font=font(26, True), fill=INK)
    cx, cy = P(-1.0, 1.6)
    d.line((cx - 18, cy - 18, cx + 18, cy + 18), fill=(200, 0, 0), width=7)
    d.line((cx - 18, cy + 18, cx + 18, cy - 18), fill=(200, 0, 0), width=7)
    text = "Not here: crossing the line flips the keeper"
    tw = d.textlength(text, font=font(24, True))
    d.rectangle((cx + 20, cy - 20, cx + 32 + tw, cy + 16), fill=PAPER, outline=(160, 0, 0), width=2)
    d.text((cx + 26, cy - 16), text, font=font(24, True), fill=(160, 0, 0))
    d.text((40, 1020), "Every camera in the key object scene stays on the near side of the line.",
           font=font(26), fill=INK)
    im.save(SCREENS / "w03_180_rule.png", optimize=True)


# --- Shot-size gallery and turnaround inputs for the page ------------------------------
def gallery():
    for out, src in (("w03_size_xws", "size_xws"), ("w03_size_wide", "board_07"), ("w03_size_medium", "board_03"),
                     ("w03_size_closeup", "board_06"), ("w03_size_xcu", "size_xcu")):
        Image.open(RAW / f"{src}.png").convert("RGB").save(SCREENS / f"{out}.png", optimize=True)


storyboard()
keeper_sheet()
lantern_sheet()
room_sheet()
rule_180()
gallery()
print("week03 sheets written")
