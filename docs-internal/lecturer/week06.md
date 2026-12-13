# Week 06: Hero prop, lecturer notes

## Run-sheet (240 min)

| Clock | Min | Activity | Lecturer is doing |
|---|---|---|---|
| 0:00 | 10 | Warm-up: what makes a hero prop? | Show three game hero props on the projector (a key, a weapon, a light source). Ask: what would the camera see in a close-up? |
| 0:10 | 20 | Key ideas | Stack figure on the projector. Live: add a Bevel to a cylinder, show Limit Method None (188) vs Angle (124). Write the four PS1 budgets on the board and leave them up. |
| 0:30 | 15 | Part A | Make everyone read Statistics before and after the Bevel. Point at the pin on Smooth by Angle. |
| 0:45 | 10 | Part B | Say out loud: "**Array**, not Array (Legacy)." Then Count 6 and back to 4. |
| 0:55 | 20 | Part C | Do the roof Bevel experiment slowly: 252 → Move to First → 188 → delete. Ask the room to vote before you delete it. |
| 1:15 | 20 | Part D | Put the per-part table on the board as students read their numbers. |
| 1:35 | 25 | Part E | Demo the export window on the projector; students copy the settings table from the page. |
| 2:00 | 10 | Break | |
| 2:10 | 90 | Challenge | Desk crits: Statistics on? Sizes from the sheet? Budget pass written? |
| 3:40 | 15 | Show-and-tell | Everyone writes prop + count on the board. Pick the lowest and highest counts and ask why. |
| 3:55 | 5 | Log entry 6 | Statistics screenshot + shaded/wireframe pair + budget list. |

## Before the session

- Open `week06_partE.blend` (finished lantern) and `week01_partC.blend` (v001) on the lecturer PC for the before/after.
- Check the lab PCs run **Blender 5.3**: the node-based **Array** (Shape › Circle) is what the page teaches. Older Blender versions only have the legacy Array.
- Make sure students can write into `03_Blender/exports/` on their drive.

## Demo tips

- **Statistics** reads *selected / whole scene* in Object Mode. Click a part to read its own count; select all for the total.
- **Bevel defaults:** Amount 0.1 m (huge on a prop), Segments 1, Limit Method Angle 30°. Only Amount needs changing.
- **Shade Auto Smooth** adds a **Smooth by Angle** modifier (geometry nodes), pinned last. Running it again on a part that already has one does not add a second (checked in the build).
- **Array (5.3):** Add Modifier › Generate lists **Array** (node-based) and **Array (Legacy)**. Array › Shape › Circle spins copies round the object's origin at **Radius**; Count defaults to 3. The bar's origin must be on the centre line first (Location X 0).
- **Solidify:** Offset −1 grows inwards (keeps the sheet's outer size). Rim › Fill on.
- **Stack order:** on the roof, Bevel under Solidify = 252 tris, Bevel above = 188, no Bevel = 124. Use it to show order changes both look and cost.
- **Mirror:** without a Mirror Object the lug mirrors across its own origin and lands on itself. Mirror Object = SM_lantern_base fixes it.
- **Ctrl+A danger:** over the Modifiers tab, Ctrl+A **applies** the modifier. Over the viewport it opens the Apply menu. Warn before Part E.
- **Non Manifold** in Edit Mode shows the mesh before modifiers, so the glass (32 verts) and roof (16 verts) rims light up. Expected. After modifiers every part is closed (checked in the build).
- **Export:** Object Types is a row of toggles; clicking Mesh alone leaves only Mesh on. The Animation panel's tick box is on its header.

## Common faults

| Fault | Cause | Fix |
|---|---|---|
| Huge bevel | Default Amount 0.1 m | Type 0.004 |
| Bevel runs up every side | Limit Method None | Angle 30° |
| Copies in a heap / wrong centre | Origin not on the centre line | Location X 0 (and Y 0) |
| No Shape setting on the Array | Picked Array (Legacy) | Delete, add Array |
| Glass fatter than the sheet | Offset 1 | Offset −1 |
| Mirror copy on top of the original | No Mirror Object | Mirror Object = base |
| Modifier vanished | Ctrl+A over the Modifiers tab | Ctrl+Z |
| Parts jump on apply | All Transforms on children | Undo; Rotation & Scale |
| Camera or light in the FBX | Object Types not set | Mesh only |

## Questions to ask in role as client

- "Show me where your triangles went. Which part would you cut first if I halved your budget?"
- "What does this bevel buy me on screen, in the shot where the prop appears?"
- "Which part of this moves in the teaser? Where does it pivot from?"
- "If I ask for six bars instead of four tomorrow, how long will it take you?" (Answer with Array: ten seconds.)

## What to look for (formative)

- Statistics screenshot dated, count at or under 1,000 (Core) / inside 300–800 (Studio).
- Sizes match the reference sheet; origin on the floor; `SM_` names; parented.
- Modifiers each doing a nameable job; at least one rejected decision noted (Studio).
- Clean-up run and any Non Manifold explained; Rotation & Scale applied; FBX in `03_Blender/exports/` (Studio).

## Catch-up route

- Missed the session: work from `week06_partA.blend` through E (each 10–25 min).
- Short of time: Parts A–C give the core modifier skills; Part D's budget pass and Part E's export are Studio-tier on their own prop.
- Stuck on their own prop: model it from primitives like the Week 1 lantern, then add Bevel + one other modifier for Core.

## Measured facts (from the build, Blender 5.3.1)

- Start: Week 1 lantern 604 tris. After A: 668 (base 60 → 124; Limit Method None would be 188). After B: 668 (bars 112, one object; Count 6 = 168). After C: 800 (glass 128, roof 124; roof Bevel tried: 252 below Solidify, 188 above). After D: 656 (knob 120 → 48, ring 192 → 96, lugs 24). Final: **708 tris**, 9 parts, 0.35 m tall, 0.17 m wide.
- Clean-up: Merge by Distance removed 0 vertices; Non Manifold before modifiers: glass 32 and roof 16 verts (rims); after modifiers: 0 on every part.
- FBX (FBX Units Scale, Apply Transform, Mesh only, Smoothing Face): UnitScaleFactor 100 (metres), Up Y, every part rotation 0 and scale 1, 41,948 bytes. Re-imported into Blender: 9 objects, 708 tris, 0.35 m tall.
- **Not yet checked in Unity itself**: no Unity editor on the build machine. The Week 12 build does the Unity import check.
- Checkpoints: week06_partA 102 KB; B–E about 270 KB (the node-based Array is stored in the file).
