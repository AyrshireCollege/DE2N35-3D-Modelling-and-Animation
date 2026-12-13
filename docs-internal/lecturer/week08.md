# Week 08: Character I, lecturer notes

## Run-sheet (240 min)

| Clock | Min | Activity | Lecturer is doing |
|---|---|---|---|
| 0:00 | 10 | Warm-up: hero in 60 s, then 10 s | Time it out loud. Ask two students what survived in the 10-second version: that's the silhouette they must protect this week. |
| 0:10 | 20 | Key ideas | Exploded-view figure up. Overlapping pieces and why (simple, small mistakes, simple rigging). Write `972 ÷ 540 = 1.8 m` on the board. Demo the safe-extrude rules live: E then Esc, then show the doubled faces with Statistics. |
| 0:30 | 15 | Part A | Everyone reads their Size and Location aloud. Check every screen shows the ground line on the red axis before moving on. |
| 0:45 | 20 | Part B | Slow down at Clipping. Show the tick before the nose extrude, and say why (3 walls, not 4). |
| 1:05 | 15 | Part C | Triangle Fan is in Adjust Last Operation: point at it on the projector. Side view check is the craft moment. |
| 1:20 | 25 | Part D | Pivot recipe is Week 7's: let the room lead it. Ask "which way is negative?" before anyone types −35. |
| 1:45 | 15 | Part E | Statistics on the projector: 368. Select Hierarchy, then Merge by Distance on all five at once. |
| 2:00 | 10 | Break | |
| 2:10 | 90 | Challenge | Desk crits (below). Push anyone still on the reference set-up at 2:30 to the Part A checkpoint workflow with their own images. |
| 3:40 | 15 | Line-up | Front views on screens beside height sticks; walk the room with the prompt. |
| 3:55 | 5 | Log entry 8 | Model-over-reference, Statistics, piece counts. |

## Before the session

- Lab PCs on **Blender 5.3**. Test that Add › Image › Reference opens a file browser on the lab image; Add › Image › Mesh Plane is a different thing (a textured plane), so watch for it.
- Students need their Week 3 turnaround PNGs and know their pixels per metre. Anyone whose sheet has no stated scale: measure a known height in pixels (character height ÷ pixels) before class, or they lose the first 20 minutes.
- Open `week08_partE.blend` and `week03_partB.blend` for the before/after.

## Demo tips

- **Reference images:** Add › Image › Reference adds the image aligned to the view, at **Size 5 m**, with **Opacity off** and Depth Default (checked in 5.3.1). Size sets the image's **longest** side. Keeper sheets: 480 × 972 px at 540 px/m → 1.8 m; the sheet runs z −0.05 to 1.75 m, so Location Z is 0.85. Front at Y 0.6 (behind a −Y-facing character), side at X −0.6 (behind, seen from Numpad 3).
- **Selectable:** Object tab › Visibility › Selectable. It's one tick in Properties, which every student can find.
- **Mirror defaults (5.3.1):** Axis X on, Clipping **off**, Merge on at 0.001 m.
- **Clipping and extrude, tested:** extruding a face on the mirror line with Clipping on adds 3 walls and mirrors clean; with Clipping off it adds 4, one lying on the centre plane, and the mirrored mesh has 4 non-manifold edges. That's the whole reason for rule 3.
- **Esc after E:** the extrude stays (the last operator in the 5.3.1 capture after Esc was still `extrude_region_move`). Make them see it with Statistics.
- **Head rounding:** the page scales the outer vertex column S Y 0.7 instead of bevelling the corners. A Bevel on the vertical corner edges of a box leaves n-gons on the top and bottom faces (the first build did exactly that). Worth saying: "a tool that looks right can leave bad topology".
- **Triangle Fan** is the Cap Fill Type in Adjust Last Operation. With the default N-Gon an 8-sided coat would have two n-gons; Triangle Fan gives 64 triangles all told.
- **Two rings at once:** S scales about the selection's median, so two rings at different heights move apart. Use S Shift+Z (Week 7) or one ring at a time. The page scales just the upper ring.
- **A-pose sign:** in front view X is right; Rotation Y −35 swings the +X arm out. Hand centre lands at (0.617, 0, 0.684).
- **Mirror Object for the arm** (not its own origin): the arm's origin is on the shoulder at X 0.27, so its own Mirror would flip it onto itself. The boot's origin is moved to the world origin instead, so a plain Mirror works there. Both are valid; the page shows both on purpose.
- **Statistics** counts after modifiers, so the Mirror halves are included: 368. The scene total 380 includes the 12-triangle height stick.

## Common faults

| Fault | Cause | Fix |
|---|---|---|
| Giant reference | Size left at 5 m | px ÷ px per m |
| Model floats against the drawing | Image ground not on Z 0 | Move the image in Z |
| Selecting the image | Selectable still on | Object › Visibility |
| Seam or gap down the head | Clipping off; centre verts moved | Clipping on; Median X 0 |
| Inside wall after the nose | Extruded with Clipping off | Ctrl+Z, Clipping, redo |
| Invisible doubled faces | E then Esc / right-click | Ctrl+Z or Merge by Distance |
| Loop cut stops | Triangle or n-gon in the ring | Other direction / keep quads |
| Rings jump apart | Plain S on two rings | S Shift+Z |
| Arm rotates round its middle | Origin not on the shoulder | Cursor to Selected › Origin to 3D Cursor |
| Hand left behind | Not parented | Ctrl+P, arm active |
| Second arm in the wrong place | Mirror on the arm's own origin | Mirror Object = body |
| One boot / boots overlap | Boot origin not at the middle | Origin to 3D Cursor at 0, 0, 0 |
| Gaps at joins | No overlap | 1–2 cm deeper |

## Questions to ask in role as client

- "Show me your drawing and your model in the same view. Where don't they match, and is that on purpose?"
- "Where did most of your triangles go? Is that the part the camera sees most?"
- "If I need a second character for the crowd shot by Friday, which pieces could you reuse?"
- "How tall is your character in metres? Show me where you checked."

## What to look for (formative)

- References at true scale (ask for their Size sum), ground on Z 0.
- ≥ 4 closed overlapping pieces, `SK_` names, Mirror + Clipping on at least one.
- Real height within 2 cm; origin between the feet; everything parented to one root.
- Under 3,000 triangles (Core); body under 1,200 with a per-piece list (Studio).
- Studio: A-pose from a shoulder pivot, no n-gons on bending pieces, model-over-reference and shaded + wire pair in the log.

## Catch-up route

- Missed the session: `week08_partA.blend` to `partE.blend` (each 15–25 min). Part A with their own images is the one that matters for the challenge.
- Short of time: Parts A–C plus one arm (Part D steps 1–2) and the boot meet Core with a straight-down arm. The A-pose is Studio.
- Characters that aren't humanoid (robots, creatures, vehicles as characters): the same method applies; pieces become chassis, limbs, head. Agree the piece list as client.

## Further study

Grant Abbitt, "Blender Low Poly Character: PS1 Style Modeling for Beginners" (YouTube, uIHuqFLa_X0). Linked on the page for further study only; the tutorial is our own, on the keeper. Don't hand out its paid reference image.

## Measured facts (from the build, Blender 5.3.1, 2026-12-13)

- Start: Week 3 blockout, 7 objects, 196 triangles.
- References: 480 × 972 px, 540 px/m, Size 1.8 m, Opacity 0.5, front (0, 0.6, 0.85), side (−0.6, 0, 0.85).
- Head: cube 0.36 × 0.34 × 0.32 at Z 1.21 (20 tris); half = 5 faces; loops Z 1.25, 1.31; upright loops X 0.06, 0.12 → inner typed to 0.04; outer column S Y 0.7 (Y ±0.119); nose E 0.05 added 3 faces, tip at Y −0.22, S 0.75; **120 triangles**, 0 n-gons, 0 non-manifold.
- Coat: cylinder 8, r 0.33, depth 0.95, Triangle Fan, at Z 0.775 (32 tris); top S X 0.7 / Y 0.55; rings at 0.617 and 0.933 m; upper ring S Shift+Z 1.05 (half-width 0.264 → 0.277); **64 triangles**.
- Arm: cylinder 6, r 0.065, depth 0.56 at (0.27, 0, 0.9); elbow ring 0.9; cuff S 1.2; 36 per arm, **72** mirrored. Origin to the top-cap centre (0.27, 0, 1.18); Rotation Y −35.
- Hand: cube 0.07 × 0.11 × 0.13 at (0.27, 0, 0.575); 1 loop; thumb E 0.04, S 0.7; 28 each, **56** mirrored.
- Boot: cube 0.15 × 0.2 × 0.4 at (0.1, 0, 0.2); loop Z 0.1; toe E 0.1; origin to (0, 0, 0); Mirror; 28 each, **56**.
- Final: 5 objects, **368 triangles**, bounds X ±0.683, Y −0.33 to 0.33, Z 0 to 1.37. Merge by Distance removed 0 everywhere; 0 n-gons, 0 non-manifold, 0 loose verts on every piece.
- Checkpoints: A 100 KB, B 102 KB, C 104 KB, D 105 KB, E 106 KB.
- Budget note for the lecturer: the body is 368; Week 9 adds the hat and details. The 800–2,000 aim looks generous for this style; confirm against the Week 9 finished count.
