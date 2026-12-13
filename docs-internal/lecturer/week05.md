# Week 05: Greybox, lecturer notes

## Run-sheet (240 min)

| Clock | Min | Activity | Lecturer is doing |
|---|---|---|---|
| 0:00 | 10 | Warm-up: stool, seat 45 cm, from primitives | Walk round checking N-sidebar typing. Ask "where's its origin?" |
| 0:10 | 15 | Key ideas | Show the Week 3 three-box wall beside today's one-piece wall. Demo Apply Scale on a stretched cube: inset 0.04 before and after. |
| 0:25 | 15 | Part A | Make sure everyone is in the `ENV` collection before adding the cube. |
| 0:40 | 25 | Part B | Go slowly on the first loop cut: hover, wheel, click, right-click. Then make a show of clicking **Global**. |
| 1:05 | 10 | Part C | Hands off: students repeat the recipe. Help only with the Global button. |
| 1:15 | 25 | Part D | Demo the extrude direction: positive goes along the normal, which points down here. |
| 1:40 | 15 | Part E | Play the whole teaser through the cameras on the projector. |
| 1:55 | 10 | Break | |
| 2:05 | 95 | Challenge | Desk crits: scale applied? Openings to sheet size? Played through every camera? |
| 3:40 | 15 | Camera walkthrough | Pairs, fixed prompt. Pick two to show on the projector. |
| 3:55 | 5 | Log entry 5 | Screenshot through the hero camera + camera-check notes. |

## Before the session

- Open `week05_partE.blend` and `week04_partB.blend` on the lecturer PC.
- Collect any Outcome 1 resubmissions: they're due by the end of this week (confirmed 2026-12-13).

## Demo tips

- **Loop cut:** the loop runs at right angles to the edge you hover over. Wheel up adds cuts; right-click after clicking keeps them centred (otherwise they slide with the mouse).
- **Median Global/Local:** the Edit Mode sidebar defaults to **Local**. On the back wall Local Z is 1.5 m lower than Global, so typing 2.1 in Local puts the cut at 3.6 m, off the wall. This is the most common fault today.
- **Bridge Edge Loops:** needs exactly the two hole loops selected, in edge mode. On the doorway it fills sides and top only, leaving one face across the threshold to delete.
- **Extrude:** E then a positive number moves along the face normal. Underneath the table the normals point down, so 0.7 goes down. The old page said −0.7, which grows legs up through the top.
- **Selecting the four corners:** after the loop cuts, look from below (Ctrl+Numpad 7) and click the 6 cm squares at the corners of the inset area, not the border ring.

## Common faults

| Fault | Cause | Fix |
|---|---|---|
| Lopsided bevel or inset | Scale not applied | Undo, Object Mode, Ctrl+A › Scale, redo |
| Loop lands off the wall | Typed in Local | Click Global, retype |
| Loop cut runs the wrong way | Hovered the wrong edge | Hover an edge across the direction wanted |
| Bridge fails | Face or extra edge selected | Edge mode, Alt+click, Shift+Alt+click |
| Flicker in the doorway floor | Underside face left | Delete it (X › Faces) |
| Legs up through the top | Typed −0.7 | Undo, E 0.7 |
| Whole underside extruded | Too much selected | Alt+A, click only the 4 corners |
| Table floats or sinks after moving | Origin in the top's centre | Cursor to the floor point, Origin to 3D Cursor |

## Questions to ask in role as client

- "Play me shot 2. Does your hero actually fit through that door?"
- "Where did that wall height come from? Show me on your sheet."
- "This wall's scale says 2.2. What happens when you bevel it?"
- "Which shot changed most now the walls are solid, and is it better or worse?"

## What to look for (formative)

- Scale `1.000` on every edited object.
- Openings at sheet sizes; heights consistent across openings.
- Non Manifold selects nothing on walls.
- Every storyboard camera still frames its shot; any re-framing written in the log.
- `GREY_` names; a new version saved with Save Incremental.

## Catch-up route

- Missed the session: work from `week05_partA.blend` through E (each about 15–25 min).
- Stuck on the doorway: open `week05_partB.blend` and do the window (Part C) on their own wall.
- No time for the table: their own furniture piece goes in the Studio tier; Core doesn't need it.

## Measured facts (from the build, Blender 5.3.1)

- Back wall: 22 faces, 44 tris, no non-manifold edges. Left wall with window: 32 faces, 64 tris. Table: 70 faces, 140 tris, 1.0 × 0.6 × 0.75 m. ENV total 374 tris (Week 3 room: 186).
- Scale before Apply: back wall 2.2, 0.1, 1.5; left wall 0.1, 2.2, 1.5.
- Checkpoints week05_partA–E, each about 105–110 KB.
