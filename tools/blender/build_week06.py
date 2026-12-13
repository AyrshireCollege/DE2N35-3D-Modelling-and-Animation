"""Week 6: the Last Light lantern as a finished hero prop (modifiers, budget, export).

    blender -b --factory-startup --python tools/blender/build_week06.py -- RAW_DIR

Starts from week01_partC (prop_lantern_v001, the Week 1 blockout) and does what
the Week 6 tutorial does by hand. Every value here is a value the page tells
students to type.

Part A  Save as v002, Bevel modifier on the base, Shade Auto Smooth   -> week06_partA.blend
Part B  four bars from one: Array (Shape Circle, Count 4, Radius 7 cm) -> week06_partB.blend
Part C  open the glass and roof, Solidify both; try a roof Bevel in
        both stack orders, then delete it (budget call)               -> week06_partC.blend
Part D  budget pass: lighter knob and handle, handle pivot on its
        hinge, one lug + Mirror (Y, mirror object = base)             -> week06_partD.blend
Part E  candle and flame, clean-up checklist, Rotation & Scale,
        FBX export with the class settings, export checked            -> week06_partE.blend

Renders for the page go to RAW_DIR. The FBX goes to RAW_DIR too (it is not
published; the page teaches the settings and this script checks the file).
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bmesh  # noqa: E402
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
import ll_common as ll  # noqa: E402

WEEK = 6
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


def select(*objs):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]


def tris(*objs):
    return ll.tri_count(list(objs))


def lantern():
    return sorted((o for o in O if o.type == "MESH" and o.name.startswith("SM_lantern")), key=lambda o: o.name)


def per_part():
    return {o.name: tris(o) for o in lantern()}


def total():
    return tris(*lantern())


def delete_faces(o, pick):
    """Tab, face select (3), click the faces, X > Faces, Tab."""
    select(o)
    bpy.ops.object.mode_set(mode="EDIT")
    bm = bmesh.from_edit_mesh(o.data)
    bm.normal_update()
    faces = [f for f in bm.faces if pick(f)]
    bmesh.ops.delete(bm, geom=faces, context="FACES")
    bmesh.update_edit_mesh(o.data)
    bpy.ops.object.mode_set(mode="OBJECT")
    return len(faces)


def add_modifier(o, kind):
    """Properties > Modifiers > Add Modifier > Generate > <kind>, through the menu's own operator."""
    select(o)
    bpy.ops.object.modifier_add(type=kind)
    return o.modifiers[-2] if o.modifiers[-1].type == "NODES" and o.modifiers[-1].use_pin_to_last else o.modifiers[-1]


def add_array(o):
    """Generate > Array: in Blender 5.3 this is the node-group Array, not Array (Legacy)."""
    select(o)
    bpy.ops.object.modifier_add_node_group(
        asset_library_type="ESSENTIALS", asset_library_identifier="",
        relative_asset_identifier="nodes/geometry_nodes_essentials.blend/NodeTree/Array")
    m = next(m for m in o.modifiers if m.type == "NODES" and m.node_group and m.node_group.name.startswith("Array"))
    return m


def array_input(m, name):
    for p in m.properties.inputs.bl_rna.properties:
        if p.name == name:
            return getattr(m.properties.inputs, p.identifier)
    raise KeyError(name)


def modifier_names(o):
    return [m.name for m in o.modifiers]


def parent_to_base(*children):
    """Click the children, Ctrl+click the base last, Ctrl+P > Object."""
    base = O["SM_lantern_base"]
    before = {c.name: c.matrix_world.copy() for c in children}
    select(base, *children)
    bpy.context.view_layer.objects.active = base
    bpy.ops.object.parent_set(type="OBJECT", keep_transform=False)
    for c in children:
        assert (c.matrix_world.translation - before[c.name].translation).length < 1e-6, c.name


def problems(o, evaluated=False):
    """(non-manifold edges, loose verts) on the mesh, before or after modifiers."""
    bm = bmesh.new()
    if evaluated:
        ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
        me = ev.to_mesh()
        bm.from_mesh(me)
        ev.to_mesh_clear()
    else:
        bm.from_mesh(o.data)
    bad = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    loose = sum(1 for v in bm.verts if not v.link_edges)
    bm.free()
    return bad, loose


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


# Part A: save v002, bevel the base, Shade Auto Smooth ---------------------------------
ll.open_checkpoint("week01_partC.blend")
scene = bpy.context.scene
ll.record(WEEK, "start_tris", total())
ll.record(WEEK, "start_per_part", per_part())

base = O["SM_lantern_base"]
bev = add_modifier(base, "BEVEL")
ll.record(WEEK, "bevel_defaults", {"amount": round(bev.width, 4), "segments": bev.segments,
                                   "limit_method": bev.limit_method,
                                   "angle_deg": round(math.degrees(bev.angle_limit), 1)})
bev.width = 0.004          # Amount 4 mm; Segments 1 and Limit Method Angle 30 degrees stay as they are
ll.record(WEEK, "base_tris_bevel", tris(base))
bev.limit_method = "NONE"  # what it would cost without the Angle limit (the page explains this)
ll.record(WEEK, "base_tris_bevel_no_limit", tris(base))
bev.limit_method = "ANGLE"

# Select every part (A), right-click > Shade Auto Smooth
select(*lantern())
bpy.ops.object.shade_auto_smooth()
sba = base.modifiers[-1]
ll.record(WEEK, "auto_smooth", {"modifier": sba.name, "type": sba.type, "pinned_last": sba.use_pin_to_last,
                                "angle_deg": round(math.degrees(array_input(sba, "Angle").value), 1)})
ll.record(WEEK, "base_stack", modifier_names(base))
ll.save_checkpoint(WEEK, "A")
ll.record(WEEK, "partA_tris", total())

# Part B: four bars from one with Array ------------------------------------------------
for n in ("SM_lantern_bar_02", "SM_lantern_bar_03", "SM_lantern_bar_04"):
    bpy.data.objects.remove(O[n])
bar = O["SM_lantern_bar_01"]
bar.name = bar.data.name = "SM_lantern_bars"
bar.location.x = 0.0       # N sidebar: Location X 0, so the bar's origin is on the lantern's centre line
arr = add_array(bar)
ll.record(WEEK, "array_defaults", {"shape": array_input(arr, "Shape").value, "count": array_input(arr, "Count").value})
array_input(arr, "Shape").value = "Circle"
ll.record(WEEK, "array_circle_defaults", {"count": array_input(arr, "Count").value,
                                          "radius": round(array_input(arr, "Radius").value, 4),
                                          "axis": array_input(arr, "Central Axis").value,
                                          "segment": array_input(arr, "Circle Segment").value})
array_input(arr, "Count").value = 4
array_input(arr, "Radius").value = 0.07
ll.record(WEEK, "bars_stack", modifier_names(bar))
ll.record(WEEK, "bars_tris", tris(bar))
lo, hi = world_bounds([bar])
ll.record(WEEK, "bars_bounds", [lo, hi])
assert abs(hi[0] - 0.076) < 1e-3 and abs(lo[1] + 0.076) < 1e-3, (lo, hi)
array_input(arr, "Count").value = 6
ll.record(WEEK, "bars_tris_count6", tris(bar))
array_input(arr, "Count").value = 4
ll.save_checkpoint(WEEK, "B")
ll.record(WEEK, "partB_tris", total())

# Part C: Solidify the glass and the roof ----------------------------------------------
glass, roof = O["SM_lantern_glass"], O["SM_lantern_roof"]
ll.record(WEEK, "glass_caps_deleted", delete_faces(glass, lambda f: abs(f.normal.z) > 0.9))
ll.record(WEEK, "glass_open_problems", problems(glass))
sol = add_modifier(glass, "SOLIDIFY")
ll.record(WEEK, "solidify_defaults", {"thickness": round(sol.thickness, 4), "offset": sol.offset})
sol.thickness = 0.003
ll.record(WEEK, "glass_tris", tris(glass))
ll.record(WEEK, "glass_bounds", world_bounds([glass]))
ll.record(WEEK, "glass_evaluated_problems", problems(glass, evaluated=True))

ll.record(WEEK, "roof_bottom_deleted", delete_faces(roof, lambda f: f.normal.z < -0.9))
ll.record(WEEK, "roof_tris_open", tris(roof))
rs = add_modifier(roof, "SOLIDIFY")
rs.thickness = 0.004
ll.record(WEEK, "roof_tris_solidify", tris(roof))
ll.record(WEEK, "roof_evaluated_problems", problems(roof, evaluated=True))
# Try a Bevel (Amount 2 mm) under the Solidify, then above it, then delete it
rb = add_modifier(roof, "BEVEL")
rb.width = 0.002
ll.record(WEEK, "roof_try_bevel_below", {"stack": modifier_names(roof), "tris": tris(roof)})
select(roof)
bpy.ops.object.modifier_move_to_index(modifier=rb.name, index=0)
ll.record(WEEK, "roof_try_bevel_above", {"stack": modifier_names(roof), "tris": tris(roof)})
roof.modifiers.remove(rb)
ll.record(WEEK, "roof_stack", modifier_names(roof))
ll.record(WEEK, "roof_tris", tris(roof))
ll.save_checkpoint(WEEK, "C")
ll.record(WEEK, "partC_tris", total())
ll.record(WEEK, "partC_per_part", per_part())

# Part D: budget pass (knob, handle), handle pivot, lug + Mirror -------------------------
ll.record(WEEK, "partD_before_per_part", per_part())
bpy.data.objects.remove(O["SM_lantern_knob"])
bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=4, radius=0.015, location=(0, 0, 0.265))
knob = bpy.context.active_object
knob.name = knob.data.name = "SM_lantern_knob"

bpy.data.objects.remove(O["SM_lantern_handle"])
bpy.ops.mesh.primitive_torus_add(major_segments=12, minor_segments=4, major_radius=0.035, minor_radius=0.005,
                                 location=(0, 0, 0.31), rotation=(math.radians(90), 0, 0))
handle = bpy.context.active_object
handle.name = handle.data.name = "SM_lantern_handle"
# Pivot on the hinge: 3D cursor to Z 0.275 (the bottom of the ring), Origin to 3D Cursor, cursor back
scene.cursor.location = (0, 0, 0.275)
select(handle)
bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
scene.cursor.location = (0, 0, 0)
ll.record(WEEK, "handle_origin", [round(v, 4) for v in handle.location])

bpy.ops.mesh.primitive_cube_add(location=(0, 0.0075, 0.28))
lug = bpy.context.active_object
lug.name = lug.data.name = "SM_lantern_lug"
lug.dimensions = (0.012, 0.003, 0.02)
select(lug)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
mir = add_modifier(lug, "MIRROR")
ll.record(WEEK, "mirror_defaults", {"axis": list(mir.use_axis), "mirror_object": None if mir.mirror_object is None else mir.mirror_object.name})
mir.use_axis = (False, True, False)
mir.mirror_object = O["SM_lantern_base"]
lo, hi = world_bounds([lug])
ll.record(WEEK, "lug_bounds", [lo, hi])
assert abs(lo[1] + 0.009) < 1e-4 and abs(hi[1] - 0.009) < 1e-4, (lo, hi)

parent_to_base(knob, handle, lug)
select(knob, handle, lug)
bpy.ops.object.shade_auto_smooth()
ll.save_checkpoint(WEEK, "D")
ll.record(WEEK, "partD_tris", total())
ll.record(WEEK, "partD_per_part", per_part())

# Part E: candle and flame, clean-up, Rotation & Scale, export ---------------------------
bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.015, depth=0.06, location=(0, 0, 0.06))
candle = bpy.context.active_object
candle.name = candle.data.name = "SM_lantern_candle"
bpy.ops.mesh.primitive_uv_sphere_add(segments=6, ring_count=3, radius=0.008, location=(0, 0, 0.107))
flame = bpy.context.active_object
flame.name = flame.data.name = "SM_lantern_flame"
flame.dimensions = (flame.dimensions.x, flame.dimensions.y, 0.03)
ll.record(WEEK, "flame_scale_before_apply", [round(v, 4) for v in flame.scale])
select(flame)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
parent_to_base(candle, flame)
select(candle, flame)
bpy.ops.object.shade_auto_smooth()

# Shade Auto Smooth again on everything: does it stack a second modifier?
select(*lantern())
bpy.ops.object.shade_auto_smooth()
ll.record(WEEK, "auto_smooth_twice", {o.name: sum(1 for m in o.modifiers if m.name.startswith("Smooth by Angle"))
                                      for o in lantern()})

# Clean-up checklist in multi-object Edit Mode: Merge by Distance, Recalculate Outside, Non Manifold
parts = lantern()
select(*parts)
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_mode(type="VERT")
bpy.ops.mesh.select_all(action="SELECT")
verts_before = sum(len(o.data.vertices) for o in parts)
bpy.ops.mesh.remove_doubles(threshold=0.0001)
bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.mesh.select_all(action="DESELECT")
bpy.ops.mesh.select_non_manifold()
bpy.ops.object.mode_set(mode="OBJECT")
ll.record(WEEK, "merge_removed", verts_before - sum(len(o.data.vertices) for o in parts))
ll.record(WEEK, "non_manifold_selected", {o.name: sum(1 for v in o.data.vertices if v.select) for o in parts
                                          if any(v.select for v in o.data.vertices)})
ll.record(WEEK, "evaluated_problems", {o.name: problems(o, evaluated=True) for o in parts})

# Ctrl+A > Rotation & Scale on every part
ll.record(WEEK, "rotations_before_apply", {o.name: [round(math.degrees(a), 1) for a in o.rotation_euler]
                                           for o in parts if any(abs(a) > EPS for a in o.rotation_euler)})
select(*parts)
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
assert all(all(abs(a) < EPS for a in o.rotation_euler) and all(abs(s - 1) < EPS for s in o.scale) for o in parts)
assert all(abs(a - b) < EPS for a, b in zip(handle.location, (0, 0, 0.275)))

lo, hi = world_bounds(parts)
ll.record(WEEK, "final_bounds", [lo, hi])
ll.record(WEEK, "final_height_m", round(hi[2] - lo[2], 4))
FINAL_TRIS = total()
ll.record(WEEK, "final_tris", FINAL_TRIS)
ll.record(WEEK, "final_per_part", per_part())
ll.record(WEEK, "final_objects", len(parts))
ll.record(WEEK, "final_stacks", {o.name: modifier_names(o) for o in parts})
assert total() <= 800, total()
ll.save_checkpoint(WEEK, "E")

# Export: select the hierarchy, File > Export > FBX (.fbx) with the class settings
fbx = RAW / "SM_lantern.fbx"
select(base, *base.children_recursive)
bpy.ops.export_scene.fbx(
    filepath=str(fbx), use_selection=True, object_types={"MESH"},
    apply_scale_options="FBX_SCALE_UNITS", axis_forward="-Z", axis_up="Y",
    apply_unit_scale=True, use_space_transform=True, bake_space_transform=True,
    mesh_smooth_type="FACE", use_mesh_modifiers=True, bake_anim=False)
ll.record(WEEK, "fbx_bytes", fbx.stat().st_size)
print("WEEK06 checkpoints saved", total(), "tris")

# Check the FBX: what a game engine reads from it ----------------------------------------
sys.path.insert(0, str(Path(bpy.utils.resource_path("LOCAL")) / "scripts" / "addons_core"))
from io_scene_fbx import parse_fbx  # noqa: E402

root, _ver = parse_fbx.parse(str(fbx))


def child(elem, name):
    return [e for e in elem.elems if e.id == name]


def props70(elem):
    out = {}
    for p70 in child(elem, b"Properties70"):
        for p in p70.elems:
            key = p.props[0].decode()
            out[key] = p.props[4:]
    return out


gs = props70(child(root, b"GlobalSettings")[0])
models = [e for e in child(child(root, b"Objects")[0], b"Model")]
model_info = {}
for m in models:
    name = m.props[1].split(b"\x00")[0].decode()
    pr = props70(m)
    model_info[name] = {k: [round(float(v), 4) for v in pr[k]] for k in ("Lcl Translation", "Lcl Rotation", "Lcl Scaling") if k in pr}
ll.record(WEEK, "fbx_global", {k: gs[k][0] if len(gs[k]) == 1 else list(gs[k]) for k in
                               ("UpAxis", "UpAxisSign", "FrontAxis", "FrontAxisSign", "UnitScaleFactor") if k in gs})
ll.record(WEEK, "fbx_models", model_info)

# Re-import into an empty scene: right size, standing up, same triangle count?
ll.new_scene()
importer = "wm.fbx_import" if hasattr(bpy.ops.wm, "fbx_import") else "import_scene.fbx"
if importer == "wm.fbx_import":
    bpy.ops.wm.fbx_import(filepath=str(fbx))
else:
    bpy.ops.import_scene.fbx(filepath=str(fbx))
imp = [o for o in bpy.context.scene.objects if o.type == "MESH"]
lo, hi = world_bounds(imp)
ll.record(WEEK, "fbx_reimport", {"importer": importer, "objects": len(imp), "tris": ll.tri_count(imp),
                                  "bounds": [lo, hi], "height_m": round(hi[2] - lo[2], 4)})
assert ll.tri_count(imp) == FINAL_TRIS, (ll.tri_count(imp), FINAL_TRIS)
print("WEEK06 export checked")

# Renders ------------------------------------------------------------------------------
def setup_render_scene():
    sc = bpy.context.scene
    sh = sc.display.shading
    sh.light, sh.studio_light = "STUDIO", "rim.sl"
    sh.show_cavity, sh.show_shadows = True, True
    sh.color_type, sh.single_color = "SINGLE", (0.62, 0.62, 0.65)
    sc.render.film_transparent = False
    if sc.world is None:
        sc.world = bpy.data.worlds.new("World")
    sc.world.color = (1, 1, 1)  # white page background, as in the Week 1 render
    sc.view_settings.view_transform = "Standard"  # (AgX would turn the white page grey)
    return sc


def lantern_camera(name, offset=(0.55, -0.75, 0.3), target=(0, 0, 0.17), lens=85):
    sc = bpy.context.scene
    cam = bpy.data.objects.new(name, bpy.data.cameras.new(name))
    sc.collection.objects.link(cam)
    cam.data.lens = lens
    t = Vector(target)
    cam.location = t + Vector(offset)
    cam.rotation_euler = (t - cam.location).to_track_quat("-Z", "Y").to_euler()
    return cam


def render_checkpoint(part, out, **cam):
    ll.open_checkpoint(f"week06_part{part}.blend")
    setup_render_scene()
    c = lantern_camera("CAM_render", **cam)
    ll.render_still(RAW / out, engine="BLENDER_WORKBENCH", resolution=(900, 900), camera=c)


# The stack, step by step, on the base (Key ideas figure)
ll.open_checkpoint("week01_partC.blend")
setup_render_scene()
for o in O:
    if o.type == "MESH" and o.name != "SM_lantern_base":
        o.hide_render = True
b = O["SM_lantern_base"]
cam = lantern_camera("CAM_base", offset=(0.3, -0.42, 0.2), target=(0, 0, 0.012), lens=85)
ll.render_still(RAW / "w06_stack_1.png", engine="BLENDER_WORKBENCH", resolution=(700, 520), camera=cam)
m = b.modifiers.new("Bevel", "BEVEL")
m.width = 0.004
ll.render_still(RAW / "w06_stack_2.png", engine="BLENDER_WORKBENCH", resolution=(700, 520), camera=cam)
select(b)
bpy.ops.object.shade_auto_smooth()
ll.render_still(RAW / "w06_stack_3.png", engine="BLENDER_WORKBENCH", resolution=(700, 520), camera=cam)

render_checkpoint("B", "w06_bars.png")
render_checkpoint("C", "w06_glass_roof.png")
# The roof's underside: Solidify gives the eave a real thickness
ll.open_checkpoint("week06_partC.blend")
setup_render_scene()
c = lantern_camera("CAM_roof", offset=(0.36, -0.52, -0.07), target=(0, 0, 0.215), lens=85)
ll.render_still(RAW / "w06_roof_under.png", engine="BLENDER_WORKBENCH", resolution=(900, 600), camera=c)
render_checkpoint("D", "w06_handle.png", offset=(0.12, -0.2, 0.06), target=(0, 0, 0.29), lens=85)
render_checkpoint("E", "w06_lantern_done.png")
# Week 1 beside Week 6, same camera
render_checkpoint("E", "w06_compare_v002.png", offset=(0.0, -0.95, 0.12))
ll.open_checkpoint("week01_partC.blend")
setup_render_scene()
c = lantern_camera("CAM_render", offset=(0.0, -0.95, 0.12))
ll.render_still(RAW / "w06_compare_v001.png", engine="BLENDER_WORKBENCH", resolution=(900, 900), camera=c)
# Through the glass: the candle and flame inside (glass hidden for this one render)
ll.open_checkpoint("week06_partE.blend")
setup_render_scene()
O["SM_lantern_glass"].hide_render = True
c = lantern_camera("CAM_inside", offset=(0.3, -0.5, 0.12), target=(0, 0, 0.14), lens=85)
ll.render_still(RAW / "w06_candle.png", engine="BLENDER_WORKBENCH", resolution=(900, 700), camera=c)
print("WEEK06 OK", RAW)
