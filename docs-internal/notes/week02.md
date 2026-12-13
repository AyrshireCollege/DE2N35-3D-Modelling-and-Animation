# Week 02 spec: The pitch (Phase 1, step 1: PLAN)

## Learning outcomes ("By the end you can…")

| # | Outcome | Serves |
|---|---|---|
| 1 | Write a one-page treatment with all seven headings (Title, Duration, Target audience, Aims, Structure, Equipment, Budget) | O1 treatment (taught and drafted; handed in Week 4) |
| 2 | Estimate the hours your teaser needs with the Scope Calculator, cut scope until it fits, and turn the hours into a budget | O1 "paperwork must reflect the budget"; Part C rule 6 (scope control) |
| 3 | Use shape language (circle, square, triangle) to give a character a personality | O1 reference drawings (Week 3) groundwork; O2 craft |
| 4 | Test a design by its silhouette from the front and side, and explain why it reads or doesn't | O2 craft; Studio Bible "portfolio test" |
| 5 | Reuse a model from another file (Append) and isolate objects (Local View) | O2 workflow; kit and character weeks reuse both |
| 6 | Record the decision and evidence in a dated log entry | Authentication |

## Skills

New (3 Blender skills + 2 planning tools):
1. **Append** a collection from another `.blend` (File › Append…).
2. **Viewport Shading for silhouettes:** Lighting Flat, Color Custom (black), Background Custom (white); labels checked against the 5.3 RNA; Overlays off; H / Alt+H hide.
3. **Local View** (Numpad /) and **View › Render Viewport Preview** › Image › Save As.
4. Planning: the treatment template; the Scope Calculator (hours → verdict → budget).

Reused (from W1, on purpose): Add primitives; typed Location / Rotation / Dimensions in the N sidebar; Shift+D; numpad views; Home; Outliner collections and M; versioned Save As; F2 rename; parenting (the lantern copies move by their base); Statistics overlay.

## Last Light state

- Start: `week01_partC.blend` (the lantern, 604 tris).
- End: `char_keeper_shapes_v001.blend` = three keeper studies (A round, B square, C triangle), each 1.6 m tall, each holding a copy of the lantern, in collections `CHAR_A_round`, `CHAR_B_square`, `CHAR_C_triangle`; the appended `PROPS` hidden as the master copy. Checkpoints `week02_partA/B/C.blend`. Plus two silhouette images, a Last Light treatment (v002) and a Scope Calculator worked example (37.5 h of 38.0 h; budget £891.00).

## Student project state

- Start: one chosen idea and a mood board (W1).
- End: treatment draft (all seven headings), a first Scope Calculator verdict, three hero silhouettes (front; side at Studio), team vote, log entry 2.

## Run-sheet (240 min)

| Clock | Min | Block |
|---|---|---|
| 0:00 | 10 | Warm-up: speed-model a 60 cm crate (W1 skills) |
| 0:10 | 10 | Stand-up: your idea in one sentence |
| 0:20 | 25 | Key ideas: the treatment; scope and budget (worked example); shape language and silhouettes |
| 0:45 | 75 | Tutorial A (10) + B (20) + C (25) + D (20) |
| 2:00 | 10 | Break |
| 2:10 | 85 | Challenge |
| 3:35 | 15 | Show-and-tell: silhouette line-up (fixed prompt) |
| 3:50 | 10 | Production log entry 2 |
| | **240** | Teaching 41.7% (key ideas + tutorial) · challenge 35.4% · critique + log 10.4% · warm-up, stand-up and break 12.5% |

## Risks

- **Viewport Render ignores the white viewport background.** Found in the build: the saved image has a light grey background (the World colour). The page says so; black on grey still reads.
- **Side views lose the lantern** for all three designs (it hangs beside the body). Found in the build; turned into a teaching point (design for the angle the camera will see).
- Default UV spheres are heavy: keeper A is 7,324 tris (6,720 without the lantern) against 84 for B's body. Teach it as budget awareness, not a problem (shape studies are thrown away).
- Typing Dimensions on a rotated cone: the sidebar's Dimensions follow the object's own axes, so C's arm keeps its length when rotated. Confirmed by the build (heights all 1.6 m).
- Students may add parts into the wrong collection: tip to click the collection first so new objects land in it.
- Laptops and Macs without a numpad: Local View is also bound to the main-keyboard `/` (checked in the keymap), and Emulate Numpad (W1) covers Numpad 1 and 3.
- Day rate of £150 is a teaching figure. Lecturer to confirm or change (one cell in the workbook and one line on the page).

## Review (Phase 1, step 4), pass 1

| # | Score | Evidence |
|---|---|---|
| R1 | 3 | Every keeper part built headless in 5.3.1 from the page's own tables (`build_week02.py`). Menu labels checked in the 5.3 UI source and RNA: File › New › General, File › Append…, Outliner New Collection and Select Objects, Viewport Shading (Flat / **Custom** / **Custom**: corrected from "Single/Viewport" before shipping), View › Render Viewport Preview, Image › Save As (Shift+Alt+S), Local View (Numpad / and /). Viewport Render run for real in the GUI: it saves a grey World background, and the page says so. Gaps: no screenshot of the Append file browser or the Shading popover. |
| R2 | 3 | Three checkpoints; every value in tables; the lantern copy method matches the build; the "click the collection first" step is explicit. |
| R3 | 3 | Treatment, Scope Calculator and silhouettes all feed Greenlight. Stretch uses only R (W1) and today's tools. |
| R4 | 3 | `CHAR_` collections, L/R from the character's view, `REF_` stick, `char_keeper_shapes_v001.blend`, triangle cost made visible (6,720 vs 84). Export not relevant yet. |
| R5 | 3 | All seven treatment headings taught with a worked example; budget follows from hours ("paperwork must reflect the budget"); log entry 2. |
| R6 | 2 | 240 min exactly. Tutorial is 19 parts + 3 lantern copies + renders in 75 min: tight for a weak student; checkpoints B/C and the catch-up route cover it. Challenge Core is heavy for 85 min and relies on the 1 h home task. |
| R7 | 3 | Jargon defined (treatment, scope, contingency, append, silhouette, Local View); both OSes via `Key`; laptop `/` note; all images have alt text; verdict is in words, not just colour. |
| R8 | 3 | Industry why for silhouettes, scope, L/R, triangle cost, the side-view weakness and combining designs. |
| R9 | 2 | Consistent with W1, the Studio Bible, the Last Light story and the existing keeper reference. But the W3 page still plans 10 cameras against today's 8-shot treatment: fix in W3. |
| R10 | 2 | Core achievable with home time; Studio and Stretch add real craft (side view, action poses, two scopes). Stretch is good, not hard. |
| **Total** | **27/30** | **Pass** (no criterion below 2). |
