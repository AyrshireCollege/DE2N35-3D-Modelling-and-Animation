"""Look up Blender 5.3 default shortcuts for operators or menus, for Windows and macOS.

Usage (from the repo root):
    blender -b --factory-startup --python tools/blender/keymap_lookup.py -- mesh.normals_make_consistent VIEW3D_MT_object_apply

Prints every default-keymap binding for each name, then the macOS form.
The macOS form follows Blender's own rule in
scripts/modules/bl_keymap_utils/platform_helpers.py: Ctrl gains a Cmd twin,
except Ctrl + H, M, Space, W, `, . or Tab alone, and Ctrl+Alt+Q.
"""

import os
import sys

import bpy

# keymap_data lives in the bundled presets folder, which isn't on sys.path by default.
sys.path.insert(0, os.path.join(bpy.utils.resource_path("LOCAL"), "scripts", "presets", "keyconfig"))

from bl_keymap_utils.platform_helpers import keyconfig_data_oskey_from_ctrl_for_macos
from keymap_data import blender_default

NAMES = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
KEY_NAMES = {"ACCENT_GRAVE": "`", "PERIOD": ".", "SPACE": "Space", "LEFTMOUSE": "Left click",
             "RIGHTMOUSE": "Right click", "MIDDLEMOUSE": "Middle mouse", "DEL": "Delete"}


def label(event: dict, mac: bool) -> str:
    parts = []
    if event.get("oskey"):
        parts.append("Cmd")
    if event.get("ctrl"):
        parts.append("Ctrl")
    if event.get("alt"):
        parts.append("Option" if mac else "Alt")
    if event.get("shift"):
        parts.append("Shift")
    key = event["type"]
    key = KEY_NAMES.get(key, key.replace("NUMPAD_", "Numpad ").title() if key.startswith("NUMPAD_") else key)
    parts.append(key)
    return "+".join(parts)


def target(item) -> str:
    op, _event, props = item
    if op in ("wm.call_menu", "wm.call_menu_pie", "wm.call_panel") and props:
        for k, v in props.get("properties", []):
            if k == "name":
                return v
    return op


# Match Blender 5.3 factory preferences: left-click select, Space plays animation.
win = blender_default.generate_keymaps(blender_default.Params(select_mouse="LEFT", spacebar_action="PLAY"))
mac = keyconfig_data_oskey_from_ctrl_for_macos(win)

for name in NAMES:
    print(f"== {name}")
    for km_win, km_mac in zip(win, mac):
        km_name = km_win[0]
        w = [label(i[1], False) for i in km_win[2]["items"] if target(i) == name]
        m = [label(i[1], True) for i in km_mac[2]["items"] if target(i) == name]
        if w:
            print(f"  [{km_name}] Windows: {', '.join(w)}  |  macOS: {', '.join(m)}")
