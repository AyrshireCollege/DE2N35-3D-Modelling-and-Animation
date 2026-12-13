# Week 03: Shots and turnarounds, lecturer notes

## Run-sheet (240 min)

| Clock | Min | Activity | Lecturer is doing |
|---|---|---|---|
| 0:00 | 10 | Warm-up: potion bottle about 20 cm tall | Timer on. It checks typed Dimensions and scale from Weeks 1–2. Anyone whose bottle is 2 m tall gets a quick word about units. |
| 0:10 | 15 | Treatment peer review | Pairs swap drafts and tick the seven headings. Ask: "Does the Budget match the Scope Calculator?" Collect one strong Aims line to read out. |
| 0:25 | 20 | Key ideas | Show the five shot sizes, then the lens table. Demo the 180° rule physically: two students stand facing, you walk round them with a phone camera, cross the line and show the flip. Pacing: count 3.75 s out loud. |
| 0:45 | 10 | Tutorial Part A | Delete Hierarchy, the cone, origin to cursor, parent. The parenting moment ("move the coat, the whole keeper follows") is the callback to Week 1. |
| 0:55 | 15 | Tutorial Part B | Show perspective vs orthographic on the same camera: flick Type back and forth. Then 540 px per metre: "the keeper is 864 pixels tall; measure it." |
| 1:10 | 15 | Tutorial Part C | Greybox from the table. Say "click Scene Collection first" *before* Append, then show what happens if you don't. |
| 1:25 | 25 | Tutorial Part D | Build CAM_01 live. Let students type the rest. Anyone not past CAM_04 by 1:40 opens checkpoint D. |
| 1:50 | 15 | Tutorial Part E | Markers and binding live, then everyone plays the animatic. Rendering the 8 frames can finish during the challenge. |
| 2:05 | 10 | Break | |
| 2:15 | 80 | Challenge | First 40 min: greybox and storyboard (desk crits on pacing and the 180° rule). Last 40 min: reference sheets. Push the hero turnaround first: Week 8 models over it. |
| 3:35 | 15 | Show-and-tell | Storyboards against the clock in pairs, three fixed questions. |
| 3:50 | 10 | Production log | Check: dated, storyboard image, one sheet, the timing and feedback. |

## Before the session

- Open `week03_partA–E.blend` for catch-up.
- Print one copy of `templates/DE2N35_Storyboard_Template.docx` per student for anyone drawing by hand. It was built with python-docx and checked for structure (4×4 table, 16:9 frame cells) but not opened in Word on this machine: open it once before class.
- Have `examples/LastLight_Storyboard_v001.png` and the three Last Light sheets on the projector.

## Demo tips

- The cone's Adjust Last Operation panel collapses if you click anywhere else: type all four values before touching the viewport.
- **Set Origin › Origin to 3D Cursor** only works if the cursor is at the centre: Shift+C first.
- Ctrl+click in the Outliner extends the selection (Cmd+click on macOS). The *last* one clicked is active: that's the parent.
- **Camera to View** is in the N sidebar, View tab, View Lock panel. Untick it after framing. Demo ruining a shot once so they remember.
- Binding: select the camera, then click the marker, then Ctrl+B *with the mouse over the Timeline*. The marker then shows the camera's name instead of its own.
- The Timeline is short by default; drag its top edge up so the markers are readable.
- Workbench F12 renders in a second; no need for EEVEE yet.

## Common faults

| Fault | Cause | Fix |
|---|---|---|
| Keeper lands in `ENV` | Append into the active collection | M › Scene Collection |
| Keeper parts fly off when parented | Student used Ctrl+P › Object (Keep Transform) after moving parts, or set the origin after parenting | Undo to before the parent, set the origin first, parent last |
| The coat's origin is still in the middle | Cursor wasn't at the centre | Shift+C, then Origin to 3D Cursor again |
| Ortho render is cropped | Orthographic Scale too small, or camera Z wrong | Scale 2 and Z 0.8 for a 1.6 m character; for their hero: scale = height × 1.25, Z = height ÷ 2 |
| Shot cameras all look at the floor | Rotation X typed as 0 instead of about 85 | Re-type from the table |
| Wrong camera on F12 | Bound marker before the current frame | Check the marker order |
| Storyboard over or under 30 s | Seconds rounded | Work in frames; last shot ends on 720 |

## Questions to ask in role as client

- "What's the very first thing I see, and why would I keep watching?"
- "Which shot is the money shot? Is it the longest?"
- "Show me where the camera moves. Why does it move there?"
- "Your hero turnaround: what height is the character? Where's the scale?"
- "If I gave these sheets to another artist, could they build your model without asking you anything?"

## Formative check (what good looks like by the end)

- Storyboard: 8+ panels, every one captioned (shot, time, size and lens, action), moves marked with arrow and word, total exactly 30 s.
- Three A4 sheets with real sizes: hero front and side lined up with guide lines; prop three views; location plan and elevation.
- Greybox with at least a few cameras; Studio students have all markers bound.
- Log entry 3 dated with images.

## Catch-up route

- Missed the tutorial: open `week03_partE.blend`, play the animatic, then do Part B on their own hero (20 min) and the Core challenge.
- Behind on sheets: hand-drawn sheets with sizes written on are fine for Core; the orthographic render method is Studio.
- Absent: the Last Light storyboard and sheets are the model answer; everything must be ready for the Week 4 Outcome 1 hand-in.

## Looking ahead: the character section (lecturer direction, 2026-12-13)

Weeks 8–9 will follow Grant Abbitt's "Blender Low Poly Character: PS1 Style Modeling for Beginners" (YouTube, uIHuqFLa_X0): reference images → head with Mirror → torso → arms and hands → legs and feet → assembly, from overlapping pieces, then a simple UV and texture. The keeper front and side PNGs made this week (`examples/LastLight_Ref_Keeper_front.png` and `_side.png`, 540 px per metre, the same scale) are the reference images for that. So push students to get a clean, same-scale hero turnaround this week.

## Measured facts (from the build, Blender 5.3.1)

- Keeper blockout: 1.6 m tall, 0.815 m across the arms, 196 tris, 7 parts. Room greybox: 186 tris.
- Lantern: 0.35 m tall, 604 tris (from Week 1).
- 720 frames at 24 fps, 1920 × 1080 (defaults; only End changes).
- Checkpoints: week03_partA 99 KB, partB 99 KB, partC 101 KB, partD 103 KB, partE 103 KB.
