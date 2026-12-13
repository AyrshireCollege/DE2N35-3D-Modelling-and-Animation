"""Week 2: three keeper designs from primitives, and their silhouettes.

    blender -b --factory-startup --python tools/blender/build_week02.py

Mirrors the tutorial: new file, append the Week 1 lantern, a 1.6 m height
stick, then three keepers built from default primitives whose sizes are
typed as Dimensions in the N sidebar (the page tables list the same values).
"""

import sys
from math import radians
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
import ll_common as ll  # noqa: E402

WEEK = 2
ll.check_version()

# L and R are the character's own left and right (it faces -Y, so its left is +X).
# Each part: (name, primitive, dimensions xyz, location xyz, rotation xyz degrees)
KEEPERS = {
    "CHAR_A_round": {
        "lantern": (-0.96, 0.0, 0.42),
        "parts": [
            ("A_body", "sphere", (0.70, 0.55, 0.85), (-1.5, 0, 0.55), (0, 0, 0)),
            ("A_head", "sphere", (0.40, 0.40, 0.40), (-1.5, 0, 1.15), (0, 0, 0)),
            ("A_hat", "sphere", (0.50, 0.50, 0.30), (-1.5, 0, 1.45), (0, 0, 0)),
            ("A_foot_R", "sphere", (0.22, 0.30, 0.14), (-1.65, -0.05, 0.07), (0, 0, 0)),
            ("A_foot_L", "sphere", (0.22, 0.30, 0.14), (-1.35, -0.05, 0.07), (0, 0, 0)),
            ("A_arm_L", "sphere", (0.50, 0.15, 0.15), (-1.12, 0, 0.80), (0, 0, 0)),
            ("A_arm_R", "sphere", (0.15, 0.15, 0.45), (-1.88, 0, 0.62), (0, 0, 0)),
        ],
    },
    "CHAR_B_square": {
        "lantern": (0.66, 0.0, 0.46),
        "parts": [
            ("B_legs", "cube", (0.50, 0.35, 0.45), (0, 0, 0.225), (0, 0, 0)),
            ("B_body", "cube", (0.70, 0.45, 0.60), (0, 0, 0.75), (0, 0, 0)),
            ("B_head", "cube", (0.36, 0.34, 0.32), (0, 0, 1.21), (0, 0, 0)),
            ("B_hat_brim", "cube", (0.50, 0.42, 0.08), (0, 0, 1.41), (0, 0, 0)),
            ("B_hat_top", "cube", (0.34, 0.30, 0.15), (0, 0, 1.525), (0, 0, 0)),
            ("B_arm_L", "cube", (0.36, 0.16, 0.16), (0.52, 0, 0.88), (0, 0, 0)),
            ("B_arm_R", "cube", (0.16, 0.16, 0.50), (-0.45, 0, 0.75), (0, 0, 0)),
        ],
    },
    "CHAR_C_triangle": {
        "lantern": (2.04, 0.0, 0.64),
        "parts": [
            ("C_cloak", "cone", (0.70, 0.50, 1.20), (1.5, 0, 0.60), (0, 0, 0)),
            ("C_head", "cone", (0.30, 0.30, 0.30), (1.5, 0, 1.30), (180, 0, 0)),
            ("C_hat", "cone", (0.50, 0.50, 0.25), (1.5, 0, 1.475), (0, 0, 0)),
            ("C_arm_L", "cone", (0.12, 0.12, 0.55), (1.80, 0, 1.15), (0, -60, 0)),
            ("C_arm_R", "cone", (0.12, 0.12, 0.45), (1.28, 0, 0.72), (0, 0, 0)),
        ],
    },
}
ADD = {
    "sphere": lambda: bpy.ops.mesh.primitive_uv_sphere_add(),
    "cube": lambda: bpy.ops.mesh.primitive_cube_add(),
    "cone": lambda: bpy.ops.mesh.primitive_cone_add(),
}

# Part A: new file, append the lantern, height stick --------------------------
scene = ll.new_scene()
lantern_file = ll.EXAMPLES / "week01_partC.blend"
bpy.ops.wm.append(directory=str(lantern_file) + "/Collection/", filename="PROPS")
props = bpy.data.collections["PROPS"]
lantern_parts = list(props.objects)

bpy.ops.mesh.primitive_cube_add()
stick = bpy.context.active_object
stick.name = "REF_height_1.6m"
stick.dimensions = (0.1, 0.1, 1.6)
stick.location = (-2.5, 0, 0.8)
ll.save_checkpoint(WEEK, "A")


# Parts B and C: build the keepers ----------------------------------------------
def select_only(objs):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]


def place_lantern(col, loc):
    """Outliner › Select Objects on PROPS, Shift+D, then move the copy by the base."""
    select_only([o for o in lantern_parts if o.parent is None] + [o for o in lantern_parts if o.parent])
    bpy.ops.object.duplicate(linked=False)
    dup = list(bpy.context.selected_objects)
    base = next(o for o in dup if o.parent is None)
    base.location = loc
    for o in dup:
        ll.move_to(o, col)


def build(colname):
    spec = KEEPERS[colname]
    col = ll.collection(colname)
    for name, kind, dims, loc, rot in spec["parts"]:
        ADD[kind]()
        o = bpy.context.active_object
        o.name = name
        o.location = loc
        o.rotation_euler = tuple(radians(r) for r in rot)
        o.dimensions = dims
        ll.move_to(o, col)
    place_lantern(col, spec["lantern"])
    return col


build("CHAR_A_round")
ll.save_checkpoint(WEEK, "B")
build("CHAR_B_square")
build("CHAR_C_triangle")
# The appended lantern is only the master copy: hide PROPS with its eye icon.
bpy.context.view_layer.layer_collection.children["PROPS"].hide_viewport = True
ll.save_checkpoint(WEEK, "C")

# Measure ------------------------------------------------------------------------
for colname in KEEPERS:
    objs = [o for o in bpy.data.collections[colname].objects]
    zs = [(o.matrix_world @ Vector(c)).z for o in objs for c in o.bound_box]
    ll.record(WEEK, f"{colname}_height_m", round(max(zs) - min(zs), 3))
    ll.record(WEEK, f"{colname}_tris", ll.tri_count(objs))
    ll.record(WEEK, f"{colname}_parts", len(objs))

# Silhouette images come from the real View › Render Viewport Preview in the GUI:
# tools/blender/gui_capture.py week02, then annotate.py week02.
print("WEEK02 OK")
