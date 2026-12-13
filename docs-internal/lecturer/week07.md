# Week 07: Environment kit, lecturer notes

## Run-sheet (240 min)

| Clock | Min | Activity | Lecturer is doing |
|---|---|---|---|
| 0:00 | 10 | Warm-up: spot the kit | Put a screenshot of any 3D game interior on the projector. Students call out every repeated piece (same wall, same tile, same column). Count them on the board. |
| 0:10 | 20 | Key ideas | Kit sheet figure up. The three rules (grid, corner pivots, names). Live: Shift+D vs Alt+D on a cube, edit one, show the users number. Write the four budgets plus "landmark ≤ 800" on the board. |
| 0:30 | 15 | Part A | Slow down on the corner pivot: Cursor to Selected → Origin to 3D Cursor → Shift+C. Everyone reads Location −2, 2, 0 aloud. |
| 0:45 | 20 | Part B | It's Week 5's recipe again: let the room lead ("what's next?"). Stop at the window piece and ask why Shift+D, not Alt+D. |
| 1:05 | 20 | Part C | Demo vertex snapping on the projector twice. Make the "users = 16" moment visible: move a vertex on one tile, watch all 16, Ctrl+Z. |
| 1:25 | 15 | Part D | Ask for the step maths before anyone types: 3 m ÷ 16 = ? 360° ÷ 16 = ? Say out loud: "**Array**, not Array (Legacy)." |
| 1:40 | 20 | Part E | Play the camera check on the projector and point at shot 4 (the crates used to block the table). The Statistics box: 676 vs 806. |
| 2:00 | 10 | Break | |
| 2:10 | 90 | Challenge | Desk crits: pivot on the corner? Name with a size? Per-piece count under 150? Any GREY_ left? |
| 3:40 | 15 | Show-and-tell | Pairs swap files, 3 minutes to build a room from the partner's kit. Ask two pairs what piece was missing. |
| 3:55 | 5 | Log entry 7 | Kit sheet + Statistics screenshot + shaded/wire pair + any size the grid changed. |

## Before the session

- Open `week05_partE.blend` and `week07_partE.blend` on the lecturer PC for the before/after.
- Have a game interior screenshot ready for the warm-up (anything with obvious repeating walls).
- Check the lab PCs run **Blender 5.3**: Part D uses the node-based **Array › Shape › Transform**. Older versions only have the legacy Array.
- Students need their Week 5 master scene (`scene_lastlight_v003` equivalent for their own project) for the challenge.

## Demo tips

- **The grid wins.** Last Light's room was 4.4 m on the Week 3 sheet; on a 1 m grid it becomes 4.2 m outside (4 m of tiles + 0.2 m wall). The window moved 10 cm (y 0.2–0.8). Say this before students find it: a few centimetres of change for a grid is normal and gets noted on the sheet and in the log.
- **Corner pivot recipe:** Edit Mode, vertex select, click corner, Shift+S › Cursor to Selected, Tab, Object › Set Origin › Origin to 3D Cursor, Shift+C. Shift+C also frames everything, so the view jumps: warn them.
- **Inside corner, not outside:** the wall's 0.2 m thickness must sit outside the grid line, or it eats into the floor tiles.
- **Alt+D** (Option+D on macOS) = linked duplicate. Object Data tab shows the user count beside the mesh name (16 for the floor, 5 for the walls). The wall mesh is called `Cube` in the file: fine, mesh names aren't what the Studio Bible names.
- **Snap Base Active, Snap Target Vertex.** Active snaps the object's pivot onto the vertex under the mouse; with the pivot on the corner that's exactly what you want. Closest snaps whichever corner of the moving piece is nearest the target, which is confusing for beginners. Both verified in 5.3.1 by simulated drag; the page teaches Active.
- **Shift+Tab** toggles snapping. Holding **Ctrl** during a move flips it for that move. Increment/Grid snapping steps depend on zoom in orthographic views, so the page doesn't use them.
- **Shift+R** = Repeat Last (for the floor row). If it doesn't do what they expect, they can just repeat Alt+D, X, 1.
- **Array › Transform:** Translation defaults to (1, 0, 0), so X must be zeroed or the spiral walks sideways. Translation Z shows 0.188 m (three decimals) but stores 0.1875. 16 × 0.1875 = 3.0 m; 16 × 22.5° = 360°.
- **Move the step in Edit Mode** so the object origin stays on the stair's axis at the floor; the Array turns round the origin.
- **Crate:** E on all faces extrudes along the average normal (checked in the keymap: `view3d.edit_mesh_extrude_move_normal`), so the old "extrude inwards" step was wrong. Inset with Individual + Depth −0.02 gives sunken panels on all six sides: 12 → 60 triangles.
- **Barrel:** 10 sides meet at 36°, over the 30° default of Smooth by Angle, so it looks faceted until Angle is 40°. S Shift+Z scales rings outwards without moving them up/down.
- **Statistics counts a shared mesh once** (5.3.1, proven in the build: 16 linked tiles show 2 triangles; made single-user they show 32). Room with keeper and lantern hidden reads 676; the engine draws 806. Teach: per-piece budgets by clicking the piece; room totals by piece × copies.

## Common faults

| Fault | Cause | Fix |
|---|---|---|
| Turned wall off the grid | Origin in the middle | Corner pivot recipe |
| Wall thickness inside the room | Pivot on the outside corner | Pivot on the inside bottom corner |
| All walls changed | Alt+D shares the mesh | Expected; Shift+D for a different piece |
| Wrong corner snaps | Snap Base Closest | Snap Base Active |
| Everything keeps jumping | Snapping left on | Shift+Tab |
| Flicker | Duplicate left on top (Alt+D then right-click) | G to find it, delete |
| Spiral walks sideways | Translation X still 1 m | X 0 |
| Steps orbit the wrong point | Step moved in Object Mode | Ctrl+Z; move in Edit Mode |
| Crate panels all slide one way | Used E | Inset, Individual, Depth |
| Barrel rings drift vertically | Plain S | S Shift+Z |
| Faceted barrel | 36° > 30° | Smooth by Angle 40° |
| Statistics lower than expected | Shared meshes counted once | Piece × copies |

## Questions to ask in role as client

- "If I ask for a second room tomorrow, how much of this can you reuse? Which piece would you need to add?"
- "What's the one thing a player would recognise this place by? Show me where your triangles went on it."
- "Your sheet says 4.4 m and your model says 4.2 m. Which one do I trust, and where did you write that down?"
- "Which props does the camera actually see? Are you spending triangles on something that's only in the corner of one shot?"

## What to look for (formative)

- Four or more kit pieces, whole grid squares, pivots on the grid corner, `SM_kit_` names with sizes.
- Per-piece count ≤ 150 (Core) / ≤ 50 or justified (Studio); landmark ≤ 1,000 (Core) / ≤ 800 (Studio); props ≤ 300 / ≤ 150.
- Location rebuilt from the kit with linked duplicates; no GREY_ left; every camera checked.
- Studio: kit sheet in the log, clean-up run with floor-level open edges explained, one snap and one 90° turn.

## Catch-up route

- Missed the session: `week07_partA.blend` to `partE.blend` (each 15–20 min).
- Short of time: Parts A–C are the Core kit skills. Part D (stair) shows Array › Transform but any landmark built with W5–W6 skills meets Core. Part E props use only W5 skills.
- Students whose location has no walls (outdoor scenes): kit = ground tile, path/edge piece, fence or wall section, and an arch or gateway for the doorway requirement.

## Measured facts (from the build, Blender 5.3.1, 2026-12-13)

- Start: ENV 374 triangles (GREY_floor, stair, table, wall_back, wall_left).
- Kit pieces: floor 2; wall 10 (12 closed); doorway 2 m 40 (bridge added 3 faces; 3 bottom faces deleted); window 58 (bridge added 4); corner 10.
- Room from the kit: 24 objects, 190 triangles, bounds (−2.2, −2, 0) to (2, 2.2, 3). Floor mesh 16 users; wall mesh 5 users.
- Stair: 220 (steps 192, column 28), 3.0 m tall, 1.216 m across. One step 12 triangles.
- Crate 60 (cube 12); barrel 136 (cylinder 36), 0.55 × 0.58 × 0.9 m; table 140.
- Final: ENV 30 objects, 806 triangles drawn (Statistics shows 676); scene 1,606.
- Merge by Distance removed 0 vertices on every mesh; Non Manifold only at floor level (wall bottoms, floor tile edges); 0 loose vertices.
- Checkpoints: A 111 KB, B 113 KB, C 113 KB, D 286 KB, E 290 KB.
- Collection instances (in the Part F reference sequence) are **not taught** this week: linked duplicates do the same job for a single scene and are simpler. Revisit if a later week needs a kit in several files.
