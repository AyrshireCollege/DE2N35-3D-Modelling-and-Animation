"""Check the build toolchain works. Writes nothing into the repo.

    blender -b --factory-startup --python tools/blender/smoketest.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy  # noqa: E402
import ll_common as ll  # noqa: E402

ll.check_version()
scene = ll.new_scene()
assert scene.unit_settings.system == "METRIC" and scene.unit_settings.scale_length == 1.0
assert len(scene.objects) == 0, "new_scene should be empty"

bpy.ops.mesh.primitive_cube_add(size=2)
cube = bpy.context.active_object
assert ll.tri_count([cube]) == 12, ll.tri_count([cube])

mod = cube.modifiers.new("Bevel", "BEVEL")
mod.width, mod.segments = 0.1, 2
evaluated, raw = ll.tri_count([cube]), ll.tri_count([cube], evaluated=False)
assert evaluated > raw == 12

col = ll.collection("PROPS")
ll.move_to(cube, col)
assert cube.users_collection[0] is col

print(f"SMOKETEST OK  Blender {bpy.app.version_string}  cube tris raw={raw} bevelled={evaluated}")
