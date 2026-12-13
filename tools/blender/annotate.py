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
    "week02": {
        "w02_keepers_view": ("w02_keepers_view", None, [
            ((364, 310, 400, 520), "1.6 m stick", (300, 540)),
            ((440, 320, 590, 520), "A round", (466, 540)),
            ((610, 310, 775, 520), "B square", (640, 540)),
            ((800, 310, 945, 520), "C triangle", (820, 540)),
        ]),
        "w02_silhouette_view": ("w02_silhouette_view", None, [
            ((1136, 26, 1180, 50), "Overlays: off", (980, 96)),
            ((1207, 26, 1307, 50), "Viewport Shading drop-down", (1150, 140)),
        ]),
        # Made by prep_week02 from the real View › Render Viewport Preview output.
        "w02_silhouettes_front": ("w02_front_strip", None, [
            (None, "A round", (150, 16)),
            (None, "B square", (520, 16)),
            (None, "C triangle", (880, 16)),
        ]),
        "w02_silhouettes_side": ("w02_side_strip", None, [
            (None, "A, side", (16, 16)),
            (None, "B, side", (436, 16)),
            (None, "C, side", (856, 16)),
        ]),
    },
    "week03": {
        "w03_shot_camera": ("w03_shot_camera", None, [
            ((24, 836, 1150, 868), "Markers bound to cameras: CAM_01 to CAM_08", (330, 720)),
            ((1352, 346, 1572, 376), "Focal Length", (1150, 400)),
            ((60, 84, 290, 124), "Looking through the bound camera", (300, 92)),
        ]),
        "w03_output": ("w03_output", (1100, 200, 1600, 600), [
            ((250, 82, 490, 120), "1920 × 1080", (40, 88)),
            ((250, 234, 490, 258), "24 fps", (40, 234)),
            ((250, 318, 490, 340), "End 720", (40, 318)),
        ]),
        "w03_ortho_camera": ("w03_ortho_camera", None, [
            ((1352, 314, 1592, 372), "Type: Orthographic, scale 2 m", (1000, 420)),
        ]),
    },
    "week05": {
        "w05_editmode": ("w05_editmode", None, [
            ((50, 28, 148, 48), "Edit Mode", (60, 140)),
            ((152, 28, 212, 48), "Vertex / Edge / Face (1 2 3)", (226, 64)),
            ((1182, 28, 1204, 48), "X-ray (Alt+Z)", (1010, 64)),
        ]),
        "w05_median": ("w05_median", None, [
            ((620, 236, 652, 586), "Selected loop", (680, 600)),
            ((1048, 116, 1280, 194), "Median X / Y / Z", (790, 150)),
            ((1048, 278, 1278, 298), "Click Global first", (790, 300)),
        ]),
        "w05_bevel": ("w05_bevel", None, [
            ((62, 784, 224, 808), "Adjust Last Operation: Bevel", (240, 790)),
        ]),
        "w05_inset": ("w05_inset", None, [
            ((62, 784, 224, 808), "Inset Faces", (240, 790)),
        ]),
        "w05_legs": ("w05_legs", None, [
            ((62, 784, 224, 808), "Extrude Region and Move", (240, 790)),
        ]),
    },
    "week06": {
        "w06_bevel": ("w06_bevel", None, [
            ((60, 132, 186, 216), "Triangles: this object / whole scene", (200, 196)),
            ((1352, 254, 1590, 276), "Add Modifier", (1180, 238)),
            ((1360, 364, 1562, 410), "Amount 4 mm, Segments 1", (1080, 318)),
            ((1360, 426, 1562, 468), "Limit Method: Angle 30°", (1090, 478)),
            ((1354, 554, 1590, 578), "Smooth by Angle, pinned last", (1040, 594)),
        ]),
        "w06_array": ("w06_array", None, [
            ((60, 132, 186, 216), "112 triangles: four bars, one object", (200, 196)),
            ((1360, 322, 1545, 344), "Shape: Circle", (1180, 300)),
            ((1360, 372, 1545, 394), "Count 4", (1240, 372)),
            ((1360, 447, 1545, 469), "Radius 0.07 m", (1180, 490)),
        ]),
        "w06_solidify": ("w06_solidify", None, [
            ((60, 132, 186, 216), "800 triangles: top of the aim", (200, 196)),
            ((1360, 342, 1562, 390), "Thickness 4 mm, Offset −1", (1070, 300)),
            ((1360, 418, 1562, 438), "Rim: Fill closes the edge", (1070, 440)),
        ]),
        "w06_mirror": ("w06_mirror", None, [
            ((612, 408, 700, 522), "One lug: Mirror makes the other", (720, 560)),
            ((1360, 317, 1562, 338), "Axis: Y only", (1200, 290)),
            ((1360, 391, 1562, 413), "Mirror Object: the base", (1100, 424)),
        ]),
        "w06_stats": ("w06_stats", None, [
            ((60, 132, 186, 216), "708 triangles: inside the 300–800 aim", (200, 196)),
            ((1320, 94, 1596, 114), "Every part parented to SM_lantern_base", (900, 128)),
        ]),
    },
    "week07": {
        "w07_pivot": ("w07_pivot", None, [
            ((488, 452, 522, 484), "Origin on the grid corner", (300, 500)),
            ((1048, 134, 1276, 190), "Location −2, 2, 0: on the grid", (760, 200)),
            ((1048, 402, 1276, 460), "1 m × 0.2 m × 3 m", (820, 470)),
            ((1322, 78, 1596, 118), "SM_kit_ names", (1150, 44)),
        ]),
        "w07_linked": ("w07_linked", None, [
            ((1526, 255, 1570, 275), "5: five walls share one mesh", (1090, 300)),
            ((1322, 58, 1596, 138), "Alt+D copies", (1170, 150)),
        ]),
        "w07_snapping": ("w07_snapping", None, [
            ((650, 27, 694, 49), "Snap on, then this drop-down", (700, 62)),
            ((170, 371, 220, 393), "Snap Base: Active", (240, 372)),
            ((19, 475, 221, 495), "Snap Target: Vertex", (240, 476)),
        ]),
        "w07_array": ("w07_array", None, [
            ((60, 198, 192, 216), "192 triangles: 16 steps, one object", (200, 226)),
            ((1446, 323, 1542, 343), "Shape: Transform", (1260, 300)),
            ((1446, 348, 1542, 368), "Count 16", (1300, 372)),
            ((1446, 437, 1542, 457), "Translation Z 0.1875", (1160, 462)),
            ((1446, 502, 1542, 522), "Rotation Z 22.5°", (1200, 528)),
        ]),
        "w07_stats": ("w07_stats", None, [
            ((60, 198, 152, 216), "676: Blender 5.3 counts each shared mesh once", (170, 230)),
            ((1338, 74, 1596, 174), "Everything in ENV is SM_", (1090, 186)),
        ]),
    },
    "week04": {
        "w04_render": ("w04_render", None, [
            ((1356, 248, 1594, 278), "Render Engine: EEVEE", (1020, 300)),
            ((1334, 70, 1600, 174), "Colour-tagged collections", (980, 120)),
        ]),
        "w04_output": ("w04_output", (1100, 230, 1600, 800), [
            ((350, 50, 488, 90), "1920 × 1080", (20, 56)),
            ((350, 286, 488, 312), "End 720", (20, 288)),
            ((254, 416, 470, 448), "Output path", (20, 420)),
            ((350, 512, 488, 542), "PNG", (20, 516)),
        ]),
    },
}


def label(draw, xy, text):
    x, y = xy
    l, t, r, b = draw.textbbox((x, y), text, font=FONT)
    draw.rectangle((l - 6, t - 4, r + 6, b + 4), fill=(20, 20, 20), outline=ORANGE, width=2)
    draw.text((x, y), text, font=FONT, fill=(255, 255, 255))


def dark_box(im, pad=50):
    """Bounding box of the black silhouette pixels, padded."""
    g = im.convert("L").point(lambda v: 255 if v < 60 else 0)
    l, t, r, b = g.getbbox()
    return l - pad, t - pad, r + pad, b + pad


def prep_week02(src_dir):
    """Crop the Viewport Render results into a front strip and a side strip."""
    front = Image.open(src_dir / "w02_viewport_render_result.png").convert("RGB")
    fc = front.crop(dark_box(front, 60))
    fc = fc.resize((1260, round(fc.height * 1260 / fc.width)))
    fc.save(src_dir / "w02_front_strip.png")
    tiles = []
    for k in ("CHAR_A_round", "CHAR_B_square", "CHAR_C_triangle"):
        im = Image.open(src_dir / f"w02_side_{k}.png").convert("RGB")
        l, t, r, b = dark_box(im, 60)
        cx, h = (l + r) // 2, b - t
        tile = im.crop((cx - h * 3 // 8, t, cx + h * 3 // 8, b)).resize((420, 560))
        tiles.append(tile)
    strip = Image.new("RGB", (1260, 560))
    for i, t in enumerate(tiles):
        strip.paste(t, (i * 420, 0))
    strip.save(src_dir / "w02_side_strip.png")


def main(week, src_dir):
    src_dir = Path(src_dir)
    if week == "week02":
        prep_week02(src_dir)
    for out_name, (src, crop, marks) in WEEKS[week].items():
        im = Image.open(src_dir / f"{src}.png").convert("RGB")
        if crop:
            im = im.crop(crop)
        d = ImageDraw.Draw(im)
        for box, text, pos in marks:
            if box:
                d.rectangle(box, outline=ORANGE, width=4)
            label(d, pos, text)
        im.save(SCREENS / f"{out_name}.png", optimize=True)
        print("wrote", out_name)


if __name__ == "__main__":
    main(*sys.argv[1:3])
