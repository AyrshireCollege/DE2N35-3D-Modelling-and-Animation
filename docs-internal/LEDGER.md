# DE2N 35 build ledger

Status key: planned · built · reviewed · shipped.
Foundations (build tooling, `Key` / `Tier` / `Checkpoint` components, Studio Bible, version strings) shipped on branch `content/foundations`. Phase 0 decisions: see `CLAUDE.md`.
Weeks 1–12 are published but were written before the audit. None of them passes the rubric (see `AUDIT.md` §2), so their status is **built (pre-audit)** until each one goes through the Phase 1 loop.
Triangle counts marked *(claimed)* come from existing screenshots and haven't been measured by a build script.

---

## Week 01: Studio onboarding  [status: reviewed, PR open on content/week01]
SQA:            O1 groundwork (three ideas, chosen idea, mood board); authentication (log entry 1 with dated Statistics screenshot, `_v001` file)
New skills:     navigate (orbit/pan/zoom, numpad views, Emulate Numpad / 3 Button Mouse); make to size (Add menu, Adjust Last Operation / F9, typed units, N sidebar); transform (G/R/S, axis lock, typed values, Shift+D); organise (F2 rename, Set Origin › Origin to 3D Cursor, Ctrl+P parent, M collection, Save As with version number); Statistics overlay (read only)
Reused skills:  —
Last Light:     nothing → lantern blockout, 9 objects parented to SM_lantern_base, origin on the floor, collection PROPS (week01_partA/B/C.blend; partC = prop_lantern_v001.blend)
Student project: nothing → Surname_Teaser folder, 3 ideas, chosen idea, mood board (12+ images, 5 groups); Studio: palette + hero-prop blockout; Stretch: 3 objects + hero stand-in, each < 500 tris
Deliverables:   lantern blockout, project folder, ideas, mood board, log entry 1
Budgets/stats:  lantern 604 tris (base 60, glass 60, bars 4×28, roof 60, knob 120, handle 192); base 0.16 × 0.16 × 0.03 m; height 0.35 m; width 0.17 m; origin (0, 0, 0). Blender 5.3.1, stats.json
Rubric:         3,3,3,3,3,2,3,3,3,2 = 28/30, pass 1
Open issues:    Add menu and Adjust Last Operation popups have no screenshots (window capture can't see popups); R6 untested with a real class

## Week 02: The pitch  [status: reviewed, PR open on content/week02]
SQA:            O1 treatment (taught with a worked example and template; drafted, all 7 headings); O1 "paperwork reflects the budget" (Scope Calculator hours → budget); groundwork for O1 reference drawings (shape language); authentication (log entry 2)
New skills:     File › Append (collection); Viewport Shading for silhouettes (Lighting Flat, Color Custom, Background Custom), Overlays off, H / Alt+H; Local View (Numpad / or /); View › Render Viewport Preview + Image › Save As; planning: treatment template, Scope Calculator (hours → verdict → budget); shape language; L/R naming from the character's view
Reused skills:  primitives; typed Location/Rotation/Dimensions in the N sidebar; Shift+D; numpad views; Home; Outliner collections and M; F2; Save As `_v001`; parenting (lantern copies move by their base); Statistics overlay (W1)
Last Light:     week01_partC → char_keeper_shapes_v001.blend: keepers A round / B square / C triangle in CHAR_A_round, CHAR_B_square, CHAR_C_triangle, each 1.6 m with a lantern copy; PROPS hidden (week02_partA/B/C.blend). Vote: B's head and hat + C's flared coat (matches the existing keeper reference sheets). LastLight_Treatment_v002.docx; Scope Calculator worked example
Student project: idea + mood board → treatment draft, Scope Calculator verdict (FITS), budget, three hero silhouettes, team vote; Studio: side silhouettes; Stretch: action silhouettes, Core vs Dream scope
Deliverables:   treatment draft, Scope Calculator, silhouettes, log entry 2
Budgets/stats:  keepers 1.6 m tall (measured); tris without lantern: A 6,720 (7 default UV spheres), B 84, C 310; lantern 604. Last Light scope 37.5 h of 38.0 h (13 weeks × 3.25 h × 90%); budget £810.00 + £0.00 + £81.00 = £891.00 (formulas evaluated with the Python `formulas` engine; LibreOffice/Excel not available on this machine)
Rubric:         3,3,3,3,3,2,3,3,2,2 = 27/30, pass 1
Open issues:    Week 3 page still has a 10-camera greybox; the treatment now says 8 shots, so rework W3 to match. Viewport Render saves a grey (World) background, taught as-is. No screenshot of the Append file browser or the Shading popover (popups can't be window-captured); the viewport header is annotated instead. Workbook not yet opened in Excel itself

## Week 03: Shots and turnarounds  [status: reviewed]
SQA:            O1 storyboard (≥ 8 key frames, client-presentation standard); O1 reference drawings (≥ 3 A4); authentication log entry 3
New skills:     cameras (Shift+A › Camera, Ctrl+Numpad 0, Focal Length, View Lock › Camera to View); orthographic camera (Type, Orthographic Scale) + Film › Transparent + Workbench F12; timeline markers (M) + Bind Camera to Markers (Ctrl+B) + frame End 720; Outliner Delete Hierarchy. Planning: shot sizes, lenses, moves, 180° rule, pacing, storyboard and reference-sheet layout (540 px per metre)
Reused skills:  Append and "click Scene Collection first" (W2); typed Location / Rotation / Dimensions, Shift+D, F2, collections and M, Set Origin › Origin to 3D Cursor, parenting (W1); Image › Save As (W2); versioned saves; prior 2D imaging for sheet layout
Last Light:     week02_partC → char_keeper_blockout_v001 (combined keeper: B head/hat/arms/legs + flared cone coat, parented to keeper_coat) and env_room_greybox_v001 (room, CAM_01–08 bound to markers, 720 frames). Checkpoints week03_partA–E.blend (99–104 KB). Examples: LastLight_Storyboard_v001.png, LastLight_Ref_Keeper/Lantern/Room_v001.png, LastLight_Ref_Keeper_front/side.png (Week 8 reference images)
Student project: treatment + silhouettes → greybox location with cameras, 8+ frame storyboard, 3 A4 reference sheets
Deliverables:   storyboard (8+ frames), 3 A4 reference sheets, greybox, log entry 3. Download: templates/DE2N35_Storyboard_Template.docx
Budgets/stats:  keeper blockout 1.6 m × 0.815 m, 196 tris, 7 parts; room greybox 186 tris; 8 shots averaging 3.75 s (2–7 s); 1920×1080, 24 fps, frames 1–720
Rubric:         3,3,3,3,3,2,3,3,3,2 = 28/30, pass 2 (pass 1: R4 = 2, 27/30)
Open issues:    storyboard template .docx not opened in Word (no Word or LibreOffice on the build machine); tutorial timing untested with a class; W8 page still points at the old public/ref keeper sheets (W8 rework will use the W3 front/side PNGs)

## Week 04: Greenlight  [status: reviewed]  GATE O1
SQA:            O1 A4 week-by-week plan; **O1 hand-in** (treatment, storyboard, ≥3 A4 sheets, plan) via the new assessment/outcome-1 page; client sign-off form; authentication log entry 4
New skills:     relative output path (//) + PNG; Render Engine EEVEE; Outliner colour tags + Batch Rename (Ctrl+F2, Find/Replace); Save Incremental (Ctrl+Alt+S). Planning: production plan (task / done when / hours / done ✓), crunch check, MoSCoW, greenlight sign-off
Reused skills:  Save As and versioning, Scene Units, collections (W1); Select Objects (W2); output format, frame range, cameras and markers (W3); Scope Calculator, treatment (W2); storyboard and sheets (W3)
Last Light:     week03_partE → scene_lastlight_v001/v002 (EEVEE, 1–720, output //../05_Renders/frames/LL_ PNG, LIGHTS collection, colour tags, GREY_ stand-ins, 31 objects). Checkpoint week04_partB.blend (103 KB). LastLight_Production_Plan_v001.docx (37.5 h of 38.0)
Student project: O1 paperwork → O1 pack handed in, signed greenlight form, production plan, master scene file
Deliverables:   production plan, signed form, O1 hand-in, master scene, log entry 4. Downloads: production plan template + example, sign-off form, project folder zip
Budgets/stats:  Last Light plan: Weeks 5–12 18.0 h of 26.0; Weeks 13–17 19.5 h of 16.25 (3.25 h crunch, covered by booked home study)
Rubric:         3,3,3,3,3,2,3,3,3,2 = 28/30, pass 1
Open issues:    "Not yet" resubmission date = end of Week 5 (confirmed 2026-12-13); pitch slot fits about 20 students; Word files not opened in Word

## Week 05: Greybox  [status: reviewed]
SQA:            O2 models built to scale from the reference sheet (first models); storyboard check through every camera (O3 groundwork); authentication log entry 5
New skills:     Edit Mode + 1/2/3 select modes, Alt+click loops, X-ray (Alt+Z); loop cut and slide (Ctrl+R, wheel for cuts) + typed Median (Global); delete faces + Bridge Edge Loops (Ctrl+E); bevel (Ctrl+B, Segments), inset (I), extrude along the normal (E). Small: Apply Scale (Ctrl+A), Select All by Trait › Non Manifold
Reused skills:  Outliner select, X › Delete, Shift+A, N sidebar, F2, Shift+C, Origin to 3D Cursor (W1); Hide H/Alt+H (W2); Numpad 0, markers bound to cameras, Space (W3); GREY_ names, Save Incremental (W4)
Last Light:     week04_partB → week05_partA–E (scene_lastlight_v003): one-piece back wall with 1.0 × 2.1 m doorway, left wall with 0.6 × 0.9 m window (sill 1.2, top 2.1), table from one cube with origin on the floor; all 8 cameras re-checked (w05_camera_check.png)
Student project: storyboard blockout → greybox location to scale with real openings, checked through every camera
Deliverables:   greybox, camera-check notes, log entry 5 (Outcome 1 resubmissions due end of this week)
Budgets/stats:  back wall 44 tris, left wall 64, table 140 (1.0 × 0.6 × 0.75 m), ENV 374 (Week 3: 186); no non-manifold edges on walls or table
Rubric:         3,3,3,3,3,2,3,3,3,2 = 28/30, pass 1
Open issues:    two old-page errors fixed (extrude −0.7 → 0.7; one threshold face, not two); the stair landmark moves to Week 7 (Array with object offset, taught W6) and the Week 4 plan rows were updated to match

## Week 06: Hero prop  [status: reviewed]
SQA:            O2 first finished model, built to scale from the W3 hero-prop reference sheet (surfaces follow in W10–11); authentication log entry 6 (dated Statistics screenshot, shaded + wireframe pair, budget list)
New skills:     modifier stack (add, Move to First, delete) with Bevel (Amount, Segments, Limit Method Angle), Array (5.3 node-based: Shape Circle, Count, Radius), Solidify (Thickness, Offset −1, Rim Fill), Mirror (Axis, Mirror Object); Shade Auto Smooth (Smooth by Angle, pinned last); budget pass (per-part Statistics); clean-up checklist in multi-object Edit Mode (M › By Distance, Shift+N, Non Manifold) + Ctrl+A › Rotation & Scale; FBX export with the class Unity settings; origin on a moving part's pivot
Reused skills:  Save Incremental (W4); Statistics, Shift+A + F9, F2, Ctrl+P, Origin to 3D Cursor, N sidebar (W1); Outliner Ctrl+click (W3); Tab, 3, Alt+Z, X › Faces, Ctrl+Numpad 7, Ctrl+A › Scale, Non Manifold, Shift+C, View tab 3D Cursor (W5)
Last Light:     week01_partC (prop_lantern_v001, 604 tris) → week06_partA–E (prop_lantern_v002): bevelled base, Array bars, Solidify glass + roof, lighter knob and ring with the ring's pivot on its hinge (Z 0.275), Mirror lugs, candle + flame; exported SM_lantern.fbx
Student project: hero-prop sheet (+ W1 blockout) → finished hero prop: Core ≥2 modifiers, ≤1,000 tris; Studio 300–800 + budget pass + ≥3 modifiers + clean-up + FBX; Stretch LOD1 at ≤50 % + re-import check
Deliverables:   hero prop .blend (v002+), Statistics screenshot, shaded + wireframe pair, budget list, FBX (Studio), log entry 6
Budgets/stats:  lantern 604 → A 668 → B 668 → C 800 → D 656 → E **708 tris** (base 124, glass 128, bars 112, roof 124, knob 48, ring 96, lugs 24, candle 28, flame 24); 9 parts; 0.35 × 0.17 m; roof Bevel tried 252 (below Solidify) / 188 (above), deleted; base Limit None 188; Merge by Distance removed 0; FBX UnitScaleFactor 100, all parts rotation 0 / scale 1, re-import 9 objects, 708 tris, 0.35 m
Rubric:         3,3,3,3,3,2,2,3,3,3 = 28/30, pass 1 (then a readability tidy in Part A)
Open issues:    Unity editor not installed on the build machine: the FBX is checked by parsing and Blender re-import only; Unity check in W12. FBX "Apply Transform" is flagged experimental with animation: re-test when the lantern is animated (W13). Checkpoints B–E are ~270 KB because the node-based Array is stored in the file. The W3 lantern sheet's budget note was patched in place (and in make_week03_sheets.py), not regenerated.

## Week 07: Environment kit  [status: shipped]
SQA:            O2 location (kit + landmark) and 2 set-dressing props, built to scale from the W3 room sheet (grid change logged); authentication log entry 7 (dated Statistics screenshot, kit sheet, shaded + wireframe pair)
New skills:     kit rules (1 m grid, pivots on the inside bottom grid corner, SM_kit_ names with sizes); corner pivot via Cursor to Selected › Origin to 3D Cursor; linked duplicates (Alt+D) and the Object Data users count; vertex snapping (Snap Base Active, Snap Target Vertex, Shift+Tab); Array Shape › Transform (Translation + Rotation per copy); counting a room with shared meshes (piece × copies)
Reused skills:  Save Incremental (W4); Shift+D, typed G/R, N sidebar, F2, Ctrl+P, Origin to 3D Cursor (W1); Outliner Ctrl+click, H, camera playback via markers (W3); Global Median loop cuts, delete faces, Bridge Edge Loops, Inset (now Individual + Depth), Ctrl+A Scale, Ctrl+Numpad 7, View-tab 3D Cursor, Non Manifold (W5); Array (W6, Circle → Transform), Shade Auto Smooth Angle, per-piece Statistics, clean-up checklist (W6)
Last Light:     week05_partE (scene v003, ENV 374 tris greybox) → week07_partA–E (scene v004): floor/wall/doorway/window/corner kit; room from 16 linked tiles + 5 linked walls; spiral stair landmark; 2 crates (linked) + barrel; GREY_table → SM_table; all GREY_ deleted
Student project: W5 greybox → kit ≥4 pieces + location rebuilt + landmark started + 2 props; Core ≤150 per piece / ≤1,000 landmark / ≤300 props; Studio ≤50 (or justified) / ≤800 / ≤150 + kit sheet + clean-up; Stretch second room from the kit, one-object (two Line Arrays) vs linked floor trade-off
Deliverables:   master scene v004+, kit sheet, Statistics screenshot, shaded + wireframe pair, log entry 7
Budgets/stats:  floor 2, wall 10 (12 closed), doorway 40, window 58, corner 10; room 24 objects / 190 tris; stair 220 (steps 192 + column 28), 3.0 m, 1.216 m across; crate 60 (×2, linked); barrel 136; table 140; ENV 30 objects, **806 tris drawn** (Statistics shows 676: 5.3 counts a shared mesh once); scene 1,606; Merge removed 0; open edges only at floor level
Rubric:         3,3,3,3,3,2,2,3,3,3 = 28/30, pass 1
Open issues:    room is 4.2 m outside on the 1 m grid, not the W3 sheet's 4.4 m (window y 0.2–0.8): taught as "the grid wins", W3 sheet not regenerated. Collection instances deferred (linked duplicates do the job in one scene). Statistics undercount of shared meshes must be remembered in W12's asset review. Snapping popover screenshot shows the Week 5 GREY_stair (correct for Part C). W4 plan rows 7 and 10 updated (props built W7, unwrapped W10)

## Week 08: Character I  [status: shipped]
SQA:            O2 hero character body built to scale from the W3 reference drawings (model-over-reference figure, pixel for pixel); authentication log entry 8 (dated Statistics screenshot, per-piece counts, model-over-reference)
New skills:     reference images (Add › Image › Reference, Size = px ÷ px per m, Opacity, Selectable off); Mirror with Clipping on a half mesh; extrude (E) along the normal with the safe-extrude rules; overlapping-pieces assembly (closed pieces, Triangle Fan caps, A-pose from a shoulder pivot, hand parented to arm)
Reused skills:  Save As with a version, F2, F9, N sidebar, Ctrl+P, Origin to 3D Cursor (W1); Outliner rename/eye, height stick (W2–W3); Ctrl+R + typed Global Median, Alt+Z, X › Vertices, Ctrl+A Scale (W5); Mirror Object, Statistics per part, multi-object Merge by Distance (W6); Cursor to Selected › Origin to 3D Cursor, S Shift+Z (W7)
Last Light:     week03_partB (char_keeper_blockout_v001, 196 tris) → week08_partA–E (char_keeper_v001): blockout hidden in BLOCKOUT_keeper; REF_front/REF_side; SK_keeper_head, _coat, _arm (+ child _hand), _boot, parented to the coat (origin on the floor)
Student project: W3 turnaround + blockout → character body from ≥4 overlapping pieces at real height; Core ≤3,000 tris; Studio A-pose, no n-gons, body ≤1,200 + per-piece list, model-over-reference, shaded + wire; Stretch swap head/hat ≤200, 320 × 240 read test
Deliverables:   char_<name>_v001.blend, model-over-reference screenshot, Statistics screenshot, piece list, log entry 8
Budgets/stats:  head 120 (box 20 → loops, outer column S Y 0.7, nose E 0.05 adds 3 faces), coat 64 (8-sided, Triangle Fan), arms 72 (6-sided, 36 each), hands 56 (28 each), boots 56 (28 each) = **368 tris**, 5 objects; height 1.37 m to the head (hat W9 → 1.6), 1.366 m hand to hand; A-pose Rotation Y −35 from (0.27, 0, 1.18); Merge removed 0; 0 n-gons, 0 non-manifold, 0 loose
Rubric:         3,3,3,3,3,2,2,3,3,3 = 28/30, pass 1
Open issues:    Character budget check (PS1_DIRECTION asks to confirm 800–2,000 against the real keeper): the body is 368; confirm with the W9 finished count; the aim may be generous for this style. Head shows only 12 cm of face between collar (1.25) and brim (1.37), by design of the W3 sheet: the hat in W9 completes the silhouette. Bevel on box corners makes n-gons (found in the build), so the page rounds by scaling a column. Arm rotation is left on the object for now: apply transforms in W9 before export. Old public/ref/keeper_*.png (400 px per m) and w8_*.jpg removed.
Direction (lecturer, 2026-12-13): Weeks 8–9 follow the PS1 overlapping-pieces method, ordered after Grant Abbitt's PS1 character video (linked for further study only, nothing copied). W8 = reference, head + Mirror, torso, arms and hands, legs and feet, assembly. W9 = hat, face and costume details, clean-up checklist, apply transforms, FBX export, formative check-in.

## Week 09: Character II  [status: built (pre-audit)]  FORMATIVE check-in
SQA:            O2; formative check-in; log entry 9
New skills:     edge flow rules; joint loops (3 per joint); loop slide (G G); mitten hands; simple face by extrude and inset; wireframe overlay; object colour display
Reused skills:  loop cuts, inset, extrude (W5); Statistics (W6); Mirror and Subdivision (W8)
Last Light:     keeper blockout → finished keeper with lantern
Student project: blockout → finished character
Deliverables:   character, wireframe, check-in notes, log entry 9
Budgets/stats:  keeper 7,960 tris *(claimed, W12 screenshot)*
Rubric:         1,2,3,1,2,2,1,3,2,0 = 17/30 (audit)
Open issues:    no clean-up checklist; budget counted with subdivision; W9 joint edge-flow content depends on the PS1 decision above (overlapping pieces hide joints instead of bending them)

## Week 10: UVs  [status: built (pre-audit)]
SQA:            O2 (surfacing groundwork); log entry 10
New skills:     UV Editing workspace; generated Color Grid checker; Image Texture node (first use); mark seam; Unwrap (Angle Based); Smart UV Project; texel density; Average Islands Scale; Pack Islands; multi-object editing
Reused skills:  edge and loop select (W5); Mirror modifier display (W8)
Last Light:     untextured props and keeper → all unwrapped
Student project: models → all unwrapped, checker screenshots
Deliverables:   unwrapped assets, checker screenshots, log entry 10
Budgets/stats:  no texel density figure set
Rubric:         1,2,3,2,2,1,1,3,2,0 = 17/30 (audit)
Open issues:    texture approach not chosen (decision Q1)

## Week 11: Surfacing  [status: built (pre-audit)]
SQA:            O2 (surface appropriately); log entry 11
New skills:     Shading workspace; Principled BSDF (Base Color, Metallic, Roughness, Normal); Link Materials (Ctrl+L); glass with Transmission and Blended render method; procedural wood nodes; Emission; Texture Paint; saving images; world colour; point and area lights; object shadow visibility; EEVEE F12
Reused skills:  UVs (W10); cameras (W3)
Last Light:     unwrapped assets → materials and first lit render
Student project: unwrapped → surfaced assets, 1 painted texture, first render
Deliverables:   materials, painted texture, render, log entry 11
Budgets/stats:  —
Rubric:         1,1,2,1,2,1,1,3,1,0 = 13/30 (audit)
Open issues:    texture approach (Q1); procedural doesn't export; lighting belongs in W16; candle and flame now exist as separate objects (W6: SM_lantern_candle, SM_lantern_flame), ready for Emission

## Week 12: Asset review  [status: built (pre-audit)]  GATE O2
SQA:            **O2 hand-in** (≥ 4 surfaced models, to scale); log entry 12
New skills:     empties as pivots; parenting a camera; insert keyframe (I); frame range; Graph Editor; interpolation (Bézier vs Linear); render animation (Ctrl+F12); orthographic camera; wireframe capture
Reused skills:  cameras (W3); lights (W11); Statistics (W6)
Last Light:     surfaced assets → turntables, wireframes, ortho reference comparison
Student project: surfaced assets → O2 review pack
Deliverables:   turntable, wireframe, comparison and .blend per asset
Budgets/stats:  keeper 7,960 tris *(claimed)*
Rubric:         1,2,3,1,2,2,1,2,2,0 = 16/30 (audit)
Open issues:    keyframes taught ahead of W13; O2 gate page missing; room counts must add piece × copies (Statistics counts linked meshes once, found W7); the Unity import check (Filter Mode Point, scale 1, rotation 0) of the W6 FBX settings has not been done yet: needs a Unity 6 editor

## Week 13: Bring it to life  [status: planned]
SQA:            O3 (move models)
New skills:     (planned) keyframe workflow, timing and spacing, ease in/out, anticipation, overlap, Graph Editor polish
Reused skills:  insert keyframe, Graph Editor, interpolation (W12 if kept)
Last Light:     lantern turntable → lantern animation test (the ring's pivot is already on its hinge from W6, for overlap)
Student project: hero prop animation test
Open issues:    depends on the W12 decision (turntable rig supplied or not)

## Week 14: Rigging  [status: planned]
SQA:            O3 (move models)
New skills:     (planned) armature, Rigify or a simple hand-built rig, weight painting, posing
Open issues:    rig choice depends on the character topology decision (Q2)

## Week 15: Layout and blocking  [status: planned]  FORMATIVE animatic
SQA:            O3 (assemble per storyboard; move camera)
New skills:     (planned) Link / Append assets into the master scene, camera animation, NLA, blocked animatic

## Week 16: Polish and light  [status: planned]
SQA:            O3 (pace and timing)
New skills:     (planned) arcs, holds, spacing polish, three-point and world lighting, EEVEE settings, AgX

## Week 17: Delivery  [status: planned]  GATE O3
SQA:            **O3 hand-in** (30 s, appropriate format)
New skills:     (planned) PNG sequence render, encoding to H.264 MP4, title card, file checks

## Week 18: Premiere  [status: planned]  REMEDIATION
SQA:            remediation for anyone not yet competent
New skills:     (planned) showreel breakdown (turntables, wireframes, shot reel)

---

## Skills index

| Skill | Introduced | Reused in |
|---|---|---|
| Interface, navigation, numpad views | 1 | all |
| Metric units / unit scale | 1 | 4 |
| Add primitive + Adjust Last Operation (F9) | 1 | 2, 3, 5, 6, 7 |
| G/R/S, axis lock, typed values | 1 | all |
| N sidebar dimensions | 1 | 2, 3, 5, 7 |
| Duplicate (Shift+D) | 1 | 3, 5 |
| Rename (F2), naming | 1 | all |
| Parent (Ctrl+P) | 1 | 3, 12 |
| Set Origin › Origin to 3D Cursor | 1 | 3, 5, 6, 7 |
| Statistics overlay (reading the count) | 1 | 6, 7, 9, 12 |
| Emulate Numpad / 3 Button Mouse | 1 | — |
| Collections (M) | 1 | 2, 3, 4, 5 |
| Versioned save (Save As `_v001`) | 1 | all |
| Viewport shading for silhouettes (Flat, Custom colour and background) / overlays | 2 | 9, 10, 12 |
| Hide (H / Alt+H) | 2 | — |
| Local View (Numpad /) | 2 | 8, 9 |
| Scope Calculator (hours → verdict → budget) | 2 | 4 |
| Treatment (7 headings) | 2 | 3, 4 |
| Viewport Render to image | 2 | 12 |
| Shape language / silhouette | 2 | 8 |
| Camera, focal length, View Lock › Camera to View | 3 | 4, 5, 11, 12 |
| Output resolution / fps / frame range | 3 | 4, 12 |
| Timeline markers + Bind Camera to Markers | 3 | 4 |
| F12 render + Save As | 3 | 11, 12 |
| Outliner Delete Hierarchy | 3 | — |
| Storyboard layout, reference sheet at a stated scale | 3 | 4, 8 |
| File › Append | 2 | 3, (15) |
| Project folders, relative paths | 1 (folders), 4 (relative output path) | 11, 12, 17 |
| Save Incremental | 4 | all after |
| Render Engine EEVEE | 4 | 12, 16, 17 |
| Outliner colour tags, Batch Rename | 4 | 7 |
| Production plan, crunch check, greenlight sign-off | 4 | 9, 12, 15 |
| Edit Mode, select modes, loop select, X-ray | 5 | 6–10 |
| Typed Median (Global) in Edit Mode | 5 | 7, 8 |
| Apply Scale (Ctrl+A) | 5 | 6, 7, 8, 12 |
| Select All by Trait › Non Manifold | 5 | 9, 12 |
| Loop cut and slide | 5 | 7, 8, 9 |
| Delete faces, Bridge Edge Loops | 5 | 7 |
| Inset, extrude | 5 | 7, 8, 9 |
| Bevel tool (Segments) | 5 | 6 (as a modifier) |
| Modifier stack (add, Move to First, delete) | 6 | 7, 8, 9 |
| Bevel (Angle limit) / Array (5.3 node-based, Circle) / Solidify / Mirror (Mirror Object) | 6 | 7 (Array Transform, Line), 8 |
| Shade Auto Smooth (Smooth by Angle) | 6 | 7, 8, 9 |
| Statistics per part, budget pass | 6 | 7, 9, 12 |
| Clean-up checklist (Merge by Distance, Recalculate Outside, Non Manifold) in multi-object Edit Mode | 6 | 7, 9, 12 |
| Apply Rotation & Scale on parented parts | 6 | 7, 12 |
| Origin on a moving part's pivot | 6 | 13, 14 |
| FBX export (class Unity settings) | 6 | 12 |
| Corner pivot: Cursor to Selected › Origin to 3D Cursor | 7 | 8, 14 |
| Vertex snapping (Snap Base Active, Shift+Tab) | 7 | 15 |
| Linked duplicate (Alt+D), shared mesh users, counting piece × copies | 7 | 12, 15 |
| Array Shape › Transform (move + turn per copy) | 7 | — |
| Modular kit rules (grid, corner pivots, names with sizes) | 7 | 12 |
| Reference images at true scale (Size = px ÷ px per m, Opacity, Selectable off) | 8 | 9, 12 |
| Mirror with Clipping on a half mesh; extrude along the normal (safe-extrude rules) | 8 | 9 |
| Overlapping-pieces character (closed pieces, Triangle Fan caps, A-pose from a shoulder pivot) | 8 | 9, 14 |
| Subdivision Surface | not taught (PS1: no live subdivision; W8 explains why) | — |
| Edge flow / joint loops | 9 | (14) |
| Wireframe overlay | 9 | 12 |
| Seams, Unwrap, Smart UV Project | 10 | — |
| Texel density, Average Islands Scale, Pack | 10 | — |
| Image Texture node, checker | 10 | 11 |
| Principled BSDF, Link Materials | 11 | — |
| Procedural node texture | 11 | — |
| Emission | 11 | — |
| Texture Paint, save image | 11 | — |
| Lights (point, area), world colour | 11 | 12 |
| Insert keyframe, Graph Editor, interpolation | 12 | (13) |
| Render animation (Ctrl+F12) | 12 | (17) |
| Orthographic camera, Film › Transparent | 3 | 8 (reference images), 12 |
| **Not yet taught anywhere** (documented in the Studio Bible, still to be taught in a week): collection instances, sharp edges / Weighted Normal, palette atlas, the Unity import check | — | — |
