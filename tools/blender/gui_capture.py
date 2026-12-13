"""Capture real Blender 5.3 interface screenshots for a week page.

Runs Blender WITH its window (not -b), steps through a list of states on
timers, screenshots each, writes the area/region rectangles next to each
PNG (for annotate.py), then quits. It only ever captures the Blender
window (screen.screenshot), never the desktop.

    blender --factory-startup --enable-event-simulate --window-geometry 0 0 1600 900 --python tools/blender/gui_capture.py -- week01 OUTDIR

Each week's shots are defined in SHOTS below.
"""

import json
import sys
from pathlib import Path

import bpy

ARGS = sys.argv[sys.argv.index("--") + 1:]
WEEK, OUT = ARGS[0], Path(ARGS[1])
OUT.mkdir(parents=True, exist_ok=True)
REPO = Path(__file__).resolve().parents[2]


def win():
    return bpy.context.window_manager.windows[0]


def area(kind):
    return next(a for a in win().screen.areas if a.type == kind)


def region(a, kind="WINDOW"):
    return next(r for r in a.regions if r.type == kind)


def rects(name):
    """Save every area and region rectangle, in image pixels from the top-left."""
    w = win()
    data = {"window": [w.width, w.height], "areas": {}}
    for a in w.screen.areas:
        key = a.type if a.type not in data["areas"] else f"{a.type}_{a.x}"
        data["areas"][key] = {
            "rect": [a.x, w.height - (a.y + a.height), a.width, a.height],
            "regions": {r.type: [r.x, w.height - (r.y + r.height), r.width, r.height]
                        for r in a.regions if r.width > 1 and r.height > 1},
        }
    (OUT / f"{name}.json").write_text(json.dumps(data, indent=1))


def shoot(name):
    w = win()
    with bpy.context.temp_override(window=w, screen=w.screen, area=area("VIEW_3D")):
        bpy.ops.screen.screenshot(filepath=str(OUT / f"{name}.png"), check_existing=False)
    rects(name)


def v3d():
    a = area("VIEW_3D")
    return a, region(a), a.spaces.active


def view(axis="FRONT", frame=True, ortho=None):
    a, r, s = v3d()
    with bpy.context.temp_override(window=win(), area=a, region=r):
        bpy.ops.view3d.view_axis(type=axis)
        if frame:
            bpy.ops.view3d.view_all(center=False)
    if ortho is not None:
        s.region_3d.view_perspective = "ORTHO" if ortho else "PERSP"


# Input simulation (needs --enable-event-simulate) ---------------------------
def mouse(x, y):
    """Move the simulated mouse to image pixel (x, y), measured from the top-left."""
    w = win()
    w.event_simulate(type="MOUSEMOVE", value="NOTHING", x=int(x), y=int(w.height - y))


def click(x, y):
    mouse(x, y)
    w = win()
    w.event_simulate(type="LEFTMOUSE", value="PRESS", x=int(x), y=int(w.height - y))
    w.event_simulate(type="LEFTMOUSE", value="RELEASE", x=int(x), y=int(w.height - y))


def key(k, **mods):
    win().event_simulate(type=k, value="PRESS", **mods)
    win().event_simulate(type=k, value="RELEASE", **mods)


def viewport_centre():
    a = area("VIEW_3D")
    w = win()
    return a.x + a.width * 0.45, w.height - (a.y + a.height * 0.5)


# Week 1 ----------------------------------------------------------------------
def w01_first_run():
    shoot("w01_first_run")


def w01_units_open():
    area("PROPERTIES").spaces.active.context = "SCENE"


def w01_open_lantern():
    bpy.ops.wm.open_mainfile(filepath=str(REPO / "examples/last-light/week01_partC.blend"))


def w01_lantern_view():
    a, r, s = v3d()
    base = bpy.data.objects["SM_lantern_base"]
    for o in bpy.data.objects:
        o.select_set(False)
    base.select_set(True)
    bpy.context.view_layer.objects.active = base
    view("FRONT", frame=False)
    s.region_3d.view_distance = 0.75
    s.region_3d.view_location = (0, 0, 0.17)
    s.show_region_ui = True
    s.overlay.show_stats = True
    o_area = area("OUTLINER")
    o_area.spaces.active.use_filter_object_content = False
    with bpy.context.temp_override(window=win(), area=o_area, region=region(o_area)):
        bpy.ops.outliner.show_one_level(open=True)
        bpy.ops.outliner.show_one_level(open=True)
        bpy.ops.outliner.show_one_level(open=True)


# Week 2 ----------------------------------------------------------------------
def w02_open():
    bpy.ops.wm.open_mainfile(filepath=str(REPO / "examples/last-light/week02_partC.blend"))


def w02_outliner_open():
    o_area = area("OUTLINER")
    with bpy.context.temp_override(window=win(), area=o_area, region=region(o_area)):
        bpy.ops.outliner.show_one_level(open=True)


def w02_solid_front():
    a, r, s = v3d()
    bpy.data.objects["REF_height_1.6m"].hide_set(False)
    view("FRONT")


def w02_silhouette_mode():
    a, r, s = v3d()
    sh = s.shading
    sh.type = "SOLID"
    sh.light = "FLAT"
    sh.color_type = "SINGLE"
    sh.single_color = (0, 0, 0)
    sh.background_type = "VIEWPORT"
    sh.background_color = (1, 1, 1)
    s.overlay.show_overlays = False
    bpy.data.objects["REF_height_1.6m"].hide_set(True)
    view("FRONT")


def w02_local_side():
    a, r, s = v3d()
    for o in bpy.data.objects:
        o.select_set(False)
    objs = list(bpy.data.collections["CHAR_B_square"].objects)
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    with bpy.context.temp_override(window=win(), area=a, region=r):
        bpy.ops.view3d.localview(frame_selected=True)
    view("RIGHT")



def w02_viewport_render():
    """What View › Render Viewport Preview gives with the silhouette settings."""
    a, r, s = v3d()
    with bpy.context.temp_override(window=win(), area=a, region=r):
        bpy.ops.render.opengl()
    bpy.data.images["Render Result"].save_render(str(OUT / "w02_viewport_render_result.png"))



def w02_side_render(colname):
    """Local View on one keeper, Right view, Viewport Render, save, leave Local View."""
    def step():
        a, r, s = v3d()
        for o in bpy.data.objects:
            o.select_set(False)
        objs = [o for o in bpy.data.collections[colname].objects]
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[0]
        with bpy.context.temp_override(window=win(), area=a, region=r):
            bpy.ops.view3d.localview(frame_selected=True)
            bpy.ops.view3d.view_axis(type="RIGHT")
            bpy.ops.view3d.view_all(center=False)
            bpy.ops.render.opengl()
            bpy.ops.view3d.localview(frame_selected=False)
        bpy.data.images["Render Result"].save_render(str(OUT / f"w02_side_{colname}.png"))
    step.__name__ = f"w02_side_render_{colname}"
    return step


# Week 3 ----------------------------------------------------------------------
def w03_open_shots():
    bpy.ops.wm.open_mainfile(filepath=str(REPO / "examples/last-light/week03_partE.blend"))


def w03_shot7():
    scene = bpy.context.scene
    scene.frame_set(433)
    cam = bpy.data.objects["CAM_07"]
    for o in bpy.data.objects:
        o.select_set(False)
    cam.select_set(True)
    bpy.context.view_layer.objects.active = cam
    a, r, s = v3d()
    s.region_3d.view_perspective = "CAMERA"
    s.shading.type = "SOLID"
    area("PROPERTIES").spaces.active.context = "DATA"
    with bpy.context.temp_override(window=win(), area=a, region=r):
        bpy.ops.view3d.view_center_camera()
    t = area("DOPESHEET_EDITOR")
    with bpy.context.temp_override(window=win(), area=t, region=region(t)):
        bpy.ops.action.view_all()


def drag(x1, y1, x2, y2, steps=8):
    """Simulated left-drag in image pixels (top-left origin)."""
    w = win()
    mouse(x1, y1)
    w.event_simulate(type="LEFTMOUSE", value="PRESS", x=int(x1), y=int(w.height - y1))
    for i in range(1, steps + 1):
        mouse(x1 + (x2 - x1) * i / steps, y1 + (y2 - y1) * i / steps)
    w.event_simulate(type="LEFTMOUSE", value="RELEASE", x=int(x2), y=int(w.height - y2))


def w03_grow_timeline():
    """Drag the border between the 3D Viewport and the Timeline upwards."""
    t = area("DOPESHEET_EDITOR")
    w = win()
    top = w.height - (t.y + t.height)  # image y of the Timeline's top edge
    drag(600, top - 1, 600, top - 170)


def w03_timeline_fit():
    t = area("DOPESHEET_EDITOR")
    with bpy.context.temp_override(window=win(), area=t, region=region(t)):
        bpy.ops.action.view_all()
    a, r, s = v3d()
    s.region_3d.view_camera_zoom = 0
    s.region_3d.view_camera_offset = (0, 0)


def w03_output():
    area("PROPERTIES").spaces.active.context = "OUTPUT"


def w03_open_turn():
    bpy.ops.wm.open_mainfile(filepath=str(REPO / "examples/last-light/week03_partB.blend"))


def w03_ortho():
    cam = bpy.data.objects["CAM_turn_front"]
    bpy.context.scene.camera = cam
    for o in bpy.data.objects:
        o.select_set(False)
    cam.select_set(True)
    bpy.context.view_layer.objects.active = cam
    a, r, s = v3d()
    s.region_3d.view_perspective = "CAMERA"
    with bpy.context.temp_override(window=win(), area=a, region=r):
        bpy.ops.view3d.view_center_camera()
    area("PROPERTIES").spaces.active.context = "DATA"


# Week 4 ----------------------------------------------------------------------
def w04_open():
    bpy.ops.wm.open_mainfile(filepath=str(REPO / "examples/last-light/week04_partB.blend"))


def w04_render_tab():
    scene = bpy.context.scene
    scene.frame_set(1)
    a, r, s = v3d()
    s.region_3d.view_perspective = "CAMERA"
    s.region_3d.view_camera_zoom = 0
    s.region_3d.view_camera_offset = (0, 0)
    for o in bpy.data.objects:
        o.select_set(False)
    o = area("OUTLINER")
    with bpy.context.temp_override(window=win(), area=o, region=region(o)):
        bpy.ops.outliner.expanded_toggle()
        bpy.ops.outliner.expanded_toggle()
    area("PROPERTIES").spaces.active.context = "RENDER"


def w04_output_tab():
    area("PROPERTIES").spaces.active.context = "OUTPUT"
    p = area("PROPERTIES")
    with bpy.context.temp_override(window=win(), area=p, region=region(p)):
        bpy.ops.view2d.scroll_down(deltax=0, deltay=600)


SHOTS = {
    "week01": [
        (1.5, w01_first_run),
        (0.5, lambda: bpy.ops.wm.read_homefile()),  # what a student sees after the first-run screen
        (1.0, lambda: shoot("w01_interface")),
        (0.5, w01_units_open),
        (0.5, lambda: click(1390, 410)),  # open the Units panel
        (1.0, lambda: shoot("w01_units")),
        (0.5, w01_open_lantern),
        (1.0, w01_lantern_view),
        (1.5, lambda: shoot("w01_lantern_done")),
    ],
    "week02": [
        (1.5, w02_open),
        (0.5, w02_outliner_open),
        (1.0, w02_solid_front),
        (1.0, lambda: shoot("w02_keepers_view")),
        (0.5, w02_silhouette_mode),
        (1.0, lambda: shoot("w02_silhouette_view")),
        (0.5, w02_viewport_render),
        (0.5, w02_side_render("CHAR_A_round")),
        (0.5, w02_side_render("CHAR_B_square")),
        (0.5, w02_side_render("CHAR_C_triangle")),
    ],
    "week03": [
        (1.5, w03_open_shots),
        (1.0, w03_shot7),
        (0.5, w03_grow_timeline),
        (0.8, w03_timeline_fit),
        (1.5, lambda: shoot("w03_shot_camera")),
        (0.5, w03_output),
        (1.0, lambda: shoot("w03_output")),
        (0.5, w03_open_turn),
        (1.0, w03_ortho),
        (1.5, lambda: shoot("w03_ortho_camera")),
    ],
    "week04": [
        (1.5, w04_open),
        (1.0, w04_render_tab),
        (1.5, lambda: shoot("w04_render")),
        (0.5, w04_output_tab),
        (1.5, lambda: shoot("w04_output")),
    ],
}

steps = list(SHOTS[WEEK])


def run():
    if not steps:
        bpy.ops.wm.quit_blender()
        return None
    delay, fn = steps.pop(0)
    try:
        fn()
        print("CAPTURE step ok:", getattr(fn, "__name__", "lambda"))
    except Exception as e:  # keep going so one bad shot doesn't block the rest
        print("CAPTURE step FAILED:", getattr(fn, "__name__", "lambda"), repr(e))
    return steps[0][0] if steps else 0.5


bpy.app.timers.register(run, first_interval=SHOTS[WEEK][0][0], persistent=True)
