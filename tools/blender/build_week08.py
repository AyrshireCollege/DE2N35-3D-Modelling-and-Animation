"""Week 8: Character I (Last Light keeper, PS1 overlapping pieces).

    blender -b --factory-startup --python tools/blender/build_week08.py -- RAW_DIR

Starts from week03_partB (char_keeper_blockout_v001: the Week 3 blockout and its
turnaround cameras) and does what the Week 8 tutorial does by hand. Students save it
as char_keeper_v001.blend.

Part A  blockout hidden, front and side reference images at 540 px per m   -> week08_partA.blend
Part B  head: half a box, Mirror + Clipping, loops, bevelled corners, nose -> week08_partB.blend
Part C  coat: 8-sided cylinder, Triangle Fan caps, rings scaled to the refs -> week08_partC.blend
Part D  arm and mitten hand, shoulder pivot, A-pose, Mirror Object coat    -> week08_partD.blend
Part E  boots, origin on the floor, parent to the coat, check and count    -> week08_partE.blend

Every number the page quotes is recorded in examples/last-light/stats.json
under week08. Renders for the page go to RAW_DIR.
"""

import math
import sys
from math import radians
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bmesh  # noqa: E402
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
import ll_common as ll  # noqa: E402

WEEK = 8
ll.check_version()
RAW = Path(ll.script_args()[0]) if ll.script_args() else ll.REPO / "tools" / "blender" / "_raw"
RAW.mkdir(parents=True, exist_ok=True)
EPS = 1e-4
REF_DIR = ll.REPO / "public" / "examples"
PX_PER_M = 540


class _Objects:
    """bpy.data.objects looked up fresh each time (a file load frees the old one)."""

    def __getitem__(self, name):
        return bpy.data.objects[name]

    def __iter__(self):
        return iter(list(bpy.data.objects))


O = _Objects()


# Helpers ---------------------------------------------------------------------------------
def select(*objs):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.hide_set(False)
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]


def tris(*objs):
    return ll.tri_count(list(objs))


def edit(o):
    select(o)
    bpy.ops.object.mode_set(mode="EDIT")
    bm = bmesh.from_edit_mesh(o.data)
    bm.normal_update()
    return bm


def done(o):
    bmesh.update_edit_mesh(o.data)
    bpy.ops.object.mode_set(mode="OBJECT")


def W(o, v):
    return o.matrix_world @ v


def loop_cut(bm, o, axis, world_value):
    """Ctrl+R, then the loop typed to a Global Median (N sidebar), as in Week 5.
    Valid while the object has no rotation and its scale is applied."""
    assert all(abs(r) < EPS for r in o.rotation_euler) and all(abs(s - 1) < EPS for s in o.scale)
    no = Vector((0, 0, 0))
    no[axis] = 1
    co = Vector((0, 0, 0))
    co[axis] = world_value - o.location[axis]
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no)


def even_cuts(bm, o, axis, lo, hi, n):
    """Ctrl+R with n cuts, clicked and right-clicked: n loops evenly spaced (world lo..hi)."""
    vals = [lo + (hi - lo) * (k + 1) / (n + 1) for k in range(n)]
    for v in vals:
        loop_cut(bm, o, axis, v)
    return [round(v, 4) for v in vals]


def ring(bm, o, z):
    """Alt+click a horizontal ring: the verts at world height z, without a cap's centre vertex."""
    vs = [v for v in bm.verts if abs(W(o, v.co).z - z) < EPS]
    return [v for v in vs if len(v.link_edges) < 6 or not all(
        abs(W(o, e.other_vert(v).co).z - z) < EPS for e in v.link_edges)]


def scale_about(verts, centre, sx=1.0, sy=1.0, sz=1.0, clip_x=False):
    for v in verts:
        d = v.co - centre
        on_mirror = clip_x and abs(v.co.x) < EPS
        v.co = centre + Vector((0 if on_mirror else d.x * sx, d.y * sy, d.z * sz))
        if on_mirror:
            v.co.x = 0.0


def add_cube(name, dims, loc_):
    """Add > Mesh > Cube, N sidebar Dimensions and Location, Ctrl+A > Scale."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc_)
    o = bpy.context.active_object
    o.name = name
    o.dimensions = dims
    select(o)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return o


def mesh_check(o, evaluated=True):
    """Non-manifold edges, loose verts, n-gons and faces lying on the X = 0 plane."""
    src = o.evaluated_get(bpy.context.evaluated_depsgraph_get()) if evaluated else o
    me = src.to_mesh()
    bm = bmesh.new()
    bm.from_mesh(me)
    out = {"non_manifold_edges": sum(1 for e in bm.edges if not e.is_manifold),
           "loose_verts": sum(1 for v in bm.verts if not v.link_edges),
           "ngons": sum(1 for f in bm.faces if len(f.verts) > 4),
           "faces_on_x0": sum(1 for f in bm.faces if all(abs(v.co.x) < EPS for v in f.verts)),
           "verts": len(bm.verts), "faces": len(bm.faces)}
    bm.free()
    src.to_mesh_clear()
    return out


def world_bounds(objs):
    dg = bpy.context.evaluated_depsgraph_get()
    pts = []
    for o in objs:
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        pts += [ev.matrix_world @ v.co for v in me.vertices]
        ev.to_mesh_clear()
    lo = [round(min(p[i] for p in pts), 4) for i in range(3)]
    hi = [round(max(p[i] for p in pts), 4) for i in range(3)]
    return lo, hi


def loc(o):
    return [round(v, 4) for v in o.matrix_world.translation]


def piece(o):
    lo, hi = world_bounds([o])
    return {"tris": tris(o), "origin": loc(o), "bounds": [lo, hi],
            "rotation_deg": [round(math.degrees(a), 2) for a in o.rotation_euler],
            "modifiers": [m.type for m in o.modifiers]}


def add_reference(name, png, rot_z, location):
    """Add > Image > Reference (aligned to the view), then Object Data:
    Size, Opacity; Object > Visibility > Selectable off."""
    img = bpy.data.images.load(str(REF_DIR / png))
    e = bpy.data.objects.new(name, None)
    bpy.context.view_layer.active_layer_collection.collection.objects.link(e)
    e.empty_display_type = "IMAGE"
    e.data = img
    e.empty_image_offset = (-0.5, -0.5)            # the operator's default: centred
    e.rotation_euler = (radians(90), 0, radians(rot_z))
    w, h = img.size
    e.empty_display_size = max(w, h) / PX_PER_M     # 972 px / 540 px per m = 1.8 m
    e.location = location
    e.use_empty_image_alpha = True
    e.color[3] = 0.5
    e.hide_select = True
    return e, (w, h)


# Part A: set up the file and the reference images ----------------------------------------
ll.open_checkpoint("week03_partB.blend")
scene = bpy.context.scene
layer = bpy.context.view_layer
blockout = bpy.data.collections["CHAR_keeper"]
ll.record(WEEK, "start_blockout", {"objects": len(blockout.objects), "tris": tris(*blockout.objects)})
# Outliner: double-click CHAR_keeper, rename it BLOCKOUT_keeper, click its eye.
blockout.name = "BLOCKOUT_keeper"
layer.layer_collection.children["BLOCKOUT_keeper"].hide_viewport = True
# Right-click Scene Collection > New Collection, rename it CHAR_keeper, click it.
char = bpy.data.collections.new("CHAR_keeper")
scene.collection.children.link(char)
# References live in their own collection so they're easy to hide.
refs = bpy.data.collections.new("REF")
scene.collection.children.link(refs)
layer.active_layer_collection = layer.layer_collection.children["REF"]
# Front image behind the character (it faces -Y), centred on X, ground line on Z = 0.
# The sheet runs from z -0.05 to 1.75 m, so its centre is at z 0.85.
ref_front, size_f = add_reference("REF_front", "LastLight_Ref_Keeper_front.png", 0, (0, 0.6, 0.85))
ref_side, size_s = add_reference("REF_side", "LastLight_Ref_Keeper_side.png", 90, (-0.6, 0, 0.85))
ll.record(WEEK, "ref_images", {"front_px": list(size_f), "side_px": list(size_s), "px_per_m": PX_PER_M,
                               "size_m": round(ref_front.empty_display_size, 4),
                               "front_location": list(ref_front.location), "side_location": list(ref_side.location),
                               "opacity": round(ref_front.color[3], 2),
                               "z_range": [round(0.85 - 0.9, 3), round(0.85 + 0.9, 3)]})
layer.active_layer_collection = layer.layer_collection.children["CHAR_keeper"]
ll.save_checkpoint(WEEK, "A")

# Part B: the head --------------------------------------------------------------------------
# The Week 3 head block: 0.36 wide, 0.34 deep, 0.32 tall, chin 1.05, top 1.37.
head = add_cube("SK_keeper_head", (0.36, 0.34, 0.32), (0, 0, 1.21))
bm = edit(head)
loop_cut(bm, head, 0, 0.0)          # Ctrl+R over a top edge, click, right-click: the centre loop
left = [v for v in bm.verts if W(head, v.co).x < -EPS]
bmesh.ops.delete(bm, geom=left, context="VERTS")   # Alt+Z, box-select the left half, X > Vertices
done(head)
ll.record(WEEK, "head_half", {"verts": len(head.data.vertices), "faces": len(head.data.polygons)})
mir = head.modifiers.new("Mirror", "MIRROR")
ll.record(WEEK, "mirror_defaults", {"axis": list(mir.use_axis), "clipping": mir.use_clip,
                                    "merge": mir.use_mirror_merge, "merge_threshold": round(mir.merge_threshold, 5)})
mir.use_clip = True                 # tick Clipping
ll.record(WEEK, "head_box_tris", tris(head))
# Two loops across the face, typed to Global Median Z: 1.25 (top of the collar) and 1.31 (under the eyes).
bm = edit(head)
loop_cut(bm, head, 2, 1.25)
loop_cut(bm, head, 2, 1.31)
done(head)
# Two upright loops: Ctrl+R over a front horizontal edge, 2 cuts: X 0.06 and 0.12.
bm = edit(head)
up = even_cuts(bm, head, 0, 0.0, 0.18, 2)
done(head)
# Round the head without n-gons: front view, Alt+Z, box-select the outer column (X 0.18), S Y 0.7.
bm = edit(head)
outer = [v for v in bm.verts if abs(W(head, v.co).x - 0.18) < EPS]
scale_about(outer, Vector((0.18, 0, 0)), 1, 0.7, 1)
done(head)
# The nose column: Alt+click the inner upright loop and type Median X 0.04 (8 cm nose when mirrored).
bm = edit(head)
for v in bm.verts:
    if abs(W(head, v.co).x - up[0]) < EPS:
        v.co.x = 0.04 - head.location.x
done(head)
ll.record(WEEK, "head_round", {"upright_loops": up, "outer_scale_y": 0.7, "tris_after": tris(head),
                               "outer_y": round(max(abs(W(head, v.co).y) for v in head.data.vertices
                                                    if abs(W(head, v.co).x - 0.18) < EPS), 4)})
# Nose: face select, click the front face between X 0 and 0.04, Z 1.25 and 1.31; E, 0.05, Enter.
bm = edit(head)
bpy.ops.mesh.select_mode(type="FACE")
nose = [f for f in bm.faces if f.normal.y < -0.9 and 0 < W(head, f.calc_center_median()).x < 0.04
        and 1.25 < W(head, f.calc_center_median()).z < 1.31]
assert len(nose) == 1, len(nose)
for f in bm.faces:
    f.select_set(False)
nose[0].select_set(True)
bmesh.update_edit_mesh(head.data)
faces_before = len(bm.faces)
# E on faces = Extrude Region along the normal; the operator honours the Mirror's Clipping.
bpy.ops.mesh.extrude_region_move(TRANSFORM_OT_translate={"value": (0, -0.05, 0)})
bm = bmesh.from_edit_mesh(head.data)
new_faces = len(bm.faces) - faces_before
# S 0.75: the tip shrinks round its middle; Clipping keeps the centre-line verts on X = 0.
tip = [f for f in bm.faces if f.select]
assert len(tip) == 1
c = tip[0].calc_center_median()
scale_about(tip[0].verts, c, 0.75, 1, 0.75, clip_x=True)
done(head)
ll.record(WEEK, "nose", {"faces_added": new_faces, "tip_y": round(min(W(head, v.co).y for v in head.data.vertices), 4)})
ll.record(WEEK, "head_check", mesh_check(head))
ll.record(WEEK, "partB_head", piece(head))
ll.save_checkpoint(WEEK, "B")

# Part C: the coat --------------------------------------------------------------------------
# Add > Mesh > Cylinder; Adjust Last Operation: Vertices 8, Radius 0.33, Depth 0.95,
# Cap Fill Type Triangle Fan, Location 0, 0, 0.775 (hem 0.30 to shoulders 1.25).
bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.33, depth=0.95, end_fill_type="TRIFAN",
                                    location=(0, 0, 0.775))
coat = bpy.context.active_object
coat.name = "SK_keeper_coat"
ll.record(WEEK, "coat_cylinder", {"tris": tris(coat), "first_vertex": [round(v, 3) for v in coat.data.vertices[0].co]})
bm = edit(coat)
# Shoulders: Alt+click the top ring; S X 0.7, S Y 0.55 (wider than deep, as shoulders are).
top = ring(bm, coat, 1.25)
assert len(top) == 8, len(top)
scale_about(top, Vector((0, 0, 0.475)), 0.7, 0.55, 1)
# Two rings: Ctrl+R over a side edge, 2 cuts, click, right-click.
cuts = even_cuts(bm, coat, 2, 0.30, 1.25, 2)
done(coat)
bm = edit(coat)
r1, r2 = ring(bm, coat, cuts[0]), ring(bm, coat, cuts[1])
before = {k: round(max(abs(W(coat, v.co).x) for v in r), 4) for k, r in (("low", r1), ("high", r2))}
# Alt+click the upper ring, S Shift+Z 1.05: a fuller chest, without moving the ring up or down.
scale_about(r2, Vector((0, 0, r2[0].co.z)), 1.05, 1.05, 1)
done(coat)
bm = edit(coat)
after = {k: round(max(abs(W(coat, v.co).x) for v in ring(bm, coat, z)), 4) for k, z in (("low", cuts[0]), ("high", cuts[1]))}
done(coat)
ll.record(WEEK, "coat_rings", {"cuts_z": cuts, "half_width_before": before, "half_width_after": after})
ll.record(WEEK, "coat_check", mesh_check(coat))
ll.record(WEEK, "partC_coat", piece(coat))
ll.save_checkpoint(WEEK, "C")

# Part D: arm and mitten hand ----------------------------------------------------------------
# Add > Mesh > Cylinder: Vertices 6, Radius 0.065, Depth 0.56, Triangle Fan, Location 0.27, 0, 0.9
# (the arm hangs straight down first, over the front reference: shoulder 1.18, wrist 0.62).
bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.065, depth=0.56, end_fill_type="TRIFAN",
                                    location=(0.27, 0, 0.9))
arm = bpy.context.active_object
arm.name = "SK_keeper_arm"
bm = edit(arm)
elbow = even_cuts(bm, arm, 2, 0.62, 1.18, 1)    # Ctrl+R, 1 cut: the elbow ring
done(arm)
bm = edit(arm)
cuff = ring(bm, arm, 0.62)                       # Alt+click the bottom ring, S 1.2: the cuff flares
assert len(cuff) == 6
scale_about(cuff, Vector((0, 0, -0.28)), 1.2, 1.2, 1)
done(arm)
ll.record(WEEK, "arm_straight", {"tris": tris(arm), "elbow_z": elbow})

# Mitten: Add Cube, Dimensions 0.07, 0.11, 0.13, Location 0.27, 0, 0.575 (top 2 cm up inside the cuff).
hand = add_cube("SK_keeper_hand", (0.07, 0.11, 0.13), (0.27, 0, 0.575))
bm = edit(hand)
even_cuts(bm, hand, 2, 0.51, 0.64, 1)            # Ctrl+R, 1 cut round the middle
done(hand)
bm = edit(hand)
bpy.ops.mesh.select_mode(type="FACE")
thumb = [f for f in bm.faces if f.normal.y < -0.9 and W(hand, f.calc_center_median()).z > 0.575]
assert len(thumb) == 1
for f in bm.faces:
    f.select_set(False)
thumb[0].select_set(True)
bmesh.update_edit_mesh(hand.data)
bpy.ops.mesh.extrude_region_move(TRANSFORM_OT_translate={"value": (0, -0.04, 0)})   # E, 0.04
bm = bmesh.from_edit_mesh(hand.data)
tipf = [f for f in bm.faces if f.select][0]
scale_about(tipf.verts, tipf.calc_center_median(), 0.7, 1, 0.7)                     # S 0.7
done(hand)
ll.record(WEEK, "hand", {"tris": tris(hand), "dims": ll.dimensions(hand)})

# Hand follows arm: click the hand, Shift+click the arm, Ctrl+P > Object.
select(arm, hand)
bpy.context.view_layer.objects.active = arm
bpy.ops.object.parent_set(type="OBJECT", keep_transform=True)
# Shoulder pivot: Edit Mode, click the centre vertex of the top cap, Shift+S > Cursor to Selected,
# Tab, Object > Set Origin > Origin to 3D Cursor.
bm = edit(arm)
cap = [v for v in bm.verts if abs(W(arm, v.co).z - 1.18) < EPS and abs(W(arm, v.co).x - 0.27) < EPS
       and abs(W(arm, v.co).y) < EPS]
assert len(cap) == 1
shoulder = W(arm, cap[0].co).copy()
done(arm)
scene.cursor.location = shoulder
select(arm)
bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
scene.cursor.location = (0, 0, 0)                # Shift+C
assert (hand.matrix_world.translation - Vector((0.27, 0, 0.575))).length < EPS
# A-pose: N sidebar Rotation Y -35 (the hand swings out to +X).
arm.rotation_euler.y = radians(-35)
bpy.context.view_layer.update()
hand_pos = hand.matrix_world.translation
assert hand_pos.x > 0.27, hand_pos
ll.record(WEEK, "a_pose", {"shoulder": [round(v, 4) for v in shoulder], "rotation_y": -35,
                           "hand_centre": [round(v, 4) for v in hand_pos]})
# Both arms: Mirror on the arm and on the hand, Mirror Object = SK_keeper_coat (Week 6).
for o in (arm, hand):
    m = o.modifiers.new("Mirror", "MIRROR")
    m.mirror_object = coat
ll.record(WEEK, "partD_arm", piece(arm))
ll.record(WEEK, "partD_hand", piece(hand))
ll.record(WEEK, "arm_check", mesh_check(arm))
ll.record(WEEK, "hand_check", mesh_check(hand))
ll.save_checkpoint(WEEK, "D")

# Part E: boots, assemble, check -------------------------------------------------------------
# Boot: Add Cube, Dimensions 0.15, 0.2, 0.4, Location 0.1, 0, 0.2 (top 10 cm up inside the coat).
boot = add_cube("SK_keeper_boot", (0.15, 0.2, 0.4), (0.1, 0, 0.2))
bm = edit(boot)
loop_cut(bm, boot, 2, 0.1)      # Ctrl+R, click, right-click, then type Median Z 0.1: the top of the foot
done(boot)
bm = edit(boot)
bpy.ops.mesh.select_mode(type="FACE")
toe = [f for f in bm.faces if f.normal.y < -0.9 and W(boot, f.calc_center_median()).z < 0.1]
assert len(toe) == 1
for f in bm.faces:
    f.select_set(False)
toe[0].select_set(True)
bmesh.update_edit_mesh(boot.data)
bpy.ops.mesh.extrude_region_move(TRANSFORM_OT_translate={"value": (0, -0.1, 0)})   # E, 0.1
done(boot)
# Origin to the floor between the feet (3D cursor at 0, 0, 0), then Mirror (X, the default).
select(boot)
bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
boot.modifiers.new("Mirror", "MIRROR")
ll.record(WEEK, "partE_boot", piece(boot))
ll.record(WEEK, "boot_check", mesh_check(boot))

# The coat's origin to the floor too, then parent everything to it (Ctrl+P > Object, coat active).
select(coat)
bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
select(head, arm, boot, coat)
bpy.context.view_layer.objects.active = coat
bpy.ops.object.parent_set(type="OBJECT", keep_transform=True)

# Merge by Distance on every piece (the old rule 4 check), then count.
pieces = [coat, head, arm, hand, boot]
counts_before = {o.name: len(o.data.vertices) for o in pieces}
select(*pieces)
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.remove_doubles(threshold=0.0001)
bpy.ops.object.mode_set(mode="OBJECT")
ll.record(WEEK, "merge_removed", {o.name: counts_before[o.name] - len(o.data.vertices) for o in pieces})
ll.record(WEEK, "final_pieces", {o.name: {"tris": tris(o), "parent": o.parent.name if o.parent else None,
                                         "origin": loc(o)} for o in pieces})
ll.record(WEEK, "final_checks", {o.name: mesh_check(o) for o in pieces})
lo, hi = world_bounds(pieces)
ll.record(WEEK, "final_bounds", [lo, hi])
ll.record(WEEK, "final_height_m", round(hi[2] - lo[2], 4))
ll.record(WEEK, "final_tris", tris(*pieces))
ll.record(WEEK, "final_objects", len(pieces))
ll.record(WEEK, "coat_origin", loc(coat))
ll.save_checkpoint(WEEK, "E")
print("WEEK08 checkpoints saved", tris(*pieces))


# Renders ---------------------------------------------------------------------------------
import json  # noqa: E402
from bpy_extras.object_utils import world_to_camera_view  # noqa: E402


def setup_workbench():
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading
    sh.light, sh.studio_light = "STUDIO", "rim.sl"
    sh.color_type = "MATERIAL"
    sh.show_shadows, sh.show_cavity, sh.show_object_outline = False, True, True
    sc.world = sc.world or bpy.data.worlds.new("World")
    sc.world.color = (1, 1, 1)
    sc.view_settings.view_transform = "Standard"
    sc.render.film_transparent = False
    for col in ("BLOCKOUT_keeper", "PROPS"):
        if col in bpy.data.collections:
            for o in bpy.data.collections[col].objects:
                o.hide_render = True
    return sc


def add_camera(name, loc_, target, lens=50, ortho=None):
    sc = bpy.context.scene
    cam = bpy.data.objects.new(name, bpy.data.cameras.new(name))
    sc.collection.objects.link(cam)
    cam.location = loc_
    cam.data.lens = lens
    cam.rotation_euler = (Vector(target) - Vector(loc_)).to_track_quat("-Z", "Y").to_euler()
    if ortho:
        cam.data.type, cam.data.ortho_scale = "ORTHO", ortho
    return cam


THREE_Q = ((2.0, -3.3, 1.45), (0.05, 0, 0.7), 50)

# Progress after each part, same 3/4 camera
for part in "BCDE":
    ll.open_checkpoint(f"week08_part{part}.blend")
    setup_workbench()
    cam = add_camera("CAM_r", *THREE_Q)
    ll.render_still(RAW / f"w08_prog_{part}.png", engine="BLENDER_WORKBENCH", resolution=(640, 800), camera=cam)

# Model over the reference: ortho at exactly 540 px per m, framed like the reference PNGs
ll.open_checkpoint("week08_partE.blend")
setup_workbench()
for name, loc_, target in (("front", (0, -5, 0.85), (0, 0, 0.85)), ("side", (5, 0, 0.85), (0, 0, 0.85))):
    cam = add_camera(f"CAM_{name}", loc_, target, ortho=972 / PX_PER_M)
    ll.render_still(RAW / f"w08_ortho_{name}.png", engine="BLENDER_WORKBENCH", resolution=(480, 972), camera=cam)

# Blockout beside the new keeper (same camera), for the before/after
ll.open_checkpoint("week08_partE.blend")
sc = setup_workbench()
for o in bpy.data.collections["BLOCKOUT_keeper"].objects:
    o.hide_render = False
for o in bpy.data.collections["CHAR_keeper"].objects:
    o.hide_render = True
cam = add_camera("CAM_r", *THREE_Q)
ll.render_still(RAW / "w08_blockout.png", engine="BLENDER_WORKBENCH", resolution=(640, 800), camera=cam)

# Exploded view: the five pieces pulled apart, front 3/4, with label anchors
ll.open_checkpoint("week08_partE.blend")
sc = setup_workbench()
OFF = {"SK_keeper_head": (0, 0, 0.32), "SK_keeper_coat": (0, 0, 0), "SK_keeper_arm": (0.28, 0, 0.12),
       "SK_keeper_hand": (0.12, 0, -0.06), "SK_keeper_boot": (0, 0, -0.3)}
for n, d in OFF.items():
    o = O[n]
    if o.parent is None or n == "SK_keeper_hand":
        o.location += Vector(d) if n != "SK_keeper_hand" else Vector((0, 0, 0))
    else:
        o.location += Vector(d)
# The hand is a child of the arm: shift it further along the arm.
O["SK_keeper_hand"].location.z -= 0.12
bpy.context.view_layer.update()
cam = add_camera("CAM_x", (2.3, -3.6, 1.0), (0.1, 0, 0.62), 40)
ll.render_still(RAW / "w08_exploded.png", engine="BLENDER_WORKBENCH", resolution=(1400, 1100), camera=cam)
spots = {}
for n in OFF:
    ev = O[n].evaluated_get(bpy.context.evaluated_depsgraph_get())
    me = ev.to_mesh()
    pts = [ev.matrix_world @ v.co for v in me.vertices]
    ev.to_mesh_clear()
    right = [q for q in pts if q.x > 0.02] or pts      # the +X copy of a mirrored piece
    mid = sum(right, Vector()) / len(right)
    p = world_to_camera_view(sc, cam, mid)
    spots[n] = [round(p.x * 1400), round((1 - p.y) * 1100), tris(O[n])]
(RAW / "w08_exploded.json").write_text(json.dumps(spots, indent=1))

# Line-up: the keeper beside the 1.6 m height stick (the show-and-tell set-up)
ll.open_checkpoint("week08_partE.blend")
sc = setup_workbench()
stick = O["REF_height_1.6m"]
stick.hide_render = False
stick.location = (-0.9, 0, 0.8)
cam = add_camera("CAM_line", (-0.3, -6, 0.85), (-0.3, 0, 0.85), ortho=2.0)
ll.render_still(RAW / "w08_lineup.png", engine="BLENDER_WORKBENCH", resolution=(1000, 1000), camera=cam)
print("WEEK08 OK", RAW)
