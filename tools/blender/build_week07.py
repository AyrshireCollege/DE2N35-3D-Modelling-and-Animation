"""Week 7: environment kit (Last Light).

    blender -b --factory-startup --python tools/blender/build_week07.py -- RAW_DIR

Starts from week05_partE (the master scene, saved by students as
scene_lastlight_v004) and does what the Week 7 tutorial does by hand.

Part A  1 m grid: floor tile and wall piece, pivots on the grid corner   -> week07_partA.blend
Part B  doorway (2 m), window and corner pieces                         -> week07_partB.blend
Part C  the room from linked duplicates (Alt+D), one vertex-snapped     -> week07_partC.blend
Part D  spiral stair: one wedge step + Array (Shape Transform), column  -> week07_partD.blend
Part E  crate and barrel, table finished, GREY_ deleted, shots checked  -> week07_partE.blend

Every number the page quotes is recorded in examples/last-light/stats.json
under week07. Renders for the page go to RAW_DIR.
"""

import math
import sys
from math import radians
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bmesh  # noqa: E402
import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
import ll_common as ll  # noqa: E402

WEEK = 7
ll.check_version()
RAW = Path(ll.script_args()[0]) if ll.script_args() else ll.REPO / "tools" / "blender" / "_raw"
RAW.mkdir(parents=True, exist_ok=True)
EPS = 1e-4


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


def apply_scale(o):
    select(o)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)


def edit(o):
    select(o)
    bpy.ops.object.mode_set(mode="EDIT")
    bm = bmesh.from_edit_mesh(o.data)
    bm.normal_update()
    return bm


def done(o):
    bmesh.update_edit_mesh(o.data)
    bpy.ops.object.mode_set(mode="OBJECT")


def centre(f, o):
    return o.matrix_world @ f.calc_center_median()


def loop_cut(bm, o, axis, world_value):
    """A loop cut slid to a typed Global Median (N sidebar), as in Week 5.
    Only valid while the object has no rotation and its scale is applied."""
    assert all(abs(r) < EPS for r in o.rotation_euler) and all(abs(s - 1) < EPS for s in o.scale)
    local = world_value - o.location[axis]
    no = Vector((0, 0, 0))
    no[axis] = 1
    co = Vector((0, 0, 0))
    co[axis] = local
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no)


def delete_bottom(o):
    """Face select, view from below (Ctrl+Numpad 7), click the bottom face(s), X > Faces."""
    bm = edit(o)
    bottom = [f for f in bm.faces if abs(f.normal.z) > 0.9 and abs(centre(f, o).z) < EPS]
    n = len(bottom)
    bmesh.ops.delete(bm, geom=bottom, context="FACES")
    done(o)
    return n


def bridge_hole(o, in_hole, lo, hi):
    """Week 5's recipe: delete the opening's front and back faces, then Bridge Edge Loops.
    lo/hi are the opening's (x, z) corners, used to pick the two hole loops."""
    bm = edit(o)
    holes = [f for f in bm.faces if in_hole(centre(f, o)) and abs(f.normal.y) > 0.9]
    assert len(holes) == 2, len(holes)
    bmesh.ops.delete(bm, geom=holes, context="FACES")
    bmesh.update_edit_mesh(o.data)
    bpy.ops.mesh.select_mode(type="EDGE")
    bpy.ops.mesh.select_all(action="DESELECT")
    bm = bmesh.from_edit_mesh(o.data)

    def on_hole(e):
        m = o.matrix_world @ ((e.verts[0].co + e.verts[1].co) / 2)
        return lo[0] - EPS <= m.x <= hi[0] + EPS and lo[1] - EPS <= m.z <= hi[1] + EPS

    picked = [e for e in bm.edges if len(e.link_faces) == 1 and on_hole(e)]
    for e in picked:   # the two hole loops (Alt+click, then Shift+Alt+click)
        e.select_set(True)
    bm.select_flush_mode()
    bmesh.update_edit_mesh(o.data)
    before = len(bm.faces)
    bpy.ops.mesh.bridge_edge_loops()
    bm = bmesh.from_edit_mesh(o.data)
    new = len(bm.faces) - before
    done(o)
    return {"loop_edges": len(picked), "new_faces": new}


def origin_to(o, corner):
    """Edit Mode: click the corner vertex, Shift+S > Cursor to Selected;
    Tab; Object > Set Origin > Origin to 3D Cursor; Shift+C puts the cursor back."""
    corner = Vector(corner)
    assert any((o.matrix_world @ v.co - corner).length < EPS for v in o.data.vertices), (o.name, corner)
    sc = bpy.context.scene
    sc.cursor.location = corner
    select(o)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    sc.cursor.location = (0, 0, 0)


def linked_copy(o, move=(0, 0, 0), rot_z=None):
    """Alt+D, then a typed move (and R Z 90 where the page says so)."""
    select(o)
    bpy.ops.object.duplicate(linked=True)
    c = bpy.context.active_object
    if rot_z is not None:
        c.rotation_euler.z += radians(rot_z)
    c.location += Vector(move)
    return c


def add_cube(name, dims, loc):
    """Add > Mesh > Cube, N sidebar Dimensions and Location, Ctrl+A > Scale."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object
    o.name = name
    o.dimensions = dims
    apply_scale(o)
    return o


def add_array(o):
    """Generate > Array: the 5.3 node-group Array (Week 6).
    In background mode the Essentials assets load lazily; Shade Auto Smooth on a
    throwaway object loads them (the interface does this when the menu opens)."""
    args = dict(asset_library_type="ESSENTIALS", asset_library_identifier="",
                relative_asset_identifier="nodes/geometry_nodes_essentials.blend/NodeTree/Array")
    select(o)
    if bpy.ops.object.modifier_add_node_group(**args) != {"FINISHED"}:
        bpy.ops.mesh.primitive_cube_add()
        tmp = bpy.context.active_object
        bpy.ops.object.shade_auto_smooth()
        bpy.data.objects.remove(tmp)
        select(o)
        assert bpy.ops.object.modifier_add_node_group(**args) == {"FINISHED"}
    return next(m for m in o.modifiers if m.type == "NODES" and m.node_group and m.node_group.name.startswith("Array"))


def node_input(m, name):
    for p in m.properties.inputs.bl_rna.properties:
        if p.name == name:
            return getattr(m.properties.inputs, p.identifier)
    raise KeyError(name)


def problems(o):
    """Non-manifold edges and loose verts on the mesh after modifiers."""
    ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me = ev.to_mesh()
    bm = bmesh.new()
    bm.from_mesh(me)
    open_edges = [e for e in bm.edges if len(e.link_faces) != 2]
    at_floor = all(abs((o.matrix_world @ v.co).z) < EPS for e in open_edges for v in e.verts)
    out = {"non_manifold_edges": len(open_edges), "all_on_floor": at_floor,
           "loose_verts": sum(1 for v in bm.verts if not v.link_edges)}
    bm.free()
    ev.to_mesh_clear()
    return out


def world_bounds(objs):
    dg = bpy.context.evaluated_depsgraph_get()
    pts = []
    for o in objs:
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        pts += [o.matrix_world @ v.co for v in me.vertices]
        ev.to_mesh_clear()
    lo = [round(min(p[i] for p in pts), 4) for i in range(3)]
    hi = [round(max(p[i] for p in pts), 4) for i in range(3)]
    return lo, hi


def loc(o):
    return [round(v, 4) for v in o.location]


def piece(o):
    lo, hi = world_bounds([o])
    return {"tris": tris(o), "origin": loc(o), "rot_z": round(math.degrees(o.rotation_euler.z), 1),
            "bounds": [lo, hi], "mesh": o.data.name, "mesh_users": o.data.users}


def env_objects():
    return [o for o in bpy.data.collections["ENV"].objects if o.type == "MESH"]


# Part A: the grid, a floor tile and a wall piece --------------------------------------
ll.open_checkpoint("week05_partE.blend")
scene = bpy.context.scene
layer = bpy.context.view_layer
env = bpy.data.collections["ENV"]
ll.record(WEEK, "start_env_tris", tris(*env_objects()))
ll.record(WEEK, "start_env_objects", sorted(o.name for o in env_objects()))
# Hide (H) the greybox floor and walls: kept until every camera is checked in Part E.
for n in ("GREY_floor", "GREY_wall_back", "GREY_wall_left"):
    O[n].hide_set(True)
layer.active_layer_collection = layer.layer_collection.children["ENV"]

# Floor tile: Add > Mesh > Plane, then Adjust Last Operation: Size 1, Location -1.5, -1.5, 0
bpy.ops.mesh.primitive_plane_add(size=1, location=(-1.5, -1.5, 0))
tile = bpy.context.active_object
tile.name = "SM_kit_floor_1m"
origin_to(tile, (-2, -2, 0))

# Wall: cube, Dimensions 1 x 0.2 x 3, Location -1.5, 2.1, 1.5, apply scale, delete bottom
wall = add_cube("SM_kit_wall_1m", (1, 0.2, 3), (-1.5, 2.1, 1.5))
ll.record(WEEK, "wall_tris_closed", tris(wall))
ll.record(WEEK, "wall_bottom_faces_deleted", delete_bottom(wall))
origin_to(wall, (-2, 2.0, 0))   # the inside bottom corner, on the grid where two grid lines meet
ll.record(WEEK, "partA_floor_tile", piece(tile))
ll.record(WEEK, "partA_wall", piece(wall))
ll.save_checkpoint(WEEK, "A")

# Part B: doorway, window and corner pieces ---------------------------------------------
door = add_cube("SM_kit_wall_door_2m", (2, 0.2, 3), (0, 2.1, 1.5))
bm = edit(door)
loop_cut(bm, door, 0, -0.5)   # Median X -0.5 and 0.5: the door is 1.0 m wide
loop_cut(bm, door, 0, 0.5)
loop_cut(bm, door, 2, 2.1)    # Median Z 2.1: the door is 2.1 m tall
done(door)
ll.record(WEEK, "door_bridge_new_faces", bridge_hole(door, lambda c: abs(c.x) < 0.5 and c.z < 2.1, (-0.5, 0), (0.5, 2.1)))
ll.record(WEEK, "door_bottom_faces_deleted", delete_bottom(door))
origin_to(door, (-1, 2.0, 0))
ll.record(WEEK, "partB_door", piece(door))

# Window: Shift+D the wall, G X 3 (into the empty back-right slot), cut it there with
# Global Medians as in Week 5, then turn it into the left wall.
select(wall)
bpy.ops.object.duplicate(linked=False)
win = bpy.context.active_object
win.name = "SM_kit_wall_window_1m"
win.location.x += 3
assert loc(win) == [1, 2, 0], loc(win)
bm = edit(win)
for x in (1.2, 1.8):          # window 0.6 m wide, centred in the 1 m piece
    loop_cut(bm, win, 0, x)
for z in (1.2, 2.1):          # sill 1.2 m, top 2.1 m (as Week 5)
    loop_cut(bm, win, 2, z)
done(win)
ll.record(WEEK, "window_bridge_new_faces", bridge_hole(win, lambda c: 1.2 < c.x < 1.8 and 1.2 < c.z < 2.1, (1.2, 1.2), (1.8, 2.1)))
win.rotation_euler.z = radians(90)   # R Z 90
win.location = (-2, 0, 0)            # N sidebar Location X -2, Y 0
ll.record(WEEK, "partB_window", piece(win))

corner = add_cube("SM_kit_corner", (0.2, 0.2, 3), (-2.1, 2.1, 1.5))
ll.record(WEEK, "corner_bottom_faces_deleted", delete_bottom(corner))
origin_to(corner, (-2, 2, 0))
ll.record(WEEK, "partB_corner", piece(corner))
ll.save_checkpoint(WEEK, "B")

# Part C: assemble with linked duplicates ------------------------------------------------
row = [tile]
for i in range(3):            # Alt+D, X 1, Enter (three times): a row of four
    row.append(linked_copy(row[-1], (1, 0, 0)))
tiles = list(row)
for j in range(3):            # select the row, Alt+D, Y 1, Enter (three times)
    select(*row)
    bpy.ops.object.duplicate(linked=True)
    row = list(bpy.context.selected_objects)
    for t in row:
        t.location.y += 1
    tiles += row
ll.record(WEEK, "floor_tiles", {"count": len(tiles), "mesh_users": tile.data.users,
                                "bounds": list(world_bounds(tiles))})
assert len(tiles) == 16 and tile.data.users == 16

# Back-right wall: Alt+D, drag right with vertex snapping onto the doorway's corner.
# (The capture tool proved the snap; here the result is placed exactly.)
wall_r = linked_copy(wall, (3, 0, 0))
door_right_corner = Vector((1, 2.0, 0))
assert (wall_r.location - door_right_corner).length < EPS
# Left wall: Alt+D, R Z 90, Location -2, -2; then Alt+D Y 1; then Alt+D Y 2
left_1 = linked_copy(wall, rot_z=90)
left_1.location = (-2, -2, 0)
left_2 = linked_copy(left_1, (0, 1, 0))
left_4 = linked_copy(left_2, (0, 2, 0))
walls = [wall, wall_r, left_1, left_2, left_4]
ll.record(WEEK, "walls", {o.name: {"origin": loc(o), "rot_z": round(math.degrees(o.rotation_euler.z), 1)}
                          for o in walls})
ll.record(WEEK, "wall_mesh_users", wall.data.users)
assert wall.data.users == 5
kit_objs = tiles + walls + [door, win, corner]
lo, hi = world_bounds(kit_objs)
ll.record(WEEK, "room_bounds", [lo, hi])
ll.record(WEEK, "room_kit_tris", tris(*kit_objs))
ll.record(WEEK, "room_kit_objects", len(kit_objs))
# Linked data proof: scale one tile's mesh in Edit Mode and every tile follows (then undo).
ll.save_checkpoint(WEEK, "C")

# Part D: the spiral stair ----------------------------------------------------------------
grey_stair = O["GREY_stair"]
grey_stair.hide_set(True)
scene.cursor.location = (1.3, 1.2, 0)           # N sidebar > View > 3D Cursor
step = add_cube("SM_stair", (0.5, 0.28, 0.08), (1.3, 1.2, 0))
bm = edit(step)
bmesh.ops.translate(bm, verts=bm.verts, vec=Vector((0.35, 0, 0.1475)))   # A, G X 0.35, G Z 0.1475
inner = [f for f in bm.faces if f.normal.x < -0.9]
assert len(inner) == 1
c = inner[0].calc_center_median()
bmesh.ops.scale(bm, vec=Vector((1, 0.2, 1)), space=Matrix.Translation(-c),
                verts=inner[0].verts)   # click the inner end face, S Y 0.2
done(step)
lo, hi = world_bounds([step])
ll.record(WEEK, "step", {"tris": tris(step), "origin": loc(step), "bounds": [lo, hi]})
arr = add_array(step)
ll.record(WEEK, "array_shapes", [e.identifier for e in node_input(arr, "Shape").bl_rna.properties["value"].enum_items])
node_input(arr, "Shape").value = "Transform"
ll.record(WEEK, "array_transform_defaults", {
    "count": node_input(arr, "Count").value,
    "translation": [round(v, 4) for v in node_input(arr, "Translation").value],
    "rotation": [round(v, 4) for v in node_input(arr, "Rotation").value],
    "scale": [round(v, 4) for v in node_input(arr, "Scale").value],
    "transform_reference": node_input(arr, "Transform Reference").value,
})
node_input(arr, "Count").value = 16
node_input(arr, "Translation").value = (0, 0, 0.1875)
node_input(arr, "Rotation").value = (0, 0, radians(22.5))
lo, hi = world_bounds([step])
ll.record(WEEK, "stair_steps", {"tris": tris(step), "bounds": [lo, hi], "turn_deg": 16 * 22.5})
assert abs(hi[2] - 3.0) < 1e-3, hi
# Column: Add > Mesh > Cylinder, Vertices 8, Radius 0.1, Depth 3, Location 1.3, 1.2, 1.5
bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.1, depth=3, location=(1.3, 1.2, 1.5))
col = bpy.context.active_object
col.name = "SM_stair_column"
bpy.ops.object.origin_set(type="ORIGIN_CURSOR")   # the cursor is still on the stair's axis
select(col, step)                                  # Ctrl+P > Object, the steps active
bpy.context.view_layer.objects.active = step
bpy.ops.object.parent_set(type="OBJECT", keep_transform=True)
scene.cursor.location = (0, 0, 0)
lo, hi = world_bounds([step, col])
ll.record(WEEK, "stair", {"tris": tris(step, col), "column_tris": tris(col), "bounds": [lo, hi],
                          "height_m": round(hi[2] - lo[2], 4), "width_m": round(hi[0] - lo[0], 4)})
ll.save_checkpoint(WEEK, "D")

# Part E: set dressing, the table, delete the greybox, check every shot -----------------
layer.active_layer_collection = layer.layer_collection.children["ENV"]
# Crate: Add Cube, Size 0.6, Location -1.55, 1.55, 0.3; Inset, Individual, 0.06, Depth -0.02
bpy.ops.mesh.primitive_cube_add(size=0.6, location=(-1.6, -0.55, 0.3))
crate = bpy.context.active_object
crate.name = "SM_crate"
ll.record(WEEK, "crate_tris_cube", tris(crate))
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_mode(type="FACE")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.inset(thickness=0.06, depth=-0.02, use_individual=True)
bpy.ops.object.mode_set(mode="OBJECT")
scene.cursor.location = (-1.6, -0.55, 0)
bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
scene.cursor.location = (0, 0, 0)
ll.record(WEEK, "crate", {"tris": tris(crate), "dims": ll.dimensions(crate), "origin": loc(crate)})
crate2 = linked_copy(crate, (0, 0, 0.6), rot_z=-15)   # Alt+D, Z 0.6 (stacked), then R Z -15
ll.record(WEEK, "crate2", {"origin": loc(crate2), "rot_z": -15, "mesh_users": crate.data.users})

# Barrel: Add Cylinder, Vertices 10, Radius 0.26, Depth 0.9, Location -1.6, -1.45, 0.45
bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.26, depth=0.9, location=(-1.6, -1.45, 0.45))
barrel = bpy.context.active_object
barrel.name = "SM_barrel"
ll.record(WEEK, "barrel_tris_cylinder", tris(barrel))
bm = edit(barrel)
for k in range(1, 6):          # Ctrl+R on a side edge, Number of Cuts 5: rings every 0.15 m
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:],
                           plane_co=Vector((0, 0, -0.45 + 0.15 * k)), plane_no=Vector((0, 0, 1)))
BULGE = {0.0: 1.12, 0.15: 1.1, 0.3: 1.07}   # Alt+click a ring, S (Shift+Z for a pair), value
for v in bm.verts:
    d = round(abs(v.co.z), 3)
    if d in BULGE:
        v.co.x *= BULGE[d]
        v.co.y *= BULGE[d]
done(barrel)
scene.cursor.location = (-1.6, -1.45, 0)
bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
scene.cursor.location = (0, 0, 0)
select(barrel)
bpy.ops.object.shade_auto_smooth()
sba = barrel.modifiers[-1]
ll.record(WEEK, "barrel_smooth_default_deg", round(math.degrees(node_input(sba, "Angle").value), 1))
node_input(sba, "Angle").value = radians(40)   # 10 sides are 36 degrees apart
ll.record(WEEK, "barrel", {"tris": tris(barrel), "dims": ll.dimensions(barrel), "origin": loc(barrel),
                           "rings": sorted({round(v.co.z, 3) for v in barrel.data.vertices})})

# The Week 5 table is finished: rename it.
table = O["GREY_table"]
table.name = "SM_table"
ll.record(WEEK, "table", {"tris": tris(table), "dims": ll.dimensions(table)})

# Delete the greybox stand-ins (all hidden since Parts A and D).
grey = sorted(o.name for o in bpy.data.objects if o.name.startswith("GREY_"))
ll.record(WEEK, "grey_deleted", grey)
for n in grey:
    bpy.data.objects.remove(O[n])
assert not any(o.name.startswith("GREY_") for o in O)

# Clean-up checklist on the whole kit (multi-object Edit Mode): Merge by Distance, Recalculate Outside
meshes = env_objects()
unique = {o.data.name: o for o in meshes}.values()
counts_before = {o.data.name: len(o.data.vertices) for o in unique}
select(*unique)
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.remove_doubles(threshold=0.0001)
bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.object.mode_set(mode="OBJECT")
ll.record(WEEK, "merge_removed", {n: counts_before[n] - len(bpy.data.meshes[n].vertices) for n in counts_before})
ll.record(WEEK, "problems", {o.name: problems(o) for o in unique})

final = env_objects()
per = {}
for o in final:
    per.setdefault(o.data.name, {"objects": 0, "tris_each": tris(o), "example": o.name})
    per[o.data.name]["objects"] += 1
ll.record(WEEK, "final_env_meshes", per)
ll.record(WEEK, "final_env_objects", len(final))
ll.record(WEEK, "final_env_tris", tris(*final))
ll.record(WEEK, "final_scene_tris", ll.tri_count())
ll.record(WEEK, "final_room_kit_tris", tris(*[o for o in final if o.name.startswith("SM_kit")]))
ll.save_checkpoint(WEEK, "E")
print("WEEK07 checkpoints saved")


# Renders ---------------------------------------------------------------------------------
def setup_workbench(white=True):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading
    sh.light, sh.studio_light = "STUDIO", "rim.sl"
    sh.color_type = "MATERIAL"
    sh.show_shadows, sh.show_cavity = True, True
    if white:
        if sc.world is None:
            sc.world = bpy.data.worlds.new("World")
        sc.world.color = (1, 1, 1)
        sc.view_settings.view_transform = "Standard"
    for m in sc.timeline_markers:
        m.camera = None
    return sc


def add_camera(name, loc_, target, lens=35):
    sc = bpy.context.scene
    cam = bpy.data.objects.new(name, bpy.data.cameras.new(name))
    sc.collection.objects.link(cam)
    cam.location = loc_
    cam.data.lens = lens
    cam.rotation_euler = (Vector(target) - Vector(loc_)).to_track_quat("-Z", "Y").to_euler()
    return cam


def hide_cast(hidden=True):
    for o in bpy.data.collections["CHAR_keeper"].objects:
        o.hide_render = hidden


ROOM = ((4.2, -5.0, 5.2), (-0.2, 0.6, 0.6), 30)   # the Week 5 room camera

# The room after each part, from the Week 5 room camera (keeper hidden)
for part in "ABCDE":
    ll.open_checkpoint(f"week07_part{part}.blend")
    setup_workbench()
    hide_cast()
    for o in O:
        if o.type == "MESH" and not o.visible_get():
            o.hide_render = True
    cam = add_camera("CAM_r_room", *ROOM)
    ll.render_still(RAW / f"w07_room_{part}.png", engine="BLENDER_WORKBENCH", resolution=(1280, 720), camera=cam)

# The Week 5 greybox from the same camera and settings, for the before/after
ll.open_checkpoint("week05_partE.blend")
setup_workbench()
hide_cast()
cam = add_camera("CAM_r_room", *ROOM)
ll.render_still(RAW / "w07_room_w05.png", engine="BLENDER_WORKBENCH", resolution=(1280, 720), camera=cam)

# The kit sheet: one of each piece lined up on the grid (a portfolio image)
ll.open_checkpoint("week07_partE.blend")
setup_workbench()
for o in O:
    o.hide_render = True
sheet = bpy.data.collections.new("KIT_SHEET")
scene = bpy.context.scene
scene.collection.children.link(sheet)
order = [("SM_kit_floor_1m", 0.0), ("SM_kit_wall_1m", 1.6), ("SM_kit_wall_window_1m", 3.2),
         ("SM_kit_wall_door_2m", 4.8), ("SM_kit_corner", 7.4), ("SM_stair", 8.6),
         ("SM_crate", 10.6), ("SM_barrel", 11.8), ("SM_table", 13.0)]
for name, x in order:
    src = O[name]
    dup = src.copy()
    sheet.objects.link(dup)
    dup.parent = None
    dup.rotation_euler = (0, 0, 0)
    dup.location = (x, 10, 0)
    dup.hide_render = False
    if name == "SM_stair":
        c = O["SM_stair_column"].copy()
        sheet.objects.link(c)
        c.parent = None
        c.location = (x + 0.6, 10.6, 0)
        dup.location = (x + 0.6, 10.6, 0)
        c.hide_render = False
    if name == "SM_barrel":
        dup.location = (x + 0.3, 10.3, 0)
    if name == "SM_crate":
        dup.location = (x + 0.3, 10.3, 0)
    if name == "SM_table":
        dup.location = (x + 0.5, 10.3, 0)
cam = add_camera("CAM_sheet", (1.9, 2.4, 7.0), (6.9, 10.4, 1.0), 30)
cam.data.type, cam.data.ortho_scale = "ORTHO", 15.5
ll.render_still(RAW / "w07_kit_sheet.png", engine="BLENDER_WORKBENCH", resolution=(1800, 800), camera=cam)
from bpy_extras.object_utils import world_to_camera_view  # noqa: E402
spots = {}
for name, x in order:
    ob = next(o for o in sheet.objects if o.name.startswith(name) and o.type == "MESH")
    lo, hi = world_bounds([ob])
    p = world_to_camera_view(scene, cam, Vector(((lo[0] + hi[0]) / 2, lo[1], 0)))
    spots[name] = [round(p.x * 1800), round((1 - p.y) * 800)]
(RAW / "w07_kit_sheet.json").write_text(__import__("json").dumps(spots, indent=1))

# Wireframe beside shaded, for the portfolio pair
ll.open_checkpoint("week07_partE.blend")
setup_workbench()
hide_cast()
cam = add_camera("CAM_r_room", *ROOM)
ll.render_still(RAW / "w07_room_shaded.png", engine="BLENDER_WORKBENCH", resolution=(1280, 720), camera=cam)

# The stair close up
ll.open_checkpoint("week07_partD.blend")
setup_workbench()
hide_cast()
for o in O:
    if o.type == "MESH":
        o.hide_render = not o.name.startswith("SM_stair")
cam = add_camera("CAM_r_stair", (4.6, -1.9, 2.4), (1.3, 1.2, 1.5), 35)
ll.render_still(RAW / "w07_stair.png", engine="BLENDER_WORKBENCH", resolution=(900, 900), camera=cam)

# Set dressing close up
ll.open_checkpoint("week07_partE.blend")
setup_workbench()
hide_cast()
for o in O:
    if o.type == "MESH":
        o.hide_render = not (o.name.startswith("SM_crate") or o.name.startswith("SM_barrel"))
cam = add_camera("CAM_r_props", (0.6, -2.9, 1.9), (-1.55, -0.9, 0.6), 35)
ll.render_still(RAW / "w07_props.png", engine="BLENDER_WORKBENCH", resolution=(1280, 720), camera=cam)

# Every storyboard camera, with the keeper where Week 3 placed it (as Week 5)
ll.open_checkpoint("week07_partE.blend")
setup_workbench(white=False)
KEEPER = {1: None, 2: ((0, 2.3, 0), 0), 3: ((0, 1.2, 0), 30), 4: ((0.3, 1.1, 0), 0),
          5: ((-0.55, 0.6, 0), -90), 6: ((-0.55, 0.6, 0), -90), 7: ((-0.55, 0.6, 0), -90),
          8: ((-0.55, 0.6, 0), -90)}
root = O["keeper_coat"]
for shot, k in KEEPER.items():
    hide_cast(k is None)
    if k:
        root.location, root.rotation_euler = k[0], (0, 0, radians(k[1]))
    ll.render_still(RAW / f"w07_check_{shot:02d}.png", engine="BLENDER_WORKBENCH",
                    resolution=(960, 540), camera=O[f"CAM_{shot:02d}"])
print("WEEK07 OK", RAW)
