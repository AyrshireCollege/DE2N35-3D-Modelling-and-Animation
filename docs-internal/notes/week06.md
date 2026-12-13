# Week 06 spec: Hero prop (Phase 1, steps 1 and 4: PLAN and REVIEW)

## Learning outcomes ("By the end you can…")

| # | Outcome | Serves |
|---|---|---|
| 1 | Add, set and reorder modifiers in the stack, and explain what order changes | O2 (make models); Studio Bible rule 4 |
| 2 | Use Bevel (Angle limit), Array (Circle), Solidify and Mirror (Mirror Object) for a named job each | O2 |
| 3 | Read triangle counts per part and in total with Statistics, run a budget pass, and land a hero prop inside 300–800 | Studio Bible rule 2; authentication (dated Statistics screenshot) |
| 4 | Shade hard and soft edges on purpose with Shade Auto Smooth | Studio Bible rule 4 |
| 5 | Put a moving part's origin on its pivot, run the clean-up checklist, apply Rotation & Scale | Studio Bible rules 1, 3 |
| 6 | Export an asset to FBX with the class Unity settings | Studio Bible rule 7 |
| 7 | Model a hero prop to the sizes on its reference sheet | O2 "built to scale from the reference drawings" |

## Skills

New (grouped, 4): the modifier stack with Bevel / Array (5.3 node-based, Shape Circle) / Solidify / Mirror (Mirror Object), including Move to First and delete; Shade Auto Smooth (Smooth by Angle, pinned last); budget pass (per-part Statistics); clean-up checklist in multi-object Edit Mode + Apply Rotation & Scale + FBX export. 

Reused on purpose: Save Incremental (W4); Statistics reading, Shift+A + F9 primitives, F2, Ctrl+P parenting, Origin to 3D Cursor, N sidebar typing (W1); Outliner Ctrl+click (W3); Tab, 3 face select, X-ray, X › Faces, Ctrl+Numpad 7, Ctrl+A › Scale, Non Manifold, Shift+C, sidebar View tab 3D Cursor (W5).

## Last Light state

- Start: `week01_partC.blend` (prop_lantern_v001, 9 parts, 604 tris). The lantern is its own asset file; it joins the master scene in Week 15.
- End: `week06_partE.blend` = prop_lantern_v002: 9 parts (base, glass, bars, roof, knob, handle, lug, candle, flame), 708 tris, 0.35 × 0.17 m, ring pivot at Z 0.275, rotation & scale applied, exported SM_lantern.fbx.

## Student project state

- Start: hero-prop reference sheet (W3); maybe a W1 hero-prop blockout.
- End: finished hero prop to sheet sizes, ≥2 modifiers (Core) / ≥3 + budget pass + export (Studio); log entry 6.

## Run-sheet (240 min)

Warm-up 10 · key ideas 20 · tutorial 90 (A 15, B 10, C 20, D 20, E 25) · break 10 · challenge 90 · show-and-tell 15 · log 5 = 240.

## Verified in Blender 5.3.1 (not just assumed)

- **Add Modifier › Generate › Array is now a node-group asset**; the classic modifier is listed as **Array (Legacy)**. Its inputs include Shape (Line / Circle / Curve / Transform), Count (default 3), Radius (default 0), Central Axis (Z), Circle Segment (Full). Circle + Count 4 + Radius 0.07 on a bar at the centre line puts four bars at ±0.07 on X and Y (bounds ±0.076 with the 6 mm bar). This replaces the old page's Object Offset + Empty method, so the W7 stair can use Array › Shape › Transform instead of an Empty (to be built in W7).
- Bevel modifier defaults: Amount 0.1 m, Segments 1, Limit Method Angle, 30°. Base 60 → 124 tris; Limit Method None 188.
- Shade Auto Smooth (Object menu and right-click menu) adds **Smooth by Angle** (NODES), `use_pin_to_last` True, Angle 30°. A modifier added afterwards goes above it. Running it again does not add a second one.
- Solidify defaults: Thickness 0.01, Offset −1, Rim Fill on (panel label "Rim › Fill").
- Mirror defaults: Axis X, no Mirror Object. Axis Y + Mirror Object = base puts the lug pair at y ±0.009.
- Roof stack order: Solidify then Bevel 252; Bevel then Solidify 188; Solidify only 124. Modifier drop-down has "Move to First".
- UV Sphere panel label is **Rings** (not Ring Count); Torus: Major Segments, Minor Segments, Major Radius, Minor Radius.
- Ctrl+A over the Properties editor = object.modifier_apply (keymap) → Common problems row.
- M › By Distance in multi-object Edit Mode: "Removed 0 vertices". Non Manifold (edit mesh): glass 32, roof 16 verts; evaluated meshes 0 problems on every part.
- File › Export › FBX (.fbx) labels: Limit to › Selected Objects; Object Types (Empty, Camera, Lamp, Armature, Mesh, Other); Apply Scalings (All Local, FBX Units Scale, FBX Custom Scale, FBX All); Forward −Z / Up Y defaults; Apply Unit, Use Space Transform, Apply Transform (warning icon); Geometry › Smoothing (Normals Only / Face / Edge), Apply Modifiers; Animation tick box on the header. File › Import › FBX (.fbx) is the new importer (wm.fbx_import); the Python one is "FBX (.fbx) (Legacy)".
- FBX file parsed with io_scene_fbx.parse_fbx: UnitScaleFactor 100, UpAxis 1 (Y), FrontAxis 2 sign +1; no Lcl Rotation / Lcl Scaling on any model. Re-import: 9 objects, 708 tris, height 0.35 m.
- **Not verified in Unity**: Unity Hub is installed but no editor. The page says the Unity check happens in Week 12.

## Risks

- Students on non-5.3 Blender at home won't see the node-based Array → Aside explains Array (Legacy); lecturer note says check lab version.
- Ctrl+A over the modifier panel applies a modifier → Common problems + lecturer demo tip.
- Apply Transform (FBX) is flagged experimental and "known to be broken with armatures/animations" → fine for static props; revisit in W13 (animated lantern) and W14 (rig).
- Part E is the densest part (25 min); checkpoint D lets a weak student skip straight to the export.

## Rubric

### Pass 1

| # | Score | Why |
|---|---|---|
| R1 | 3 | Every menu, label, default and count from the 5.3.1 build or the 5.3 source; one wrong label caught before shipping (Ring Count → Rings); the 5.3 Array change found and taught. |
| R2 | 3 | Starts from week01_partC; checkpoints after A–E; every typed value matches build_week06.py. |
| R3 | 3 | Challenge uses only W1–W6 skills; export settings taught in Part E before the Studio tier asks for them. |
| R4 | 3 | Budget measured (708, inside 300–800), sizes from the sheet, origin on the floor, ring pivot on its hinge, SM_ names, clean-up, Rotation & Scale, FBX. |
| R5 | 3 | O2 finished model to scale from the reference sheet; dated Statistics screenshot + shaded/wire pair + budget list in log 6. |
| R6 | 2 | 240 min adds up, but five parts including an export in 90 min is tight for a weak student; relies on checkpoints and the catch-up route. Untested with a class. |
| R7 | 2 | Jargon explained (modifier, stack, non-destructive, chamfer, budget pass, LOD, FBX); both OSes via Key; alt text on every figure; labels as well as colour. But Part A step 2 buried a long explanation inside a numbered step, which a weak reader has to wade through mid-task. |
| R8 | 3 | Why the Angle limit, one segment, Offset −1, Mirror Object, the pivot, Rotation & Scale not All; try-judge-delete on the roof; where each skill carries over. |
| R9 | 3 | Sizes from the W3 sheet (its budget note updated to the PS1 numbers); Studio Bible §1 and §7 updated; Files and folders gains exports/; Last Light gallery updated. |
| R10 | 3 | Core is reachable from Parts A–C alone; Stretch (an LOD at half the triangles, judged at 10 m) is real studio work. |
| **Total** | **28/30** | Pass on pass 1. |

### Tidy after pass 1 (not needed to pass)

- R7: moved the "why" out of Part A step 2 into a short paragraph after the figure, and made the Limit Method None check its own step. Score left at 2 until the page has been read by a weak reader in class.
