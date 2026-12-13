"""Week 1: block out the Last Light lantern from primitives at real size.

    blender -b --factory-startup --python tools/blender/build_week01.py

Mirrors the tutorial exactly: every primitive is added with the values in
the Part B table, the way a student types them into the Adjust Last
Operation panel. Writes week01_partA/B/C.blend and stats.json entries.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
import ll_common as ll  # noqa: E402

WEEK = 1
cm = 0.01

ll.check_version()

# Part A: an empty, metric scene ---------------------------------------------
scene = ll.new_scene()
ll.save_checkpoint(WEEK, "A")

# Part B: build the lantern (values = the page's Part B table) ---------------
add = bpy.ops.mesh
add.primitive_cylinder_add(vertices=16, radius=8 * cm, depth=3 * cm, location=(0, 0, 1.5 * cm))
base = bpy.context.active_object
add.primitive_cylinder_add(vertices=16, radius=6.5 * cm, depth=16 * cm, location=(0, 0, 11 * cm))
glass = bpy.context.active_object

# One bar, then Shift+D copies moved in the N sidebar (X -7, Y 7, Y -7).
add.primitive_cylinder_add(vertices=8, radius=0.6 * cm, depth=16 * cm, location=(7 * cm, 0, 11 * cm))
bars = [bpy.context.active_object]
for loc in ((-7 * cm, 0), (0, 7 * cm), (0, -7 * cm)):
    bpy.ops.object.duplicate(linked=False)
    dup = bpy.context.active_object
    dup.location.x, dup.location.y = loc
    bars.append(dup)

add.primitive_cone_add(vertices=16, radius1=8.5 * cm, radius2=2 * cm, depth=6 * cm, location=(0, 0, 22 * cm))
roof = bpy.context.active_object
add.primitive_uv_sphere_add(segments=12, ring_count=6, radius=1.5 * cm, location=(0, 0, 26.5 * cm))
knob = bpy.context.active_object
add.primitive_torus_add(major_radius=3.5 * cm, minor_radius=0.5 * cm, major_segments=16, minor_segments=6,
                        location=(0, 0, 31 * cm), rotation=(1.5707963, 0, 0))
handle = bpy.context.active_object
ll.save_checkpoint(WEEK, "B")

# Part C: name, pivot, parent, collect, save --------------------------------
names = {base: "SM_lantern_base", glass: "SM_lantern_glass", roof: "SM_lantern_roof",
         knob: "SM_lantern_knob", handle: "SM_lantern_handle"}
for i, bar in enumerate(bars, 1):
    names[bar] = f"SM_lantern_bar_{i:02d}"
for obj, name in names.items():
    obj.name = name
    obj.data.name = name

# Pivot on the floor: 3D cursor is at the world origin, so Origin to 3D Cursor
# puts the base's origin under the lantern, at Z = 0 (Studio Bible §1).
bpy.ops.object.select_all(action="DESELECT")
base.select_set(True)
bpy.context.view_layer.objects.active = base
bpy.ops.object.origin_set(type="ORIGIN_CURSOR")

# Parent everything to the base (base selected last = active).
parts = [o for o in names if o is not base]
before = {o.name: o.matrix_world.translation.copy() for o in parts}
for o in parts:
    o.select_set(True)
base.select_set(True)
bpy.context.view_layer.objects.active = base
bpy.ops.object.parent_set(type="OBJECT", keep_transform=False)
moved = [o.name for o in parts if (o.matrix_world.translation - before[o.name]).length > 1e-6]
assert not moved, f"Parenting moved {moved}"

props = ll.collection("PROPS")
for o in names:
    ll.move_to(o, props)

# Measure ---------------------------------------------------------------------
corners = [o.matrix_world @ Vector(c) for o in names for c in o.bound_box]
zmin, zmax = min(c.z for c in corners), max(c.z for c in corners)
xs = [c.x for c in corners]
ll.record(WEEK, "lantern_tris", ll.tri_count(list(names)))
ll.record(WEEK, "lantern_objects", len(names))
ll.record(WEEK, "lantern_height_m", round(zmax - zmin, 4))
ll.record(WEEK, "lantern_width_m", round(max(xs) - min(xs), 4))
ll.record(WEEK, "lantern_floor_z_m", round(zmin, 4))
ll.record(WEEK, "base_dimensions_m", list(ll.dimensions(base)))
ll.record(WEEK, "base_origin_m", [round(v, 4) for v in base.location])
ll.record(WEEK, "per_object_tris", {o.name: ll.tri_count([o]) for o in names})
ll.save_checkpoint(WEEK, "C")
print("WEEK01 OK", ll.tri_count(list(names)), "tris")

# Page images (after the checkpoint is saved, so they don't change the file) ---
cam = bpy.data.objects.new("CAM_render", bpy.data.cameras.new("CAM_render"))
scene.collection.objects.link(cam)
cam.data.lens = 85
target = Vector((0, 0, 0.17))
cam.location = target + Vector((0.55, -0.75, 0.3))
cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
shading = scene.display.shading
shading.light, shading.studio_light = "STUDIO", "rim.sl"
shading.show_cavity, shading.show_shadows = True, True
shading.color_type, shading.single_color = "SINGLE", (0.62, 0.62, 0.65)
scene.render.film_transparent = False
ll.render_still(ll.SCREENS / "w01_lantern_render.png", engine="BLENDER_WORKBENCH", resolution=(900, 900), camera=cam)
