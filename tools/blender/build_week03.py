"""Week 3: combine the winning keeper, turnaround renders, greybox room, 8 shots.

    blender -b --factory-startup --python tools/blender/build_week03.py

Part A  open week02_partC, keep keeper B's head, hat, arms and legs, add a
        flared coat (truncated cone), set the origin on the floor, parent
        everything to the coat           -> week03_partA.blend (char_keeper_blockout)
Part B  orthographic front/side cameras for the turnaround sheet
                                         -> week03_partB.blend
Part C  new file: greybox room, append CHAR_keeper and PROPS
                                         -> week03_partC.blend
Part D  8 cameras from the shot table    -> week03_partD.blend
Part E  frame range, markers bound to cameras, storyboard renders
                                         -> week03_partE.blend

Every value here is the value printed in the page's tables.
"""

import sys
from math import atan2, degrees, radians, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
import ll_common as ll  # noqa: E402

WEEK = 3
ll.check_version()
RAW = Path(ll.script_args()[0]) if ll.script_args() else ll.REPO / "tools" / "blender" / "_raw"


def select_only(objs, active=None):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = active or objs[0]


# Part A: combine the winner ---------------------------------------------------------
ll.open_checkpoint("week02_partC.blend")
for name in ("CHAR_A_round", "CHAR_C_triangle"):
    col = bpy.data.collections[name]
    for o in list(col.objects):
        bpy.data.objects.remove(o)
    bpy.data.collections.remove(col)
keeper = bpy.data.collections["CHAR_B_square"]
keeper.name = "CHAR_keeper"
# Keeper B's lantern copy goes: in the story the keeper finds the lantern.
for o in list(keeper.objects):
    if o.name.startswith("SM_lantern"):
        bpy.data.objects.remove(o)
bpy.data.objects.remove(bpy.data.objects["B_body"])

layer = bpy.context.view_layer
layer.active_layer_collection = layer.layer_collection.children["CHAR_keeper"]
bpy.context.scene.cursor.location = (0, 0, 0)
bpy.ops.mesh.primitive_cone_add(radius1=0.33, radius2=0.2, depth=0.95, location=(0, 0, 0.775))
coat = bpy.context.active_object
coat.name = "keeper_coat"

# (name, dimensions, location, rotation degrees): typed in the N sidebar
EDITS = {
    "B_legs": ((0.36, 0.26, 0.40), (0, 0, 0.20), (0, 0, 0)),
    "B_arm_L": ((0.16, 0.16, 0.55), (0.29, 0, 0.84), (0, 8, 0)),
    "B_arm_R": ((0.16, 0.16, 0.55), (-0.29, 0, 0.84), (0, -8, 0)),
}
for name, (dims, loc, rot) in EDITS.items():
    o = bpy.data.objects[name]
    o.location = loc
    o.rotation_euler = tuple(radians(r) for r in rot)
    o.dimensions = dims
names = {"B_legs": "keeper_legs", "B_head": "keeper_head", "B_hat_brim": "keeper_hat_brim",
         "B_hat_top": "keeper_hat_top", "B_arm_L": "keeper_arm_L", "B_arm_R": "keeper_arm_R"}
for old, new in names.items():
    bpy.data.objects[old].name = new

# Origin on the floor: the coat's origin to the 3D cursor (0, 0, 0), then parent all to it.
select_only([coat])
bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
parts = [o for o in keeper.objects if o is not coat]
before = {o.name: o.matrix_world.translation.copy() for o in parts}
select_only(parts + [coat], active=coat)
bpy.ops.object.parent_set(type="OBJECT", keep_transform=False)
for o in parts:
    assert (o.matrix_world.translation - before[o.name]).length < 1e-6, o.name

# The height stick stays; PROPS stays hidden (master lantern).
ll.save_checkpoint(WEEK, "A")
zs = [(o.matrix_world @ Vector(c)).z for o in keeper.objects for c in o.bound_box]
xs = [(o.matrix_world @ Vector(c)).x for o in keeper.objects for c in o.bound_box]
ll.record(WEEK, "keeper_height_m", round(max(zs) - min(zs), 3))
ll.record(WEEK, "keeper_width_m", round(max(xs) - min(xs), 3))
ll.record(WEEK, "keeper_tris", ll.tri_count(list(keeper.objects)))
ll.record(WEEK, "keeper_parts", len(keeper.objects))

# Part B: orthographic turnaround cameras --------------------------------------------
scene = bpy.context.scene
scene.render.resolution_x = scene.render.resolution_y = 1080
scene.render.engine = "BLENDER_WORKBENCH"
scene.render.film_transparent = True
bpy.data.objects["REF_height_1.6m"].hide_render = True


def add_camera(name, loc, rot, lens=None, ortho=None):
    cam = bpy.data.objects.new(name, bpy.data.cameras.new(name))
    scene.collection.objects.link(cam)
    cam.location = loc
    cam.rotation_euler = tuple(radians(r) for r in rot)
    if ortho:
        cam.data.type = "ORTHO"
        cam.data.ortho_scale = ortho
    if lens:
        cam.data.lens = lens
    return cam


# Sheet renders (not saved in a checkpoint): outlines on, no cast shadows, so the
# shapes are easy to trace.
def sheet_look():
    sh = bpy.context.scene.display.shading
    sh.show_object_outline, sh.show_shadows, sh.show_cavity = True, False, True


cam_f = add_camera("CAM_turn_front", (0, -5, 0.8), (90, 0, 0), ortho=2.0)
cam_s = add_camera("CAM_turn_side", (5, 0, 0.8), (90, 0, 90), ortho=2.0)
ll.save_checkpoint(WEEK, "B")
RAW.mkdir(parents=True, exist_ok=True)
sheet_look()
ll.render_still(RAW / "turn_front.png", engine="BLENDER_WORKBENCH", resolution=(1080, 1080), camera=cam_f)
ll.render_still(RAW / "turn_side.png", engine="BLENDER_WORKBENCH", resolution=(1080, 1080), camera=cam_s)

# Lantern sheet views (same method, for the example prop sheet).
props = bpy.data.collections["PROPS"]
layer.layer_collection.children["PROPS"].hide_viewport = False
for o in keeper.objects:
    o.hide_render = True
for name, loc, rot in (("front", (0, -5, 0.175), (90, 0, 0)), ("side", (5, 0, 0.175), (90, 0, 90)),
                       ("top", (0, 0, 5), (0, 0, 0))):
    c = add_camera(f"CAM_lantern_{name}", loc, rot, ortho=0.4)
    ll.render_still(RAW / f"lantern_{name}.png", engine="BLENDER_WORKBENCH", resolution=(1080, 1080), camera=c)

# Part C: greybox room (new file) ------------------------------------------------------
scene = ll.new_scene()
ENV = ll.collection("ENV")
layer = bpy.context.view_layer
layer.active_layer_collection = layer.layer_collection.children["ENV"]
ROOM = [  # name, primitive, dimensions, location
    ("ENV_floor", "plane", (4.4, 4.4, 0), (0, 0, 0)),
    ("ENV_wall_back_L", "cube", (1.7, 0.2, 3.0), (-1.35, 2.1, 1.5)),
    ("ENV_wall_back_R", "cube", (1.7, 0.2, 3.0), (1.35, 2.1, 1.5)),
    ("ENV_wall_back_top", "cube", (1.0, 0.2, 0.9), (0, 2.1, 2.55)),
    ("ENV_wall_left", "cube", (0.2, 4.4, 3.0), (-2.1, 0, 1.5)),
    ("ENV_stair", "cylinder", (1.2, 1.2, 3.0), (1.3, 1.2, 1.5)),
    ("ENV_table", "cube", (1.0, 0.6, 0.75), (-1.2, 0.6, 0.375)),
]
ADD = {"plane": bpy.ops.mesh.primitive_plane_add, "cube": bpy.ops.mesh.primitive_cube_add,
       "cylinder": bpy.ops.mesh.primitive_cylinder_add}
for name, kind, dims, loc in ROOM:
    ADD[kind]()
    o = bpy.context.active_object
    o.name = name
    o.location = loc
    if kind == "plane":
        o.dimensions = (dims[0], dims[1], 0)
    else:
        o.dimensions = dims

# Click Scene Collection first: Append puts things in the active collection.
layer.active_layer_collection = layer.layer_collection
wk2 = str(ll.EXAMPLES / "week03_partA.blend")
bpy.ops.wm.append(directory=wk2 + "/Collection/", filename="CHAR_keeper")
bpy.ops.wm.append(directory=wk2 + "/Collection/", filename="PROPS")
layer.layer_collection.children["PROPS"].hide_viewport = False
root = bpy.data.objects["keeper_coat"]
lantern = bpy.data.objects["SM_lantern_base"]
lantern.location = (-1.2, 0.6, 0.75)
root.location = (0, 2.3, 0)
ll.save_checkpoint(WEEK, "C")
room_objs = [o for o in ENV.objects]
ll.record(WEEK, "room_tris", ll.tri_count(room_objs))

# Part D: one camera per shot ----------------------------------------------------------
def aim(loc, target):
    """Camera rotation (whole degrees) that looks from loc at target."""
    d = Vector(target) - Vector(loc)
    rx = degrees(atan2(sqrt(d.x ** 2 + d.y ** 2), -d.z))
    rz = (degrees(atan2(d.y, d.x)) - 90 + 180) % 360 - 180  # keep it between -180 and 180
    return (round(rx), 0, round(rz))


# shot, first frame, last frame, lens, camera location, look-at point, keeper location, keeper rot Z
SHOTS = [
    (1, 1, 72, 24, (1.2, -2.6, 1.5), (0, 2.1, 1.1), None, 0),
    (2, 73, 120, 50, (0.3, -0.9, 1.3), (0, 2.1, 1.1), (0, 2.3, 0), 0),
    (3, 121, 216, 35, (1.8, -1.8, 2.4), (0, 1.2, 0.8), (0, 1.2, 0), 30),
    (4, 217, 288, 24, (0.55, 1.95, 1.7), (-1.2, 0.6, 0.8), (0.3, 1.1, 0), 0),
    (5, 289, 360, 50, (0.4, -1.8, 1.2), (-0.8, 0.6, 0.9), (-0.55, 0.6, 0), -90),
    (6, 361, 432, 85, (-0.7, -0.7, 1.05), (-1.2, 0.6, 0.9), (-0.55, 0.6, 0), -90),
    (7, 433, 600, 24, (2.6, -2.8, 2.0), (-0.6, 0.8, 1.0), (-0.55, 0.6, 0), -90),
    (8, 601, 720, 24, (-0.3, -0.9, 0.5), (1.3, 1.2, 3.2), (-0.55, 0.6, 0), -90),
]
cams = {}
for shot, start, end, lens, loc, target, kloc, krot in SHOTS:
    rot = aim(loc, target)
    cams[shot] = add_camera(f"CAM_{shot:02d}", loc, rot, lens=lens)
    ll.record(WEEK, f"shot{shot:02d}_camera", {"lens": lens, "location": loc, "rotation": rot,
                                                "frames": [start, end]})
CAMS = ll.collection("CAMERAS")
for c in cams.values():
    ll.move_to(c, CAMS)
ll.save_checkpoint(WEEK, "D")

# Part E: frame range, markers, storyboard renders ------------------------------------
scene.frame_start, scene.frame_end = 1, 720
ll.record(WEEK, "fps", scene.render.fps)
ll.record(WEEK, "resolution", [scene.render.resolution_x, scene.render.resolution_y])
for shot, start, *_ in SHOTS:
    m = scene.timeline_markers.new(f"S{shot:02d}", frame=start)
    m.camera = cams[shot]
scene.render.engine = "BLENDER_WORKBENCH"
scene.display.shading.show_shadows = True
scene.display.shading.show_cavity = True
ll.save_checkpoint(WEEK, "E")

for shot, start, end, lens, loc, target, kloc, krot in SHOTS:
    scene.frame_set(start)
    hidden = kloc is None
    for o in bpy.data.collections["CHAR_keeper"].objects:
        o.hide_render = hidden
    if kloc:
        root.location = kloc
        root.rotation_euler = (0, 0, radians(krot))
    ll.render_still(RAW / f"board_{shot:02d}.png", engine="BLENDER_WORKBENCH", resolution=(960, 540), camera=cams[shot])
# Environment sheet views (plan and front elevation), rendered after the checkpoints.
for o in bpy.data.collections["CHAR_keeper"].objects:
    o.hide_render = False
root.location, root.rotation_euler = (-0.55, 0.6, 0), (0, 0, radians(-90))
scene.render.film_transparent = True
for m in scene.timeline_markers:  # bound markers would override the render camera
    m.camera = None
sheet_look()
# Greys with contrast for the plan and elevation (labels on the sheet say what each is).
TONES = {"ENV_floor": 0.85, "ENV_wall": 0.32, "ENV_stair": 0.55, "ENV_table": 0.62}
for o in bpy.data.objects:
    tone = next((v for k, v in TONES.items() if o.name.startswith(k)), 0.45)
    o.color = (tone, tone, tone, 1)
scene.display.shading.color_type = "OBJECT"
plan = add_camera("CAM_plan", (0, 0, 10), (0, 0, 0), ortho=5.0)
elev = add_camera("CAM_elevation", (0, -10, 1.6), (90, 0, 0), ortho=5.0)
ll.render_still(RAW / "room_plan.png", engine="BLENDER_WORKBENCH", resolution=(1080, 1080), camera=plan)
ll.render_still(RAW / "room_elevation.png", engine="BLENDER_WORKBENCH", resolution=(1080, 1080), camera=elev)
wide = add_camera("CAM_plan_wide", (0.3, -0.4, 10), (0, 0, 0), ortho=7.4)  # for the 180° diagram
ll.render_still(RAW / "room_plan_wide.png", engine="BLENDER_WORKBENCH", resolution=(1080, 1080), camera=wide)

# Two extra framings for the shot-size gallery (board look again).
sh = scene.display.shading
sh.color_type, sh.show_shadows, sh.show_object_outline = "MATERIAL", True, False
scene.render.film_transparent = False
for name, lens, loc, target in (("xws", 35, (5.5, -6.5, 4.0), (0, 0.5, 1.0)),
                                ("xcu", 85, (-1.2, 0.2, 0.95), (-1.2, 0.6, 0.92))):
    c = add_camera(f"CAM_size_{name}", loc, aim(loc, target), lens=lens)
    ll.render_still(RAW / f"size_{name}.png", engine="BLENDER_WORKBENCH", resolution=(960, 540), camera=c)
print("WEEK03 OK", RAW)
