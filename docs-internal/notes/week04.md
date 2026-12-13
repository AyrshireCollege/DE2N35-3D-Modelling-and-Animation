# Week 04 spec: Greenlight (Phase 1, steps 1 and 4: PLAN and REVIEW)

## Learning outcomes ("By the end you can…")

| # | Outcome | Serves |
|---|---|---|
| 1 | Write an A4 week-by-week production plan whose hours match the Scope Calculator, with checkable "done when" criteria | O1 "A4 written plan of the work on a week by week basis"; "paperwork should reflect the budget" |
| 2 | Spot crunch weeks by comparing each week's hours with the hours available, and plan how to cover them | O1 (plan as a tool to keep on target); scope control (Part C rule 6) |
| 3 | Sort scope into Must / Should / Could and defend it in a 3-minute client pitch | O1 client agreement; lecturer as client (spec support notes) |
| 4 | Set up a master scene file: units, format, EEVEE, a relative output path, colour-tagged collections, stand-in naming, incremental saves | O3 groundwork (render output, Week 17); authentication (versioned files) |
| 5 | File and hand in the Outcome 1 pack against the evidence checklist | O1 hand-in; authentication |

## Skills

New (4 Blender skills):
1. Relative output path (`//../05_Renders/frames/LL_`) and PNG output.
2. Render Engine switch to EEVEE.
3. Outliner colour tags; Edit › Batch Rename… (Ctrl+F2) Find/Replace.
4. File › Save Incremental (Ctrl+Alt+S).

Planning: production plan (task / done when / hours / done ✓), crunch check, MoSCoW, greenlight sign-off.

Reused on purpose: Save As and versioning (W1); Output format and frame range, cameras and markers (W3); collections and Select Objects (W1–W2); Scene Units (W1); Scope Calculator and treatment (W2); storyboard and sheets (W3).

## Last Light state

- Start: `week03_partE.blend` (storyboard greybox, CAM_01–08 bound).
- End: `scene_lastlight_v001/v002.blend` = EEVEE, frames 1–720, output `//../05_Renders/frames/LL_` PNG, collections CHAR_keeper (red), PROPS (orange), LIGHTS (yellow, empty), ENV (green), CAMERAS (blue); 7 greybox pieces renamed `GREY_*`; 31 objects. Checkpoint `week04_partB.blend` (103 KB).
- Documents: `LastLight_Production_Plan_v001.docx` (37.5 h, matches the Scope Calculator), production plan template, greenlight sign-off form, project folder zip.

## Student project state

- Start: treatment draft, Scope verdict, storyboard, three reference sheets.
- End: Outcome 1 pack handed in, signed greenlight form, production plan, master scene file.

## Run-sheet (240 min)

Warm-up 10 · key ideas 20 · tutorial 40 (A 10, B 20, C 10) · challenge 45 · break 10 · pitches 100 · hand-in 10 · log 5 = 240. The tutorial is under the usual 40% because the pitches take the session's centre.

## Risks

- Pitch slot: 100 min at 5 min each fits 20 students. A bigger class needs two rooms or a second marker.
- Students with an absolute output path (C:\…) won't notice until Week 17. The common-problems table and the lecturer check cover it.
- The resubmission date ("usually the end of Week 5") is a proposed policy for the lecturer to confirm.

## Rubric (pass 1)

| # | Score | Why |
|---|---|---|
| R1 | 3 | Labels checked against 5.3.1: Render Engine EEVEE (`BLENDER_EEVEE`), Batch Rename fields (Type Objects, Selected, Operation Find/Replace, Find, Replace), Ctrl+F2, Save Incremental Ctrl+Alt+S, Outliner colour-tag row, Units "Unit System" / "Unit Scale". Screenshots taken in 5.3.1. |
| R2 | 3 | Part B starts from checkpoint week03_partE and every value matches build_week04.py; checkpoint B. |
| R3 | 3 | The challenge uses W1–W4 skills only. |
| R4 | 3 | Folder structure, versioned names, relative paths, stand-in naming. |
| R5 | 3 | New Outcome 1 page maps all four SQA evidence items word for word, defines "client-presentation standard", sets the hand-in format, authentication and the "Not yet" route. Signed form as evidence. |
| R6 | 2 | The tutorial is short and safe, but the pitch slot only fits about 20 students. |
| R7 | 3 | Plain language, alt text, Windows and macOS keys, the path's backslash display explained. |
| R8 | 3 | Why a plan is a checkable promise, why totals hide crunches (with Last Light's real numbers), why `//` and why `GREY_`. |
| R9 | 3 | Plan hours tie to the Week 2 calculator (37.5 of 38.0); PS1 budgets used in "done when"; 8 shots. |
| R10 | 2 | Core is clear; Stretch (plan B, 5-slide deck) is useful but not hard. |
| **Total** | **28/30** | Pass on pass 1. |
