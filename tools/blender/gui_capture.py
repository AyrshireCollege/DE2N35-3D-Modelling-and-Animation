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
_POS = [0, 0]  # last simulated mouse position (window pixels from the bottom-left)


def mouse(x, y):
    """Move the simulated mouse to image pixel (x, y), measured from the top-left."""
    w = win()
    _POS[:] = [int(x), int(w.height - y)]
    w.event_simulate(type="MOUSEMOVE", value="NOTHING", x=int(x), y=int(w.height - y))


def click(x, y):
    mouse(x, y)
    w = win()
    w.event_simulate(type="LEFTMOUSE", value="PRESS", x=int(x), y=int(w.height - y))
    w.event_simulate(type="LEFTMOUSE", value="RELEASE", x=int(x), y=int(w.height - y))


def key(k, **mods):
    """Press a key where the simulated mouse is (keys go to the area under it)."""
    x, y = _POS
    win().event_simulate(type=k, value="PRESS", x=x, y=y, **mods)
    win().event_simulate(type=k, value="RELEASE", x=x, y=y, **mods)


def typ(text):
    """Type a value into a modal tool, e.g. typ("0.7") after E."""
    names = {".": "PERIOD", "-": "MINUS", "0": "ZERO", "1": "ONE", "2": "TWO", "3": "THREE", "4": "FOUR",
             "5": "FIVE", "6": "SIX", "7": "SEVEN", "8": "EIGHT", "9": "NINE"}
    x, y = _POS
    for ch in text:
        win().event_simulate(type=names[ch], value="PRESS", x=x, y=y, unicode=ch)
        win().event_simulate(type=names[ch], value="RELEASE", x=x, y=y)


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


# Week 5 ----------------------------------------------------------------------
import bmesh  # noqa: E402
from math import radians  # noqa: E402
from mathutils import Euler, Vector  # noqa: E402


def w05_open(part):
    def step():
        bpy.ops.wm.open_mainfile(filepath=str(REPO / f"examples/last-light/week05_part{part}.blend"))
    step.__name__ = f"w05_open_{part}"
    return step


def select_only(o):
    for x in bpy.data.objects:
        x.select_set(False)
    o.select_set(True)
    bpy.context.view_layer.objects.active = o


def sidebar_item():
    a, r, s = v3d()
    s.show_region_ui = True
    ui = region(a, "UI")
    try:
        ui.active_panel_category = "Item"
    except Exception as e:  # read-only in some versions
        print("CAPTURE sidebar tab:", e)


def frame_selected(axis=None, dist=None):
    a, r, s = v3d()
    with bpy.context.temp_override(window=win(), area=a, region=r):
        if axis:
            bpy.ops.view3d.view_axis(type=axis)
        bpy.ops.view3d.view_selected()
    if dist:
        s.region_3d.view_distance = dist


def w05_wall_edit():
    select_only(bpy.data.objects["GREY_wall_back"])
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_mode(type="FACE")
    bpy.ops.mesh.select_all(action="SELECT")
    a, r, s = v3d()
    s.show_object_viewport_camera = False
    s.shading.show_xray = True
    s.region_3d.view_perspective = "PERSP"
    s.region_3d.view_rotation = Euler((radians(62), 0, radians(160))).to_quaternion()  # from outside, behind the wall
    frame_selected()
    bpy.ops.mesh.select_all(action="DESELECT")
    s.region_3d.view_location = (-0.7, 2.1, 1.5)
    s.region_3d.view_distance = 7.5
    sidebar_item()


def w05_wall_cuts():
    o = bpy.data.objects["GREY_wall_back"]
    bm = bmesh.from_edit_mesh(o.data)
    for ax, val in ((0, -0.5), (0, 0.5), (2, 2.1)):
        no = Vector((0, 0, 0)); no[ax] = 1
        co = Vector((0, 0, 0)); co[ax] = val - o.location[ax]
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no)
    bmesh.update_edit_mesh(o.data)
    bpy.ops.mesh.select_mode(type="EDGE")
    bpy.ops.mesh.select_all(action="DESELECT")
    bm = bmesh.from_edit_mesh(o.data)
    for e in bm.edges:  # the loop at X -0.5, as Alt+click selects it
        if all(abs((o.matrix_world @ v.co).x + 0.5) < 1e-4 for v in e.verts):
            e.select_set(True)
    bmesh.update_edit_mesh(o.data)
    a, r, s = v3d()
    s.shading.show_xray = False


def w05_table_make():
    v3d()[2].show_object_viewport_camera = False
    bpy.data.objects.remove(bpy.data.objects["GREY_table"])
    lay = bpy.context.view_layer
    lay.active_layer_collection = lay.layer_collection.children["ENV"]
    bpy.ops.mesh.primitive_cube_add()
    t = bpy.context.active_object
    t.name = "GREY_table"
    t.dimensions = (1.0, 0.6, 0.05)
    t.location = (-1.2, 0.6, 0.725)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_mode(type="FACE")
    bm = bmesh.from_edit_mesh(t.data)
    for f in bm.faces:
        f.select_set(f.normal.z > 0.9)
    bmesh.update_edit_mesh(t.data)
    a, r, s = v3d()
    s.show_region_ui = False
    s.region_3d.view_perspective = "PERSP"
    s.region_3d.view_rotation = Vector((0.82, 0.42, 0.18, 0.35)).normalized()
    frame_selected(dist=1.6)
    mouse(*viewport_centre())


def w05_report(label):
    def step():
        o = bpy.context.active_object
        bm = bmesh.from_edit_mesh(o.data)
        zs = sorted({round((o.matrix_world @ v.co).z, 4) for v in bm.verts})
        ops = [op.bl_idname for op in bpy.context.window_manager.operators[-1:]]
        print("CAPTURE REPORT", label, "faces", len(bm.faces), "z", zs[:3], "...", zs[-3:], "last", ops)
    step.__name__ = f"w05_report_{label}"
    return step


def w05_select_bottom():
    o = bpy.context.active_object
    bm = bmesh.from_edit_mesh(o.data)
    bm.normal_update()
    for f in bm.faces:
        f.select_set(False)
    for f in bm.faces:
        if f.normal.z < -0.9:
            f.select_set(True)
    bmesh.update_edit_mesh(o.data)
    bpy.data.objects["GREY_floor"].hide_set(True)  # H: hide the floor to look underneath
    a, r, s = v3d()
    s.region_3d.view_rotation = Euler((radians(140), 0, radians(-30))).to_quaternion()  # from below
    frame_selected(dist=1.8)
    mouse(*viewport_centre())


def w05_table_cuts_corners():
    o = bpy.context.active_object
    bm = bmesh.from_edit_mesh(o.data)
    for ax, val in ((0, -1.6), (0, -0.8), (1, 0.4), (1, 0.8)):
        no = Vector((0, 0, 0)); no[ax] = 1
        co = Vector((0, 0, 0)); co[ax] = val - o.location[ax]
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no)
    bm.normal_update()
    for f in bm.faces:
        f.select_set(False)
    n = 0
    for f in bm.faces:
        c = o.matrix_world @ f.calc_center_median()
        if f.normal.z < -0.9 and abs(c.z - 0.70) < 1e-4 and 0.40 < abs(c.x + 1.2) < 0.46 and 0.20 < abs(c.y - 0.6) < 0.26:
            f.select_set(True)
            n += 1
    bmesh.update_edit_mesh(o.data)
    print("CAPTURE corners selected", n)
    mouse(*viewport_centre())


def w05_legs_view():
    bpy.data.objects["GREY_floor"].hide_set(False)  # Alt+H
    a, r, s = v3d()
    s.region_3d.view_rotation = Vector((0.82, 0.42, 0.18, 0.35)).normalized()
    o = bpy.context.active_object
    s.region_3d.view_location = o.location + Vector((0, 0, -0.35))
    s.region_3d.view_distance = 2.6



# Week 6 ----------------------------------------------------------------------
def w06_open(part):
    def step():
        bpy.ops.wm.open_mainfile(filepath=str(REPO / f"examples/last-light/week06_part{part}.blend"))
    step.__name__ = f"w06_open_{part}"
    return step


def w06_modifier_view(obj, target=(0, 0, 0.17), dist=0.62, rot=(72, 0, 28)):
    """Select obj, Modifiers tab, Statistics on, a three-quarter view of the lantern."""
    def step():
        o = bpy.data.objects[obj]
        select_only(o)
        a, r, s = v3d()
        s.show_object_viewport_camera = False
        s.overlay.show_stats = True
        s.show_region_ui = False
        s.region_3d.view_perspective = "PERSP"
        s.region_3d.view_rotation = Euler((radians(rot[0]), radians(rot[1]), radians(rot[2]))).to_quaternion()
        s.region_3d.view_location = target
        s.region_3d.view_distance = dist
        area("PROPERTIES").spaces.active.context = "MODIFIER"
        o_area = area("OUTLINER")
        with bpy.context.temp_override(window=win(), area=o_area, region=region(o_area)):
            bpy.ops.outliner.show_one_level(open=True)
            bpy.ops.outliner.show_one_level(open=True)
    step.__name__ = f"w06_view_{obj}"
    return step


def w06_collapse_smooth():
    """Fold the Smooth by Angle panel so the modifier being taught has the room."""
    for o in bpy.data.objects:
        for m in getattr(o, "modifiers", []):
            m.show_expanded = not m.name.startswith("Smooth by Angle")


def w06_select_all():
    """Right-click SM_lantern_base in the Outliner > Select Hierarchy."""
    base = bpy.data.objects["SM_lantern_base"]
    for o in [base, *base.children_recursive]:
        o.select_set(True)
    bpy.context.view_layer.objects.active = base


def w06_wire_render():
    """View > Viewport Render Image with the Wireframe overlay on, for the portfolio pair."""
    a, r, s = v3d()
    for o in bpy.data.objects:
        o.select_set(False)
    s.overlay.show_stats = False
    s.overlay.show_wireframes = True
    s.overlay.wireframe_threshold = 1.0
    s.overlay.show_floor = False
    s.overlay.show_axis_x = s.overlay.show_axis_y = False
    s.overlay.show_cursor = False
    s.region_3d.view_rotation = Euler((radians(80), 0, radians(24))).to_quaternion()
    s.region_3d.view_location = (0, 0, 0.175)
    s.region_3d.view_distance = 0.75
    with bpy.context.temp_override(window=win(), area=a, region=r):
        bpy.ops.render.opengl()
    bpy.data.images["Render Result"].save_render(str(OUT / "w06_wire_render.png"))


# Week 7 ----------------------------------------------------------------------
def w07_open(part):
    def step():
        bpy.ops.wm.open_mainfile(filepath=str(REPO / f"examples/last-light/week07_part{part}.blend"))
    step.__name__ = f"w07_open_{part}"
    return step


def w07_view(target, dist, rot, persp=True):
    def step():
        a, r, s = v3d()
        s.show_object_viewport_camera = False
        s.region_3d.view_perspective = "PERSP" if persp else "ORTHO"
        s.region_3d.view_rotation = Euler((radians(rot[0]), radians(rot[1]), radians(rot[2]))).to_quaternion()
        s.region_3d.view_location = target
        s.region_3d.view_distance = dist
    step.__name__ = "w07_view"
    return step


def w07_outliner_env():
    o_area = area("OUTLINER")
    with bpy.context.temp_override(window=win(), area=o_area, region=region(o_area)):
        bpy.ops.outliner.show_one_level(open=False)
        bpy.ops.outliner.show_one_level(open=True)


def w07_pivot():
    """Part A: the wall piece selected; its origin dot on the grid corner; Location in the sidebar."""
    select_only(bpy.data.objects["SM_kit_wall_1m"])
    sidebar_item()
    a, r, s = v3d()
    s.overlay.show_stats = False
    area("PROPERTIES").spaces.active.context = "OBJECT"


def w07_snapping():
    """Part C: snapping on, Snap Target Vertex, Snap Base Active; the popover open."""
    ts = bpy.context.scene.tool_settings
    ts.use_snap = True
    ts.snap_elements = {"VERTEX"}
    ts.snap_target = "ACTIVE"
    select_only(bpy.data.objects["SM_kit_wall_1m.001"])
    a, r, s = v3d()
    s.show_region_ui = False
    hdr = region(a, "HEADER")
    w = win()
    # The magnet's drop-down sits in the header's middle; open it the way a student does.
    with bpy.context.temp_override(window=w, area=a, region=hdr):
        bpy.ops.wm.call_panel(name="VIEW3D_PT_snapping", keep_open=True)


def w07_linked():
    """Part C: a wall selected; Object Data tab shows its mesh has 5 users."""
    select_only(bpy.data.objects["SM_kit_wall_1m.003"])
    a, r, s = v3d()
    s.show_region_ui = False
    area("PROPERTIES").spaces.active.context = "DATA"


def w07_array():
    select_only(bpy.data.objects["SM_stair"])
    a, r, s = v3d()
    s.show_region_ui = False
    s.overlay.show_stats = True
    area("PROPERTIES").spaces.active.context = "MODIFIER"


def w07_stats():
    """Part E: the cast and the old lantern hidden (eye icons), so Statistics shows the room."""
    for name in ("CHAR_keeper", "PROPS"):
        lc = bpy.context.view_layer.layer_collection.children.get(name)
        if lc:
            lc.hide_viewport = True
    for o in bpy.data.objects:
        o.select_set(False)
    a, r, s = v3d()
    s.overlay.show_stats = True
    s.show_region_ui = False


def w07_wire_render():
    a, r, s = v3d()
    for o in bpy.data.objects:
        o.select_set(False)
    s.overlay.show_stats = False
    s.overlay.show_wireframes = True
    s.overlay.wireframe_threshold = 1.0
    s.overlay.show_floor = False
    s.overlay.show_axis_x = s.overlay.show_axis_y = False
    s.overlay.show_cursor = False
    s.overlay.show_object_origins = False
    s.overlay.show_wireframes = False
    with bpy.context.temp_override(window=win(), area=a, region=r):
        bpy.ops.render.opengl()
    bpy.data.images["Render Result"].save_render(str(OUT / "w07_shaded_render.png"))
    s.overlay.show_wireframes = True
    with bpy.context.temp_override(window=win(), area=a, region=r):
        bpy.ops.render.opengl()
    bpy.data.images["Render Result"].save_render(str(OUT / "w07_wire_render.png"))


def w07_report():
    o = bpy.context.active_object
    print("CAPTURE REPORT active", o.name if o else None, "mesh users", o.data.users if o else None)



# Week 8 ----------------------------------------------------------------------
def w08_open(part):
    def step():
        bpy.ops.wm.open_mainfile(filepath=str(REPO / f"examples/last-light/week08_part{part}.blend"))
    step.__name__ = f"w08_open_{part}"
    return step


def w08_view(target, dist, rot=None, axis=None, persp=False):
    def step():
        a, r, s = v3d()
        s.show_object_viewport_camera = False
        if axis:
            with bpy.context.temp_override(window=win(), area=a, region=r):
                bpy.ops.view3d.view_axis(type=axis)
        if rot:
            s.region_3d.view_rotation = Euler((radians(rot[0]), radians(rot[1]), radians(rot[2]))).to_quaternion()
        s.region_3d.view_perspective = "PERSP" if persp else "ORTHO"
        s.region_3d.view_location = target
        s.region_3d.view_distance = dist
    step.__name__ = "w08_view"
    return step


def w08_outliner():
    o_area = area("OUTLINER")
    with bpy.context.temp_override(window=win(), area=o_area, region=region(o_area)):
        bpy.ops.outliner.show_one_level(open=False)
        bpy.ops.outliner.show_one_level(open=True)


def w08_reference():
    """Part A: REF_front active, Object Data tab: Size 1.8 m, Opacity 0.5."""
    o = bpy.data.objects["REF_front"]
    for x in bpy.data.objects:
        x.select_set(False)
    bpy.context.view_layer.objects.active = o
    a, r, s = v3d()
    s.show_region_ui = False
    area("PROPERTIES").spaces.active.context = "DATA"


def w08_edit(obj, mode="FACE", pick=None):
    """Edit Mode on obj; pick(bm, o) returns the elements to select."""
    def step():
        o = bpy.data.objects[obj]
        select_only(o)
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_mode(type=mode)
        bpy.ops.mesh.select_all(action="DESELECT")
        if pick:
            bm = bmesh.from_edit_mesh(o.data)
            bm.normal_update()
            for e in pick(bm, o):
                e.select_set(True)
            bm.select_flush_mode()
            bmesh.update_edit_mesh(o.data)
    step.__name__ = f"w08_edit_{obj}"
    return step


def w08_object_mode():
    if bpy.context.object and bpy.context.object.mode != "OBJECT":
        bpy.ops.object.mode_set(mode="OBJECT")


def w08_tab(ctx):
    def step():
        area("PROPERTIES").spaces.active.context = ctx
        v3d()[2].show_region_ui = False
    step.__name__ = f"w08_tab_{ctx}"
    return step


def w08_upper_ring(bm, o):
    zs = sorted({round((o.matrix_world @ v.co).z, 4) for v in bm.verts})
    z = zs[-2]   # the ring under the shoulders
    return [e for e in bm.edges if all(abs((o.matrix_world @ v.co).z - z) < 1e-4 for v in e.verts)
            and not any(len(v.link_edges) > 5 for v in e.verts)]


def w08_toe(bm, o):
    ys = min((o.matrix_world @ f.calc_center_median()).y for f in bm.faces)
    return [f for f in bm.faces if abs((o.matrix_world @ f.calc_center_median()).y - ys) < 1e-4
            and (o.matrix_world @ f.calc_center_median()).x > 0]


def w08_pivot():
    """Part D: the arm selected, origin on the shoulder, sidebar Item: Rotation Y -35."""
    w08_object_mode()
    select_only(bpy.data.objects["SK_keeper_arm"])
    sidebar_item()
    area("PROPERTIES").spaces.active.context = "OBJECT"


def w08_merge_menu():
    a, r, s = v3d()
    mouse(a.x + a.width * 0.55, win().height - (a.y + a.height * 0.55))
    with bpy.context.temp_override(window=win(), area=a, region=r):
        bpy.ops.wm.call_menu(name="VIEW3D_MT_edit_mesh_merge")


def w08_stats():
    w08_object_mode()
    for o in bpy.data.objects:
        o.select_set(o.name.startswith("SK_"))
    bpy.context.view_layer.objects.active = bpy.data.objects["SK_keeper_coat"]
    a, r, s = v3d()
    s.overlay.show_stats = True
    s.show_region_ui = False
    area("PROPERTIES").spaces.active.context = "OBJECT"


def w08_wire_render():
    a, r, s = v3d()
    for o in bpy.data.objects:
        o.select_set(False)
        if o.type == "EMPTY":
            o.hide_set(True)
    s.overlay.show_stats = False
    s.overlay.show_floor = False
    s.overlay.show_axis_x = s.overlay.show_axis_y = False
    s.overlay.show_cursor = False
    s.overlay.show_object_origins = False
    s.overlay.wireframe_threshold = 1.0
    s.region_3d.view_location = (0.05, 0, 0.72)
    s.region_3d.view_distance = 2.3
    with bpy.context.temp_override(window=win(), area=a, region=r):
        bpy.ops.render.opengl()   # the first viewport render can come back before a redraw: discard it
    for wire, name in ((False, "w08_shaded_render"), (True, "w08_wire_render")):
        s.overlay.show_wireframes = wire
        with bpy.context.temp_override(window=win(), area=a, region=r):
            bpy.ops.render.opengl()
        bpy.data.images["Render Result"].save_render(str(OUT / f"{name}.png"))


def w08_report(label):
    def step():
        o = bpy.context.active_object
        last = [op.bl_idname for op in bpy.context.window_manager.operators[-2:]]
        print("CAPTURE REPORT", label, o.name if o else None, o.mode if o else None, last)
    step.__name__ = f"w08_report_{label}"
    return step


def w08_hover_coat_edge():
    """Mouse over an upright side edge of the coat (projected), ready for Ctrl+R."""
    from bpy_extras.view3d_utils import location_3d_to_region_2d
    a, r, s = v3d()
    o = bpy.data.objects["SK_keeper_coat"]
    p = location_3d_to_region_2d(r, s.region_3d, o.matrix_world @ Vector((0.0, -0.3, 0.45)))
    print("CAPTURE hover", p)
    mouse(r.x + p.x, win().height - (r.y + p.y))


def w08_hover_centre():
    a, r, s = v3d()
    mouse(r.x + r.width * 0.62, win().height - (r.y + r.height * 0.45))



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
    "week05": [
        (1.5, w05_open("A")),
        (1.0, w05_wall_edit),
        (1.5, lambda: shoot("w05_editmode")),
        (0.5, w05_wall_cuts),
        (1.5, lambda: shoot("w05_median")),
        (0.5, w05_open("C")),
        (1.0, w05_table_make),
        (0.5, lambda: key("B", ctrl=True)),
        (0.5, lambda: typ("0.01")),
        (0.3, lambda: key("RET")),
        (0.8, w05_report("bevel")),
        (1.0, lambda: shoot("w05_bevel")),
        (0.5, w05_select_bottom),
        (0.5, lambda: key("I")),
        (0.5, lambda: typ("0.04")),
        (0.3, lambda: key("RET")),
        (0.8, w05_report("inset")),
        (1.0, lambda: shoot("w05_inset")),
        (0.5, w05_table_cuts_corners),
        (0.5, lambda: key("E")),
        (0.5, lambda: typ("0.7")),
        (0.3, lambda: key("RET")),
        (0.8, w05_report("extrude")),
        (0.5, w05_legs_view),
        (1.5, lambda: shoot("w05_legs")),
    ],
    "week06": [
        (1.5, w06_open("A")),
        (0.5, w06_collapse_smooth),
        (1.0, w06_modifier_view("SM_lantern_base", target=(0, 0, 0.1), dist=0.6, rot=(62, 0, 28))),
        (1.5, lambda: shoot("w06_bevel")),
        (0.5, w06_open("B")),
        (0.5, w06_collapse_smooth),
        (1.0, w06_modifier_view("SM_lantern_bars")),
        (1.5, lambda: shoot("w06_array")),
        (0.5, w06_open("C")),
        (0.5, w06_collapse_smooth),
        (1.0, w06_modifier_view("SM_lantern_roof", target=(0, 0, 0.2), dist=0.5, rot=(98, 0, 28))),
        (1.5, lambda: shoot("w06_solidify")),
        (0.5, w06_open("D")),
        (0.5, w06_collapse_smooth),
        (1.0, w06_modifier_view("SM_lantern_lug", target=(0, 0, 0.29), dist=0.2, rot=(80, 0, 20))),
        (1.5, lambda: shoot("w06_mirror")),
        (0.5, w06_open("E")),
        (0.5, w06_collapse_smooth),
        (1.0, w06_modifier_view("SM_lantern_base")),
        (0.5, w06_select_all),
        (1.5, lambda: shoot("w06_stats")),
        (0.5, w06_wire_render),
    ],
    "week07": [
        (1.5, w07_open("A")),
        (0.5, w07_outliner_env),
        (0.5, w07_pivot),
        (1.0, w07_view((-1.5, 0.6, 0.9), 6.5, (62, 0, -38))),
        (1.5, lambda: shoot("w07_pivot")),
        (0.5, w07_open("C")),
        (0.5, w07_outliner_env),
        (0.5, w07_linked),
        (0.2, w07_report),
        (1.0, w07_view((-0.4, 0.4, 1.0), 9.5, (58, 0, -30))),
        (1.5, lambda: shoot("w07_linked")),
        (0.5, w07_view((0.2, 1.6, 0.8), 6.0, (60, 0, -20))),
        (0.8, w07_snapping),
        (1.5, lambda: shoot("w07_snapping")),
        (0.5, w07_open("D")),
        (0.5, w07_array),
        (1.0, w07_view((1.3, 1.2, 1.5), 6.0, (72, 0, 30))),
        (1.5, lambda: shoot("w07_array")),
        (0.5, w07_open("E")),
        (0.5, w07_outliner_env),
        (0.5, w07_stats),
        (1.0, w07_view((-0.1, 0.2, 1.0), 10.0, (60, 0, 40))),
        (1.5, lambda: shoot("w07_stats")),
        (0.5, w07_wire_render),
    ],
    "week08": [
        (1.5, w08_open("A")),
        (0.5, w08_outliner),
        (0.5, w08_reference),
        (1.0, w08_view((0, 0, 0.85), 2.6, axis="FRONT")),
        (1.5, lambda: shoot("w08_reference")),
        (0.5, w08_open("B")),
        (0.5, w08_outliner),
        (0.5, w08_edit("SK_keeper_head", "VERT")),
        (0.5, w08_tab("MODIFIER")),
        (1.0, w08_view((0.05, 0, 1.2), 0.9, rot=(70, 0, 25), persp=True)),
        (1.5, lambda: shoot("w08_mirror")),
        (0.5, w08_open("C")),
        (0.5, w08_edit("SK_keeper_coat", "EDGE")),
        (0.5, w08_tab("MODIFIER")),
        (1.0, w08_view((0, 0, 0.8), 1.9, axis="FRONT")),
        (0.8, w08_hover_coat_edge),
        (0.5, lambda: key("R", ctrl=True)),
        (0.5, w08_hover_coat_edge),
        (0.5, lambda: win().event_simulate(type="WHEELUPMOUSE", value="PRESS", x=_POS[0], y=_POS[1])),
        (1.0, lambda: shoot("w08_loopcut_live")),
        (0.3, lambda: key("ESC")),
        (0.3, lambda: key("ESC")),
        (0.5, w08_object_mode),
        (0.5, w08_edit("SK_keeper_coat", "EDGE", w08_upper_ring)),
        (1.0, w08_view((0, 0, 0.8), 2.1, axis="RIGHT")),
        (1.5, lambda: shoot("w08_coat_ring")),
        (0.5, w08_open("E")),
        (0.5, w08_edit("SK_keeper_boot", "FACE", w08_toe)),
        (1.0, w08_view((0.1, -0.15, 0.15), 1.0, rot=(75, 0, -40), persp=True)),
        (0.5, w08_hover_centre),
        (0.5, lambda: key("E")),
        (0.3, w08_hover_centre),
        (0.3, lambda: typ("0.05")),
        (1.0, lambda: shoot("w08_extrude_live")),
        (0.3, lambda: key("ESC")),
        (0.3, w08_report("after_esc")),
        (0.3, lambda: bpy.ops.ed.undo()),
        (0.5, w08_object_mode),
        (0.5, w08_open("E")),
        (0.5, w08_edit("SK_keeper_head", "VERT", lambda bm, o: bm.verts)),
        (1.0, w08_view((0.05, 0, 1.2), 0.9, rot=(70, 0, 25), persp=True)),
        (0.5, w08_merge_menu),
        (1.0, lambda: shoot("w08_merge_menu")),
        (0.3, lambda: key("ESC")),
        (0.5, w08_open("D")),
        (0.5, w08_outliner),
        (0.5, w08_pivot),
        (1.0, w08_view((0.2, 0, 0.85), 2.4, axis="FRONT")),
        (1.5, lambda: shoot("w08_pivot")),
        (0.5, w08_open("E")),
        (0.5, w08_outliner),
        (0.5, w08_stats),
        (1.0, w08_view((0.05, 0, 0.75), 3.2, rot=(78, 0, 30), persp=True)),
        (1.5, lambda: shoot("w08_stats")),
        (0.5, w08_wire_render),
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
