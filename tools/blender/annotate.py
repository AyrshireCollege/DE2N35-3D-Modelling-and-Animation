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
    "week08": {
        "w08_reference": ("w08_reference", None, [
            ((1440, 305, 1565, 329), "Size 1.8 m (972 px ÷ 540)", (1060, 250)),
            ((1440, 487, 1565, 511), "Opacity 0.5", (1250, 540)),
            ((470, 700, 830, 732), "Ground line on the red X axis", (500, 750)),
        ]),
        "w08_mirror": ("w08_mirror", None, [
            ((1442, 316, 1490, 338), "Axis X", (1330, 280)),
            ((1440, 412, 1590, 436), "Clipping ticked", (1240, 470)),
            ((1458, 104, 1590, 124), "Mirror on the head", (1150, 60)),
        ]),
        "w08_loopcut_live": ("w08_loopcut_live", None, [
            ((576, 54, 734, 78), "Scroll the wheel: 2 cuts", (760, 56)),
            ((520, 240, 830, 318), "Yellow preview: nothing is cut until you click", (840, 270)),
        ]),
        "w08_coat_ring": ("w08_coat_ring", None, [
            ((500, 346, 800, 376), "Upper ring (Alt+click), matched to the side view", (820, 350)),
        ]),
        "w08_extrude_live": ("w08_extrude_live", None, [
            ((552, 54, 762, 78), "Distance along the normal", (780, 56)),
        ]),
        "w08_merge_menu": ("w08_merge_menu", None, [
            ((576, 440, 752, 462), "By Distance", (380, 500)),
        ]),
        "w08_pivot": ("w08_pivot", None, [
            ((1046, 132, 1280, 194), "Origin on the shoulder: X 0.27, Z 1.18", (620, 120)),
            ((1046, 232, 1280, 254), "Rotation Y −35°: the A-pose", (760, 290)),
        ]),
        "w08_stats": ("w08_stats", None, [
            ((60, 198, 240, 218), "368: the five pieces, both mirrored sides", (250, 230)),
        ]),
        "w08_over_ref": ("w08_over_ref", None, []),
        "w08_compare": ("w08_compare", None, []),
        "w08_progress": ("w08_progress", None, []),
        "w08_exploded": ("w08_exploded_labelled", None, []),
        "w08_portfolio": ("w08_portfolio", None, []),
        "w08_lineup": ("w08_lineup", None, []),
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


def prep_week08(src_dir):
    """Composite the build renders (copied into src_dir) into the page figures."""
    import json
    stats = json.loads((REPO / "examples/last-light/stats.json").read_text())["week08"]
    font = ImageFont.truetype("arialbd.ttf", 24)

    def tag(d, xy, text):
        x, y = xy
        w = d.textlength(text, font=font)
        d.rectangle((x - 6, y - 4, x + w + 6, y + 30), fill=(255, 255, 255), outline=(40, 40, 40), width=2)
        d.text((x, y), text, font=font, fill=(20, 20, 20))

    # Model over the reference: both at 540 px per metre, so they line up pixel for pixel
    tiles = []
    for v in ("front", "side"):
        ref = Image.open(REPO / f"public/examples/LastLight_Ref_Keeper_{v}.png").convert("RGB")
        mod = Image.open(src_dir / f"w08_ortho_{v}.png").convert("RGB")
        tiles.append(Image.blend(ref, mod, 0.6))
    out = Image.new("RGB", (1000, 1030), "white")
    for i, t in enumerate(tiles):
        out.paste(t, (13 + i * 500, 50))
    d = ImageDraw.Draw(out)
    tag(d, (20, 8), "Front: model over the Week 3 sheet")
    tag(d, (520, 8), "Side")
    out.save(src_dir / "w08_over_ref.png")

    # Blockout beside the keeper, same camera
    a = Image.open(src_dir / "w08_blockout.png").convert("RGB")
    b = Image.open(src_dir / "w08_prog_E.png").convert("RGB")
    out = Image.new("RGB", (1280, 800), "white")
    out.paste(a, (0, 0))
    out.paste(b, (640, 0))
    d = ImageDraw.Draw(out)
    tag(d, (20, 20), f"Week 3 blockout · {stats['start_blockout']['tris']}")
    tag(d, (660, 20), f"Week 8 keeper · {stats['final_tris']}")
    out.save(src_dir / "w08_compare.png")

    # Progress after each part
    labels = {"B": "B · head", "C": "C · + coat", "D": "D · + arms, hands", "E": "E · + boots"}
    out = Image.new("RGB", (1600, 560), "white")
    for i, p in enumerate("BCDE"):
        im = Image.open(src_dir / f"w08_prog_{p}.png").convert("RGB").crop((70, 60, 570, 760)).resize((400, 560))
        out.paste(im, (i * 400, 0))
        tag(ImageDraw.Draw(out), (i * 400 + 16, 14), labels[p])
    out.save(src_dir / "w08_progress.png")

    # Exploded view with a label per piece
    ex = Image.open(src_dir / "w08_exploded.png").convert("RGB")
    spots = json.loads((src_dir / "w08_exploded.json").read_text())
    d = ImageDraw.Draw(ex)
    place = {"SK_keeper_head": (140, -30), "SK_keeper_coat": (-330, 60), "SK_keeper_arm": (110, -70),
             "SK_keeper_hand": (70, 50), "SK_keeper_boot": (160, 10)}
    for n, (x, y, t) in spots.items():
        dx, dy = place[n]
        tx, ty = x + dx, y + dy
        d.line((x, y, tx, ty + 12), fill=(40, 40, 40), width=2)
        tag(d, (tx, ty), f"{n.replace('SK_keeper_', '')} · {t}")
    ex.save(src_dir / "w08_exploded_labelled.png")

    # Portfolio pair from the viewport renders
    sh = Image.open(src_dir / "w08_shaded_render.png").convert("RGB")
    wi = Image.open(src_dir / "w08_wire_render.png").convert("RGB")
    w, h = sh.size
    box = (int(w * 0.3), 0, int(w * 0.7), h)
    sh, wi = sh.crop(box), wi.crop(box)
    out = Image.new("RGB", (sh.width * 2, sh.height), "white")
    out.paste(sh, (0, 0))
    out.paste(wi, (sh.width, 0))
    d = ImageDraw.Draw(out)
    tag(d, (16, 16), "Shaded")
    tag(d, (sh.width + 16, 16), f"Wireframe · {stats['final_tris']} triangles")
    out.save(src_dir / "w08_portfolio.png")


def main(week, src_dir):
    src_dir = Path(src_dir)
    if week == "week02":
        prep_week02(src_dir)
    if week == "week08":
        prep_week08(src_dir)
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
