# Week 05 spec: Greybox (Phase 1, steps 1 and 4: PLAN and REVIEW)

## Learning outcomes ("By the end you can…")

| # | Outcome | Serves |
|---|---|---|
| 1 | Select vertices, edges, faces and loops in Edit Mode, with X-ray | O2 (make models) |
| 2 | Place loop cuts at exact sizes from a reference sheet (Median, Global) | O2 "built to scale from the reference drawings" |
| 3 | Cut a real opening through a wall with delete faces + Bridge Edge Loops, and check it is clean (non-manifold) | O2; Studio Bible rule 3 |
| 4 | Build a prop from one cube with bevel, inset, loop cuts and extrude | O2; Studio Bible rules 3–4 |
| 5 | Apply scale before editing, and put a prop's origin on the floor | Studio Bible rule 1 |
| 6 | Check a greybox through every storyboard camera | O3 groundwork (storyboard followed); authentication (log entry 5) |

## Skills

New (grouped, 4): Edit Mode and selection (1/2/3, Alt+click loops, X-ray); loop cut and slide + typed Median (Global); delete faces + Bridge Edge Loops; inset, extrude along the normal, bevel (Segments). Small additions: Apply Scale (Ctrl+A), Select All by Trait › Non Manifold.

Reused on purpose: Outliner selection, X › Delete, Shift+A, N sidebar typing, F2 (W1); Shift+C, Set Origin › Origin to 3D Cursor (W1); Hide H / Alt+H (W2); Numpad 0, markers bound to cameras, Space to play (W3); GREY_ naming, Save Incremental (W4).

## Last Light state

- Start: `week04_partB.blend` (master scene, three-box back wall, scaled boxes).
- End: `week05_partE.blend` = `scene_lastlight_v003`: one-piece back wall with a 1.0 × 2.1 m doorway (44 tris), left wall with a 0.6 × 0.9 m window, sill 1.2, top 2.1 (64 tris), table from one cube 1.0 × 0.6 × 0.75 m (140 tris, origin on the floor), ENV 374 tris; no non-manifold edges on any wall or the table (the floor plane's 4 boundary edges are expected).
- Checkpoints A–E saved; all 8 storyboard cameras re-rendered (`w05_camera_check.png`).

## Student project state

- Start: storyboard blockout + master scene from Week 4.
- End: greybox location to scale, one-piece walls with real openings, checked through every camera; log entry 5.

## Run-sheet (240 min)

Warm-up 10 · key ideas 15 · tutorial 90 (A 15, B 25, C 10, D 25, E 15) · break 10 · challenge 95 · camera walkthrough 15 · log 5 = 240.

## Verified in Blender 5.3.1 (not just assumed)

- Live window, simulated keys: Ctrl+R over the long top edge + one wheel-up + click + right-click → 2 cuts at ±0.733 m, panel "Loop Cut and Slide", Number of Cuts 2. Alt+click on an upright cut edge selects the full 4-edge loop.
- Ctrl+B, type 0.01, Enter on the top face → bevel 1 cm (panel "Bevel": Width, Segments). I, 0.04 → "Inset Faces". E, **0.7** on the 4 down-facing corner squares → legs to Z 0.0 ("Extrude Region and Move"). The old page's "-0.7" would extrude the legs up into the top: fixed.
- The Edit Mode sidebar Transform panel shows **Median** with a **Global / Local** toggle that defaults to **Local**. On the wall (centre 1.5 m up) a Global 2.1 is Local 0.6, so the page says "click Global first".
- Bridge Edge Loops on the doorway fills **3** faces (sides and top) and leaves **1** face across the threshold (the wall's underside): the page says delete one face, not two as the old tip did. The window bridge fills 4.
- Menus: Ctrl+A › Scale; X › Faces; Edge › Bridge Edge Loops (Ctrl+E); Select › Select All by Trait › Non Manifold; View tab › 3D Cursor; Ctrl+Numpad 7 bottom view; Space plays.
- Stretch arch: bevelling the doorway's top-corner through-edges with Segments 6 finishes cleanly (no non-manifold edges).

## Risks

- Students who type Dimensions and skip Apply Scale get uneven bevels and insets (covered: key idea, steps, common problems).
- The sidebar's Local default silently misplaces loops (covered: figure label, step note, common problems).
- 90-minute tutorial with five parts is tight for weak students: checkpoints after every part.

## Rubric (pass 1)

| # | Score | Why |
|---|---|---|
| R1 | 3 | Every menu, panel label and typed value checked in 5.3.1, the interactive ones with simulated keys in the live window. Two old-page errors found and fixed (−0.7 extrude, two threshold faces). |
| R2 | 3 | Starts from week04_partB; checkpoint after each of A–E; every value on the page is the one build_week05.py uses. |
| R3 | 3 | The challenge uses only W1–W5 skills; the non-manifold check is taught in Part B before the Studio tier asks for it. |
| R4 | 3 | Scale applied, origin on the floor, GREY_ naming, Save Incremental, clean (non-manifold) geometry, measured triangle counts. |
| R5 | 3 | Built to scale from the reference sheet (O2 wording); camera check against the storyboard; dated log entry 5. |
| R6 | 2 | Fits 240 min, but five tutorial parts in 90 min is tight for a weak student; relies on checkpoints. |
| R7 | 3 | Jargon explained (greybox, reveal, Median, normal, non-manifold); both OSes via Key; every figure has alt text; labels as well as colour on screenshots. |
| R8 | 3 | Why one piece, why reveals, why apply scale, why Global, why one bevel segment, why match opening heights, why the window is over the table. |
| R9 | 3 | Sizes from the Week 3 room sheet; Week 4 plan rows updated to match (stair landmark moved to Week 7 with Array); Week 3 "SM_ from Week 5" corrected to Week 6. |
| R10 | 2 | Core is achievable; Stretch (arch, aligned second opening) is useful but only moderately hard. |
| **Total** | **28/30** | Pass on pass 1. |
