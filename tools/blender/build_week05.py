"""Week 5: greybox in Edit Mode (Last Light).

    blender -b --factory-startup --python tools/blender/build_week05.py -- RAW_DIR

Starts from week04_partB (the master scene) and does what the Week 5 tutorial
does by hand. Loop cuts are made with bisect at the exact positions the page
tells students to type into the N sidebar (Median), which is what a loop cut
plus a typed Median gives.

Part A  one back wall instead of three boxes, scale applied   -> week05_partA.blend
Part B  doorway: 3 loop cuts, delete faces, Bridge Edge Loops,
        delete the two floor faces                            -> week05_partB.blend
Part C  window through the left wall (same recipe)            -> week05_partC.blend
Part D  table from one cube: bevel, inset, loop cuts, extrude -> week05_partD.blend
Part E  table into the room, every camera checked, versions   -> week05_partE.blend

Renders for the page go to RAW_DIR.
"""

import sys
from math import radians
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bmesh  # noqa: E402
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
import ll_common as ll  # noqa: E402

WEEK = 5
ll.check_version()
RAW = Path(ll.script_args()[0]) if ll.script_args() else ll.REPO / "tools" / "blender" / "_raw"
RAW.mkdir(parents=True, exist_ok=True)
EPS = 1e-4


def select_only(o):
    bpy.ops.object.select_all(action="DESELECT")
    o.select_set(True)
    bpy.context.view_layer.objects.active = o


def apply_scale(o):
    select_only(o)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)


def edit(o):
    select_only(o)
    bpy.ops.object.mode_set(mode="EDIT")
    bm = bmesh.from_edit_mesh(o.data)
    bm.normal_update()
    return bm


def done(o):
    bmesh.update_edit_mesh(o.data)
    bpy.ops.object.mode_set(mode="OBJECT")


def loop_cut(bm, o, axis, world_value):
    """A loop cut slid to a typed global position (N sidebar › Median, Global)."""
    local = world_value - o.location[axis]  # scale is applied and there is no rotation
    no = Vector((0, 0, 0))
    no[axis] = 1
    co = Vector((0, 0, 0))
    co[axis] = local
    geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
    bmesh.ops.bisect_plane(bm, geom=geom, plane_co=co, plane_no=no)


def centre(f, o):
    return o.matrix_world @ f.calc_center_median()


def problems(o):
    """Edges that don't have exactly two faces (non-manifold) and loose verts."""
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bad = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    loose = sum(1 for v in bm.verts if not v.link_edges)
    bm.free()
    return bad, loose


def stats(o):
    bad, loose = problems(o)
    return {"tris": ll.tri_count([o]), "faces": len(o.data.polygons),
            "dimensions": ll.dimensions(o), "non_manifold_edges": bad, "loose_verts": loose}


def select_faces(o, pick):
    """Deselect all (Alt+A), then select just the faces pick() accepts, as clicking them would."""
    bpy.ops.mesh.select_mode(type="FACE")
    bpy.ops.mesh.select_all(action="DESELECT")
    bm = bmesh.from_edit_mesh(o.data)
    bm.normal_update()
    chosen = [f for f in bm.faces if pick(f, centre(f, o))]
    for f in chosen:
        f.select_set(True)
    bmesh.update_edit_mesh(o.data)
    return chosen


def bridge_hole(o, is_door_face, threshold=None):
    """Delete the front and back faces of the opening, bridge the two hole loops,
    then (for a doorway) delete the faces left across the floor."""
    bm = edit(o)
    holes = [f for f in bm.faces if is_door_face(centre(f, o)) and abs(f.normal.y if o.dimensions.y < o.dimensions.x else f.normal.x) > 0.9]
    assert len(holes) == 2, len(holes)
    bmesh.ops.delete(bm, geom=holes, context="FACES")
    bmesh.update_edit_mesh(o.data)
    bpy.ops.mesh.select_mode(type="EDGE")   # 2: edge select, as on the page
    bpy.ops.mesh.select_all(action="DESELECT")
    bm = bmesh.from_edit_mesh(o.data)
    bm.select_mode = {"EDGE"}
    for e in bm.edges:  # the two hole loops (Alt+click, then Shift+Alt+click)
        if len(e.link_faces) == 1:
            e.select_set(True)
    bm.select_flush_mode()
    ll.record(WEEK, f"{o.name}_selected_edges", sum(e.select for e in bm.edges))
    bmesh.update_edit_mesh(o.data)
    before = len(bm.faces)
    bpy.ops.mesh.bridge_edge_loops()
    bm = bmesh.from_edit_mesh(o.data)
    bm.normal_update()
    ll.record(WEEK, f"{o.name}_bridge_new_faces", len(bm.faces) - before)
    if threshold:
        floor = [f for f in bm.faces if threshold(centre(f, o))]
        ll.record(WEEK, f"{o.name}_floor_faces", [[round(v, 3) for v in f.normal] for f in floor])
        bmesh.ops.delete(bm, geom=floor, context="FACES")
    done(o)


# Part A: one back wall ----------------------------------------------------------------
ll.open_checkpoint("week04_partB.blend")
scene = bpy.context.scene
layer = bpy.context.view_layer
for n in ("GREY_wall_back_L", "GREY_wall_back_R", "GREY_wall_back_top"):
    bpy.data.objects.remove(bpy.data.objects[n])
layer.active_layer_collection = layer.layer_collection.children["ENV"]
bpy.ops.mesh.primitive_cube_add()
wall = bpy.context.active_object
wall.name = "GREY_wall_back"
wall.dimensions = (4.4, 0.2, 3.0)
wall.location = (0, 2.1, 1.5)
ll.record(WEEK, "wall_scale_before_apply", [round(v, 4) for v in wall.scale])
apply_scale(wall)
assert tuple(round(v, 4) for v in wall.scale) == (1, 1, 1)
ll.save_checkpoint(WEEK, "A")
ll.record(WEEK, "partA_wall", stats(wall))

# Part B: the doorway ------------------------------------------------------------------
bm = edit(wall)
loop_cut(bm, wall, 0, -0.5)   # 2 cuts across the wall, then Median X -0.5 ...
loop_cut(bm, wall, 0, 0.5)    # ... and 0.5 (the door is 1.0 m wide)
loop_cut(bm, wall, 2, 2.1)    # 1 cut along the wall, Median Z 2.1 (the door is 2.1 m tall)
done(wall)
ll.record(WEEK, "partB_after_cuts", stats(wall))
bridge_hole(
    wall,
    lambda c: abs(c.x) < 0.5 and c.z < 2.1,
    threshold=lambda c: abs(c.x) < 0.5 and abs(c.z) < EPS,
)
ll.save_checkpoint(WEEK, "B")
ll.record(WEEK, "partB_wall", stats(wall))

# Part C: a window through the left wall -----------------------------------------------
left = bpy.data.objects["GREY_wall_left"]
ll.record(WEEK, "left_wall_scale_before_apply", [round(v, 4) for v in left.scale])
apply_scale(left)
bm = edit(left)
for y in (0.3, 0.9):      # window 0.6 m wide, centred over the table (y 0.6)
    loop_cut(bm, left, 1, y)
for z in (1.2, 2.1):      # sill 1.2 m, top 2.1 m (lines up with the door)
    loop_cut(bm, left, 2, z)
done(left)
bridge_hole(left, lambda c: 0.3 < c.y < 0.9 and 1.2 < c.z < 2.1)
ll.save_checkpoint(WEEK, "C")
ll.record(WEEK, "partC_left_wall", stats(left))

# Part D: a table from one cube, built where the old box was ---------------------------
bpy.data.objects.remove(bpy.data.objects["GREY_table"])
bpy.ops.mesh.primitive_cube_add()
table = bpy.context.active_object
table.name = "GREY_table"
table.dimensions = (1.0, 0.6, 0.05)
table.location = (-1.2, 0.6, 0.725)   # top surface at 0.75 m, the height on the room sheet
apply_scale(table)
ll.record(WEEK, "table_step1", stats(table))
# Bevel the top face's edges (Ctrl+B, Width 0.01, Segments 1)
edit(table)
assert len(select_faces(table, lambda f, c: f.normal.z > 0.9)) == 1
bpy.ops.mesh.bevel(offset=0.01, segments=1, affect="EDGES")
done(table)
ll.record(WEEK, "table_after_bevel", stats(table))
# Inset the bottom face (I, 0.04)
edit(table)
assert len(select_faces(table, lambda f, c: f.normal.z < -0.9)) == 1
bpy.ops.mesh.inset(thickness=0.04)
done(table)
ll.record(WEEK, "table_after_inset", stats(table))
# Two loop cuts each way, slid to X -1.2 +/- 0.40 and Y 0.6 +/- 0.20
bm = edit(table)
for x in (-1.6, -0.8):
    loop_cut(bm, table, 0, x)
for y in (0.4, 0.8):
    loop_cut(bm, table, 1, y)
done(table)
ll.record(WEEK, "table_after_cuts", stats(table))
# The four corner squares underneath, extruded 0.7 (down, along their normal)
edit(table)
corners = select_faces(table, lambda f, c: f.normal.z < -0.9 and abs(c.z - 0.70) < EPS
                       and 0.40 < abs(c.x + 1.2) < 0.46 and 0.20 < abs(c.y - 0.6) < 0.26)
assert len(corners) == 4, len(corners)
bpy.ops.mesh.extrude_region_move(TRANSFORM_OT_translate={"value": (0, 0, -0.7)})
done(table)
zs = [(table.matrix_world @ v.co).z for v in table.data.vertices]
ll.record(WEEK, "table_z_range", [round(min(zs), 4), round(max(zs), 4)])
assert abs(min(zs)) < EPS and abs(max(zs) - 0.75) < EPS, (min(zs), max(zs))
ll.save_checkpoint(WEEK, "D")
ll.record(WEEK, "partD_table", stats(table))

# Part E: origin on the floor, every camera checked, new version ------------------------
scene.cursor.location = (-1.2, 0.6, 0)   # N sidebar > View > 3D Cursor
select_only(table)
bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
scene.cursor.location = (0, 0, 0)
assert tuple(round(v, 4) for v in table.location) == (-1.2, 0.6, 0)
ll.save_checkpoint(WEEK, "E")
env = [o for o in bpy.data.collections["ENV"].objects]
ll.record(WEEK, "env_objects", sorted(o.name for o in env))
ll.record(WEEK, "env_tris", ll.tri_count(env))
ll.record(WEEK, "env_problems", {o.name: problems(o) for o in env if o.type == "MESH"})
ll.record(WEEK, "objects", len(scene.objects))
print("WEEK05 checkpoints saved")

# Renders ------------------------------------------------------------------------------
scene.render.engine = "BLENDER_WORKBENCH"
sh = scene.display.shading
sh.light, sh.color_type = "STUDIO", "MATERIAL"
sh.show_shadows, sh.show_cavity = True, True
for m in scene.timeline_markers:
    m.camera = None


def add_camera(name, loc, target, lens=35):
    cam = bpy.data.objects.new(name, bpy.data.cameras.new(name))
    scene.collection.objects.link(cam)
    cam.location = loc
    cam.data.lens = lens
    d = Vector(target) - Vector(loc)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return cam


# The pieces, seen from outside the room (the camera is outside the walls).
shots = {
    "door": add_camera("CAM_r_door", (0.9, -2.0, 1.7), (-0.1, 2.1, 1.1), 24),
    "window": add_camera("CAM_r_window", (-4.6, 1.8, 2.0), (-2.1, 0.6, 1.6), 35),
    "table": add_camera("CAM_r_table", (0.4, -1.2, 1.5), (-1.2, 0.6, 0.45), 35),
    "room": add_camera("CAM_r_room", (4.2, -5.0, 5.2), (-0.2, 0.6, 0.6), 30),
}
for o in bpy.data.collections["CHAR_keeper"].objects:
    o.hide_render = True
for name, cam in shots.items():
    ll.render_still(RAW / f"w05_{name}.png", engine="BLENDER_WORKBENCH", resolution=(1280, 720), camera=cam)

# Every storyboard camera again, with the keeper where Week 3 placed it.
KEEPER = {1: None, 2: ((0, 2.3, 0), 0), 3: ((0, 1.2, 0), 30), 4: ((0.3, 1.1, 0), 0),
          5: ((-0.55, 0.6, 0), -90), 6: ((-0.55, 0.6, 0), -90), 7: ((-0.55, 0.6, 0), -90),
          8: ((-0.55, 0.6, 0), -90)}
root = bpy.data.objects["keeper_coat"]
for shot, k in KEEPER.items():
    for o in bpy.data.collections["CHAR_keeper"].objects:
        o.hide_render = k is None
    if k:
        root.location, root.rotation_euler = k[0], (0, 0, radians(k[1]))
    ll.render_still(RAW / f"w05_check_{shot:02d}.png", engine="BLENDER_WORKBENCH",
                    resolution=(960, 540), camera=bpy.data.objects[f"CAM_{shot:02d}"])
print("WEEK05 OK", RAW)
