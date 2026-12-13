# Last Light build scripts

Every tutorial is built here first, headless, in **Blender 5.3**. The site only reports numbers these scripts produce.

| File | What |
|---|---|
| `ll_common.py` | Shared helpers: empty metric scene, collections, triangle count after modifiers, `stats.json` recording, checkpoint saving, still renders |
| `build_weekNN.py` | One per week. Starts from the previous week's checkpoint and saves `examples/last-light/weekNN_partX.blend` (also copied to `public/checkpoints/`) |
| `keymap_lookup.py` | Prints the default 5.3 shortcut for operators or menus, for Windows and macOS |
| `smoketest.py` | Checks the toolchain works. Writes nothing |

## Running

PowerShell, from the repo root:

```powershell
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --factory-startup --python tools/blender/smoketest.py
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --factory-startup --python tools/blender/build_week01.py
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --factory-startup --python tools/blender/keymap_lookup.py -- wm.save_mainfile VIEW3D_MT_object_apply
```

Always use `--factory-startup`, so personal preferences never leak into a build.

## Outputs

- `examples/last-light/weekNN_partX.blend`: the checkpoint chain, Week 1 to the final render
- `examples/last-light/stats.json`: measured triangle counts, dimensions and file sizes, with the Blender version and build date
- `public/checkpoints/`: published copies, linked from pages by `<Checkpoint>`
- Screenshots are rendered to PNG in `src/assets/screens/`; Astro converts them to WebP when the site builds
