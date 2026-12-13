# Week 08 spec: Character I (Phase 1, steps 1 and 4: PLAN and REVIEW)

Direction (lecturer, 2026-12-13): PS1 look, overlapping-pieces method, order after Grant Abbitt's PS1 character video (reference → head with Mirror → torso → arms and hands → legs and feet → assembly), rebuilt on the Last Light keeper in our own words. The video is linked for further study only.

Split with Week 9: **Week 8 builds the body** (head, coat, arms + hands, boots, assembled at real height). **Week 9 finishes it** (hat, face and costume details, clean-up checklist, apply transforms, export, formative check-in). Deformation and joint loops move to Week 14.

## Learning outcomes ("By the end you can…")

| # | Outcome | Serves |
|---|---|---|
| 1 | Load front and side reference images at their true scale (px ÷ px-per-metre = Size) and lock them | O2 "built to scale from the reference drawings" |
| 2 | Model one half and let a Mirror modifier with Clipping build the other | O2; Studio Bible topology |
| 3 | Shape a primitive to the reference by adding loops and scaling rings in front and side views | O2 (to scale); craft: spend triangles on the silhouette |
| 4 | Build a character from overlapping closed pieces, each with a sensible pivot, posed in an A-pose and parented at a floor origin | Studio Bible 1 (scale, origin), 3 (overlapping pieces); groundwork for W14 |
| 5 | Keep a character inside the PS1 budget and record it | Studio Bible 2; authentication (log 8) |

## Skills

New (4): reference images (Add › Image › Reference, Size from px per metre, Opacity, Selectable off); Mirror modifier with Clipping on a half mesh; extrude (E) a face along its normal, with the safe-extrude rules; overlapping-pieces assembly (closed pieces, Triangle Fan caps, A-pose from a shoulder pivot).

Reused on purpose: Save As with a version (W1); Shift+A + F9 / Adjust Last Operation, N sidebar Dimensions and Location, Ctrl+P, F2, Origin to 3D Cursor (W1); Outliner rename and eye (W1–W3); Numpad 1/3/7 ortho views, height stick (W2–W3); Ctrl+R loop cuts with typed Global Median, X-ray Alt+Z, delete, Ctrl+A Scale, Bevel tool (W5); Mirror Object (W6); Statistics per part (W6); Cursor to Selected → Origin to 3D Cursor (W7); S Shift+Z (W7).

Moved: Subdivision Surface is **not** taught (Studio Bible: no live subdivision on a PS1 character); the old page's Aside is replaced by a "why not" note. Joint loops move to W14.

## Last Light state

- Start: `week03_partB.blend` (char_keeper_blockout_v001: 7-piece blockout, 196 triangles, turnaround cameras) + `LastLight_Ref_Keeper_front/side.png` (540 px per m, 480 × 972 px, z −0.05 to 1.75 m).
- End: `week08_partE.blend` (char_keeper_v001): SK_keeper_coat (origin on the floor) with SK_keeper_head, SK_keeper_arm (+ child SK_keeper_hand), SK_keeper_boot parented to it; Mirror on head (Clipping), arm and hand (Mirror Object coat), boot; blockout kept hidden in BLOCKOUT_keeper. Numbers: see stats.json week08.

## Student project state

- Start: W3 hero turnaround (front + side at a stated scale) and blockout file.
- End: character body from ≥4 overlapping pieces at real height, origin between the feet, in budget; log entry 8.

## Run-sheet (240 min)

Warm-up 10 · key ideas 20 · tutorial 90 (A 15, B 20, C 15, D 25, E 15) · break 10 · challenge 90 · line-up show-and-tell 15 · log 5 = 240.

## Risks

- Reference image added at the default 5 m: the Size arithmetic is the first step and the most likely fault.
- Extruding a face on the mirror line: with Clipping on, Blender leaves out the wall on the centre line (checked in the build); with Clipping off you get an inside wall. Rule 3 says so.
- A-pose sign: Rotation Y is negative for the +X arm (checked in the build).
- Scaling two rings with plain S moves them apart in Z: use S Shift+Z (W7).
- Students with T-pose or arms-down references: the reference gives length and thickness; the pose comes from the pivot.

## Verified in Blender 5.3.1 (not assumed)

- Add › Image › Reference… = `object.empty_image_add(background=False)`, aligned to the view (front: rotation 90, 0, 0; right: 90, 0, 90), **Size 5 m**, Offset −0.5/−0.5, Depth Default, Opacity off. Object Data panel labels: Size, Offset X/Y, Depth, Side, Show In, Opacity. Object › Visibility › Selectable.
- Mirror defaults: Axis X, Clipping off, Merge on 0.001 m.
- Extrude on the mirror line: Clipping on → 3 walls, 0 non-manifold after Mirror; Clipping off → 4 walls (one on X = 0), 4 non-manifold edges. Esc after E leaves `extrude_region_move` as the last operator (geometry stays).
- Bevel on box corner columns leaves n-gons on top/bottom (first build: 4 n-gons) → replaced by scaling the outer column (0 n-gons).
- Keymap: Ctrl+R loop cut, Alt+click loop select, E extrude along normal, Ctrl+J join (not used), Ctrl+P parent, Alt+Z X-ray, M merge menu (At Center, At Cursor, Collapse, By Distance).
- Live captures: loop cut header "Cuts: 2, Smoothness: 0.00"; extrude header "D: 0.05 = 5 cm (0.0500 m) normal"; Statistics "Triangles 368 / 380" (380 includes the 12-tri height stick).
- All numbers on the page come from `stats.json` week08.

## Rubric

### Pass 1

| # | Score | Why |
|---|---|---|
| R1 | 3 | Every operator, default and header read from 5.3.1 (probe scripts + live GUI capture); the Clipping/extrude rule tested both ways; the Bevel route was dropped when the build showed it makes n-gons. |
| R2 | 3 | Starts from week03_partB; every typed value matches build_week08.py; checkpoints after A–E; images downloadable on the page. |
| R3 | 3 | Challenge uses W1–W8 skills only (Stretch low-res check uses W3 output resolution and cameras); moves the Outcome 2 character forward. |
| R4 | 3 | Real height to the reference, origin between the feet, SK_ names, closed pieces, 0 n-gons / non-manifold / loose, Merge removed 0, 368 tris with per-piece counts. Export is Week 9. |
| R5 | 3 | O2 "to scale from the reference drawings" shown pixel-for-pixel (model-over-reference figure); log 8 with dated Statistics and per-piece counts. |
| R6 | 2 | 240 min adds up; Part B (9 steps in 20 min) and Part D (8 steps in 25 min) are tight for a weak student; checkpoints and the catch-up route cover it. Untested with a class. |
| R7 | 2 | Jargon explained (normal, n-gon, Clipping, A-pose, pivot, Triangle Fan); Key gives both OSes; alt text everywhere; labels with every box. Some steps are long (Part A step 5, Part E step 7). |
| R8 | 3 | Why overlapping pieces, why true scale, why Clipping (tested), why scale not bevel, why Triangle Fan, why 8 sides, why A-pose and the sign, why no Subdivision; where it carries over. |
| R9 | 3 | Continues W3 sheets and blockout, W5 typed Medians, W6 Mirror Object and multi-object clean-up, W7 pivot recipe and S Shift+Z; Last Light gallery updated; Week 9 scope stated. |
| R10 | 3 | Core reachable with a straight arm; Studio adds pose, topology and budget discipline; Stretch (swap piece, low-res read test) is real PS1 production thinking. |
| **Total** | **28/30** | Pass on pass 1. |
