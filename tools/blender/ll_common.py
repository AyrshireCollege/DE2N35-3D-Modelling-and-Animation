"""Shared helpers for the Last Light build scripts (Blender 5.3).

Every build_weekNN.py script imports this module. Run scripts through
tools/blender/run.ps1 (or the command in tools/blender/README.md) so the
repo root and the output folders are passed in the same way every time.

The scripts never invent numbers: triangle counts, file names and sizes
reported on the site must come from stats.json, which these helpers write.
"""

from __future__ import annotations

import json
import os
import shutil
import sys
from datetime import date
from pathlib import Path

import bpy

REQUIRED_VERSION = (5, 3)

# Repo layout -----------------------------------------------------------------
REPO = Path(__file__).resolve().parents[2]
EXAMPLES = REPO / "examples" / "last-light"
CHECKPOINTS_PUBLIC = REPO / "public" / "checkpoints"
SCREENS = REPO / "src" / "assets" / "screens"
STATS = EXAMPLES / "stats.json"


def check_version() -> None:
    """Stop the build if it isn't running in the course's Blender version."""
    if tuple(bpy.app.version[:2]) != REQUIRED_VERSION:
        raise SystemExit(
            f"Build needs Blender {REQUIRED_VERSION[0]}.{REQUIRED_VERSION[1]}, "
            f"got {bpy.app.version_string}"
        )


def script_args() -> list[str]:
    """Arguments after `--` on the Blender command line."""
    return sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


# Scene set-up ----------------------------------------------------------------
def new_scene() -> bpy.types.Scene:
    """An empty General-style scene at real-world metric scale.

    Matches what students do by hand in Week 1: delete the default
    objects, Metric units, Unit Scale 1.0, 3D cursor at the origin.
    """
    bpy.ops.wm.read_homefile(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene.unit_settings.length_unit = "METERS"
    scene.cursor.location = (0.0, 0.0, 0.0)
    scene.cursor.rotation_euler = (0.0, 0.0, 0.0)
    return scene


def open_checkpoint(name: str) -> None:
    """Open a previous week's checkpoint, e.g. 'week05_partE.blend'."""
    path = EXAMPLES / name
    if not path.exists():
        raise SystemExit(f"Missing checkpoint {path}. Build the earlier week first.")
    bpy.ops.wm.open_mainfile(filepath=str(path))


def collection(name: str, parent: bpy.types.Collection | None = None) -> bpy.types.Collection:
    """Get or create a collection linked under parent (default: scene root)."""
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
        (parent or bpy.context.scene.collection).children.link(col)
    return col


def move_to(obj: bpy.types.Object, col: bpy.types.Collection) -> None:
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


# Measuring -------------------------------------------------------------------
def tri_count(objects=None, evaluated: bool = True) -> int:
    """Triangles as the viewport Statistics overlay counts them.

    evaluated=True counts the mesh after modifiers (what the engine gets
    once modifiers are applied). Polygons with n sides count as n-2 tris.
    """
    objects = objects if objects is not None else [o for o in bpy.context.scene.objects if o.type == "MESH"]
    depsgraph = bpy.context.evaluated_depsgraph_get()
    total = 0
    for obj in objects:
        if obj.type != "MESH":
            continue
        src = obj.evaluated_get(depsgraph) if evaluated else obj
        mesh = src.to_mesh()
        total += sum(len(p.vertices) - 2 for p in mesh.polygons)
        src.to_mesh_clear()
    return total


def dimensions(obj: bpy.types.Object) -> tuple[float, float, float]:
    return tuple(round(v, 4) for v in obj.dimensions)


def record(week: int, key: str, value) -> None:
    """Write a measured fact to stats.json under weekNN.key."""
    EXAMPLES.mkdir(parents=True, exist_ok=True)
    data = json.loads(STATS.read_text()) if STATS.exists() else {}
    wk = data.setdefault(f"week{week:02d}", {})
    wk[key] = value
    wk["_blender"] = bpy.app.version_string
    wk["_built"] = date.today().isoformat()
    STATS.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


# Saving ----------------------------------------------------------------------
def save_checkpoint(week: int, part: str, publish: bool = True) -> Path:
    """Save examples/last-light/weekNN_partX.blend and copy it to the site.

    The public copy is what the Checkpoint component links to.
    """
    EXAMPLES.mkdir(parents=True, exist_ok=True)
    bpy.context.preferences.filepaths.save_version = 0  # no .blend1 backups in the repo
    name = f"week{week:02d}_part{part}.blend"
    path = EXAMPLES / name
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True, relative_remap=True)
    if publish:
        CHECKPOINTS_PUBLIC.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, CHECKPOINTS_PUBLIC / name)
    record(week, f"checkpoint_{part}", {"file": name, "bytes": path.stat().st_size})
    return path


# Rendering screenshots -------------------------------------------------------
def render_still(filepath: Path, engine: str = "BLENDER_EEVEE",
                 resolution=(1600, 900), camera: bpy.types.Object | None = None) -> Path:
    """Render the scene camera to a PNG (Astro converts it to WebP)."""
    scene = bpy.context.scene
    if camera is not None:
        scene.camera = camera
    if scene.camera is None:
        raise SystemExit("render_still needs a scene camera")
    scene.render.engine = engine
    scene.render.resolution_x, scene.render.resolution_y = resolution
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = str(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.render.render(write_still=True)
    return filepath
