# Week 07 spec: Environment kit (Phase 1, steps 1 and 4: PLAN and REVIEW)

## Learning outcomes ("By the end you can…")

| # | Outcome | Serves |
|---|---|---|
| 1 | Explain and apply the three kit rules: one grid, pivots on the grid corner, names with sizes | O2 (location model); Studio Bible rules 1, 6 |
| 2 | Put a kit piece's origin on its grid corner (Cursor to Selected, Origin to 3D Cursor) | Studio Bible rule 1 |
| 3 | Assemble a location from linked duplicates and vertex snapping, and explain shared mesh data | O2 "built to scale from the reference drawings" |
| 4 | Build a repeated landmark with Array › Transform (move + turn per copy) | O2 |
| 5 | Model two set-dressing props within budget with Inset and loop cuts | O2 (≥4 models: hero prop, kit/location, 2 props) |
| 6 | Count a room's triangles correctly when meshes are shared | Studio Bible rule 2; authentication (dated Statistics screenshot) |

## Skills

New (4): corner pivots for kit pieces (Cursor to Selected › Origin to 3D Cursor on a chosen vertex); linked duplicates (Alt+D) and the Object Data users count; vertex snapping (Snap Base Active, Snap Target Vertex, Shift+Tab); Array Shape › Transform.

Reused on purpose: Save Incremental (W4); Shift+D, R Z, G X typed values, N sidebar, F2, Ctrl+P (W1); Outliner Ctrl+click and H, markers/camera playback (W3); loop cuts at Global Median, delete faces, Bridge Edge Loops, Inset, Ctrl+A Scale, Non Manifold, Ctrl+Numpad 7, View-tab 3D Cursor, Origin to 3D Cursor (W5); Array (W6, now Transform instead of Circle), Shade Auto Smooth with Angle, Statistics per piece, clean-up checklist (W6).

Deferred: collection instances (Part F reference sequence). Linked duplicates do the same job in one scene and are simpler; recorded in the ledger.

## Last Light state

- Start: `week05_partE.blend` (scene_lastlight_v003): ENV = GREY_floor, GREY_wall_back, GREY_wall_left, GREY_stair, GREY_table (374 tris).
- End: `week07_partE.blend` (scene_lastlight_v004): 5 kit pieces (floor 2, wall 10, doorway 40, window 58, corner 10), room 24 objects / 190 tris, stair 220, crate 60 ×2, barrel 136, SM_table 140; 30 objects, 806 tris drawn (Statistics 676); no GREY_.
- Design change: room 4.2 m outside instead of 4.4 m (grid wins); window y 0.2–0.8 instead of 0.3–0.9. Explained on the page.

## Student project state

- Start: Week 5 greybox location in the master scene; Week 6 hero prop in its own file.
- End: kit (≥4 pieces), location rebuilt from it, landmark started, 2 props; log entry 7. That puts hero prop + location + 2 props = the four models Outcome 2 needs (character comes in W8–9).

## Run-sheet (240 min)

Warm-up 10 · key ideas 20 · tutorial 90 (A 15, B 20, C 20, D 15, E 20) · break 10 · challenge 90 · show-and-tell 15 · log 5 = 240.

## Verified in Blender 5.3.1 (not assumed)

- Keymap: Alt+D duplicate_move_linked (Option+D on macOS); Shift+D duplicate; Shift+R repeat_last; Shift+S snap pie; Shift+C view_all + cursor reset; Shift+Tab snap toggle; Ctrl inverts snapping during a transform; Shift+Z = plane (all axes except Z); I inset; Ctrl+R loop cut; E on faces = extrude along the average normal (so the old crate step was wrong).
- Snapping popover: Snap Base (Closest / Center / Median / Active), Snap Target (Increment, Grid, Origin, Vertex, Edge, Face, Volume, Edge Center, Edge Perpendicular, Face Center). Simulated drags with Vertex + Closest and Vertex + Active both landed exactly on the target corner; Active snapped the origin (box at 1, 0, 0). Increment/Grid steps vary with zoom in ortho views: not taught.
- Array (node-based): Shape Line / Circle / Curve / Transform. Transform defaults Count 3, Translation (1, 0, 0), Rotation 0, Scale 1, cumulative per copy. Field shows 0.1875 as 0.188 m. Line defaults: Count 3, Offset Method Relative, Offset (1, 0, 0); two stacked Line arrays (Count 4; second Offset 0, 1, 0) on a 1 m tile give a 4 × 4 m floor, 32 tris (used in Stretch).
- Statistics in 5.3.1 counts each mesh once however many linked users: 16 linked tiles = 2; made single-user = 32. Room: 676 shown, 806 drawn.
- All numbers on the page come from `stats.json` week07.
- Background-mode quirk: modifier_add_node_group is cancelled until Essentials assets load; Shade Auto Smooth on a throwaway cube loads them.

## Risks

- Students on older Blender at home: no Array › Transform → Aside on Array (Legacy) with an Empty.
- Alt+D + right-click leaves invisible duplicates → caution Aside + Common problems.
- Statistics undercounts shared meshes → caution Aside, Studio Bible note, lecturer note.
- Part E has 13 steps in 20 min: the densest part; checkpoint D and the props using only W5 skills keep it recoverable.
- Outdoor locations have no walls → lecturer catch-up note on an outdoor kit.

## Rubric

### Pass 1

| # | Score | Why |
|---|---|---|
| R1 | 3 | Every shortcut from the 5.3.1 keymap; snapping labels from the panel; Snap Base Active and vertex snapping proven by simulated drags; Array Transform and Line inputs read from the node group; the Statistics shared-mesh behaviour found and proven. One planned instruction (Snap Base Closest) was changed to Active after testing which one a beginner can predict. |
| R2 | 3 | Starts from week05_partE; every typed value matches build_week07.py; checkpoints after A–E. Corner choice ("inside, left end") checked against bounds. |
| R3 | 3 | Challenge uses W1–W7 skills only; Stretch's Line array uses only settings shown on the page (Count, Offset). Kit + location + 2 props move Outcome 2 forward directly. |
| R4 | 3 | 1 m grid, corner pivots, SM_kit_ names with sizes, per-piece budgets met (window 58 justified), landmark 220, props 60/136, clean-up run with expected open edges explained, real scale. |
| R5 | 3 | O2 location + props built to scale from the room sheet (with the grid change logged as the page asks); log 7 with dated Statistics, kit sheet, shaded/wire pair. |
| R6 | 2 | 240 min adds up, but Part E (13 steps) in 20 min is tight for a weak student; relies on checkpoints and the catch-up route. Untested with a class. |
| R7 | 2 | Jargon explained (kit, pivot, linked duplicate, prefab/instance, set dressing, landmark); both OSes via Key; alt text on every figure; labels as well as colour. Some steps are long (Part C step 6, Part E step 7) for a reading age of 14. |
| R8 | 3 | Why the corner, why inside, why a corner post, why the grid wins, why no modelled planks, why 16 steps, why Inset not E, why 40°, why per-piece counting; where kits carry over (prefabs, instances, architecture). |
| R9 | 3 | Matches the W4 plan (row 7 and row 10 updated so props are built in W7, unwrapped in W10), W5 room and cameras, W6 Array; Studio Bible gains the landmark row and the Statistics note; Last Light gallery updated. |
| R10 | 3 | Core reachable from Parts A–C plus W5 skills; Stretch (build a second room from the kit in 10 min; one-object vs linked floors trade-off) is real level-art thinking. |
| **Total** | **28/30** | Pass on pass 1. |
