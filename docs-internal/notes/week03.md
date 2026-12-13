# Week 03 spec: Shots and turnarounds (Phase 1, steps 1 and 4: PLAN and REVIEW)

## Learning outcomes ("By the end you can…")

| # | Outcome | Serves |
|---|---|---|
| 1 | Choose a shot size, lens and camera move for each beat, and say why | O1 storyboard; O3 camera work groundwork (Weeks 15–16) |
| 2 | Keep a scene readable with the 180° rule, and pace 30 seconds across 8–12 shots | O1 storyboard ("sense of pace and timing" is assessed in O3) |
| 3 | Place cameras with real focal lengths and bind them to timeline markers so playback cuts on time | O1 storyboard; O3 "move models and camera" groundwork |
| 4 | Render orthographic front and side views at a stated scale and lay them out as an A4 reference sheet | O1 "at least three A4 reference drawings"; O2 "built to scale from the reference drawings" (Week 8 models over them) |
| 5 | Lay out an 8-panel storyboard to client-presentation standard | O1 storyboard of at least 8 key frames |
| 6 | Record the storyboard, a sheet and peer timing in a dated log entry | Authentication |

## Skills

New (4 Blender skills, at the Part C limit):
1. **Cameras:** add, look through (Ctrl+Numpad 0), Focal Length, framing by eye with View › View Lock › Camera to View.
2. **Orthographic camera:** Type Orthographic, Orthographic Scale; Film › Transparent; Workbench F12 render.
3. **Markers:** M, Bind Camera to Markers (Ctrl+B), frame range End 720 at 24 fps.
4. **Set Origin › Origin to 3D Cursor** and Outliner **Delete Hierarchy** (small, used to finish the keeper).

Planning: shot sizes, lenses, moves, the 180° rule, pacing, the storyboard template, reference sheet layout (540 px per metre).

Reused on purpose: Append (W2, and the "click Scene Collection first" lesson); typed Location / Rotation / Dimensions (W1); Shift+D; collections and M; parenting (W1 lantern → keeper); Image › Save As (W2); versioned saves; F2 rename; 2D imaging (prior learning) for sheet layout.

Transferable skills named on the page (lecturer direction, 2026-12-13): storyboards for adverts, cutscenes and app screens; orthographic sheets as used by product design, architecture and 3D printing; the 180° rule in any filmed video.

## Last Light state

- Start: `week02_partC.blend` (three keeper studies, the lantern in PROPS).
- End: `char_keeper_blockout_v001.blend` (combined keeper: B's head, hat, arms and legs on a flared cone coat; 1.6 m, 0.815 m wide, 196 tris, 7 parts, origin on the floor, parented to `keeper_coat`; turnaround cameras) and `env_room_greybox_v001.blend` (room 186 tris, keeper and lantern appended, CAM_01–08, markers bound, 720 frames). Checkpoints `week03_partA–E.blend` (99–104 KB).
- Sheets: storyboard v001 (A4 landscape), keeper turnaround, lantern prop sheet, room sheet (A4 portrait, 150 dpi) and same-scale keeper front/side PNGs for Week 8 reference images.

## Student project state

- Start: treatment draft, Scope verdict, hero silhouette winner.
- End: greybox location with cameras; storyboard of 8+ frames summing to 30 s; three A4 reference sheets. Ready for the Week 4 Outcome 1 hand-in.

## Run-sheet (240 min)

Warm-up 10 · treatment peer review 15 · key ideas 20 · tutorial 80 (A 10, B 15, C 15, D 25, E 15) · break 10 · challenge 80 · show-and-tell 15 · log 10 = 240.

## Risks

- Append into the active collection (`ENV`), not the scene: the page says to click Scene Collection first (it happened in the build).
- Bound markers override the render camera: renders from other cameras (plan, elevation) need the markers unbound. Students only render shot frames, so it doesn't bite them, but it's in Common problems.
- Part D is the longest part (8 cameras with typed values). Weak students build 4 and open checkpoint D.
- Camera to View left ticked ruins a framed shot.

## Build changes on the way (what changed and why)

- Shot 3 was re-framed twice: the first two versions read as a copy of shot 2. It's now a high-angle medium wide from the corner (35 mm), which changes both size and angle.
- Camera Z rotations are wrapped to −180…180 so the table shows 128, not −232.
- The old page planned 10 shots; Last Light now has 8, to match the Week 2 treatment and Scope Calculator.

## Rubric (passes 1 and 2)

| # | Score | Why |
|---|---|---|
| R1 | 3 | Every menu label and shortcut checked against the 5.3.1 UI source and keymap (Delete Hierarchy, Set Origin › Origin to 3D Cursor, View Lock › Camera to View, Bind Camera to Markers Ctrl+B, Ctrl+Numpad 0, Outliner Ctrl+click extend). Screenshots taken in 5.3.1. |
| R2 | 3 | Every value typed in Parts A–E is the value in `build_week03.py`; checkpoints A–E. Keeper staging per shot is tabled. Minor: keeper B's lantern copy name is given as ".002 or similar". |
| R3 | 3 | The challenge uses only W1–W3 skills plus prior 2D imaging. |
| R4 | 3 | Real scale, origin on the floor, versioned files. Pass 1 scored 2: blockout parts use working names (`keeper_*`, `ENV_*`, `CAM_*`) and the page didn't say why. Pass 2 adds a line in Part A saying finished models take the `SM_`/`SK_` prefixes from Week 5. |
| R5 | 3 | Storyboard ≥8 frames and ≥3 A4 sheets are mapped to O1; log entry 3 is the authentication. |
| R6 | 2 | 80 minutes is tight for 8 typed cameras and 8 bound markers; the checkpoint D route keeps weak students moving. Untested with a class. |
| R7 | 3 | Alt text on every image; jargon explained (shot size, focal length, orthographic, greybox, animatic, turnaround); Windows and macOS keys; camera moves marked with a word as well as an arrow. |
| R8 | 3 | The why for lenses, motivated moves, the 180° rule, pacing, orthographic measurement and pivots. |
| R9 | 3 | 8 shots match the treatment; the keeper follows the Week 2 vote; Week 2's £150 budget unchanged. Week 8's page still refers to the old keeper sheets (logged). |
| R10 | 2 | Core is achievable. Stretch (two pacings, colour key, fourth sheet) is worthwhile but not hard. |
| **Total** | **28/30** | Pass on pass 2 (no criterion below 2). |
