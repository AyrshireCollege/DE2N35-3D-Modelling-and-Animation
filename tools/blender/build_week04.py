"""Week 4: the Last Light production file (master scene).

    blender -b --factory-startup --python tools/blender/build_week04.py

Starts from week03_partE (the storyboard greybox with bound cameras) and does
what the Week 4 tutorial does by hand:

Part B  master scene settings: metric units checked, EEVEE, frames 1-720,
        relative output path //../05_Renders/frames/LL_ as PNG,
        a LIGHTS collection, colour tags, greybox pieces renamed ENV_ -> GREY_
                                       -> week04_partB.blend (scene_lastlight_v001)

Part A (project folders) has no .blend: tools/templates/make_week04_docs.py
writes the folder zip.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy  # noqa: E402
import ll_common as ll  # noqa: E402

WEEK = 4
ll.check_version()
ll.open_checkpoint("week03_partE.blend")
scene = bpy.context.scene

# Units (checked, already set in Week 3's file)
assert scene.unit_settings.system == "METRIC" and abs(scene.unit_settings.scale_length - 1.0) < 1e-9

# Format: Blender defaults plus End 720 (set in Week 3)
assert (scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage) == (1920, 1080, 100)
assert scene.render.fps == 24 and (scene.frame_start, scene.frame_end) == (1, 720)

# Render engine back to EEVEE (Week 3 used Workbench for the storyboard)
scene.render.engine = "BLENDER_EEVEE"

# Output: relative path, PNG
scene.render.filepath = "//../05_Renders/frames/LL_"
scene.render.image_settings.file_format = "PNG"

# Collections: add LIGHTS (empty until Week 16), colour tags
lights = bpy.data.collections.new("LIGHTS")
scene.collection.children.link(lights)
TAGS = {"CHAR_keeper": "COLOR_01", "PROPS": "COLOR_02", "LIGHTS": "COLOR_03",
        "ENV": "COLOR_04", "CAMERAS": "COLOR_05"}
for name, tag in TAGS.items():
    bpy.data.collections[name].color_tag = tag

# Batch Rename (Ctrl+F2): Find "ENV_", Replace "GREY_", on the selected objects
renamed = []
for o in list(bpy.data.collections["ENV"].objects):
    if o.name.startswith("ENV_"):
        o.name = "GREY_" + o.name[len("ENV_"):]
        renamed.append(o.name)

ll.save_checkpoint(WEEK, "B")
ll.record(WEEK, "render_engine", scene.render.engine)
ll.record(WEEK, "output_path", scene.render.filepath)
ll.record(WEEK, "collections", sorted(c.name for c in scene.collection.children))
ll.record(WEEK, "grey_objects", sorted(renamed))
ll.record(WEEK, "objects", len(scene.objects))
print("WEEK04 OK")
