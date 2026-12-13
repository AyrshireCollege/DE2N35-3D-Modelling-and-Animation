# Week 02: The pitch, lecturer notes

## Run-sheet (240 min)

| Clock | Min | Activity | Lecturer is doing |
|---|---|---|---|
| 0:00 | 10 | Warm-up: 60 cm crate from primitives | Set a timer. It checks Week 1 skills: typed Dimensions, names, versioned save. Note who struggles; sit near them for Part B. |
| 0:10 | 10 | Stand-up | Each student: "My game is ___, the hero is ___, the teaser shows ___." Write the heroes on the board. |
| 0:20 | 25 | Key ideas | Treatment: read the Last Light example aloud, one heading at a time. Scope: open the Scope Calculator on the projector, show the 10-shot draft going OVER (set shot counts 4 / 5 / 1), then cut to 3 / 4 / 1 and watch it turn to FITS. Shape language: draw a circle, square and triangle; ask the class which is the villain. |
| 0:45 | 10 | Tutorial Part A | Demo Append slowly: the Collection folder is where students get lost. |
| 0:55 | 20 | Tutorial Part B | Build `A_body` and `A_head` live, then let students finish keeper A. Demo the lantern copy step once in full: Select Objects, Shift+D, right-click, M, then click only the base. |
| 1:15 | 25 | Tutorial Part C | Students build B and C from the tables. Circulate. Anyone more than one keeper behind opens checkpoint B or C and moves on to Part D. |
| 1:40 | 20 | Tutorial Part D | Demo the shading settings, Render Viewport Preview and Local View. Run the vote with the class. |
| 2:00 | 10 | Break | |
| 2:10 | 85 | Challenge | First 40 min: treatment and Scope Calculator (desk crits on scope). Last 45 min: hero silhouettes. |
| 3:35 | 15 | Show-and-tell | Silhouette line-up with the three fixed questions. The designer listens only. |
| 3:50 | 10 | Production log | Check every entry has a date, the silhouettes, the vote, and the Scope verdict. |

## Before the session

- Open `week02_partA/B/C.blend` in another window for catch-up.
- Have `templates/DE2N35_Scope_Calculator.xlsx` and `templates/LastLight_Treatment_v002.docx` open on the lecturer PC.
- Check the lab has Excel or browser access to Google Sheets (the workbook uses only INDEX, MATCH, IF, ROUND, SUM and TEXT, so either works). The formulas were checked with a Python formula engine, not in Excel itself: open it once in the lab before the session.
- **Decide the class day rate.** The page and workbook use £150 as a teaching figure. If you want a different rate, change cell B37 on both calculator sheets (and the generator, `tools/templates/make_scope_calculator.py`) and the two lines on the Week 2 page.

## Demo tips

- Append: File › Append…, double-click the .blend, then the **Collection** folder, then **PROPS**. Say "a .blend is like a zip file of folders" while you do it.
- Click the collection in the Outliner before adding parts. Show what happens if you don't (the part lands in the last collection), then fix it with M.
- Lantern copies: the moment the whole lantern follows its base is a good callback to Week 1 parenting. Ask "why did all nine parts move?"
- In the 5.3 Viewport Shading popover the black option is **Color › Custom** and the white background is **Background › Custom**. Both say "Custom", which confuses students: point at each one.
- Render Viewport Preview saves a **light grey** background (the World colour), not the white viewport background. Say it before students notice and think they've done it wrong.
- Local View: `/` on the main keyboard works too, so laptop users don't need the numpad for it.

## Common faults

| Fault | Cause | Fix |
|---|---|---|
| Append shows no PROPS | Student opened the Object folder, or appended from an unsaved/old file | Go back up one level, open Collection. If PROPS isn't there, append from `week01_partC.blend` |
| Lantern copy stays at the centre | They typed the location on a bar or the glass | Type it on `SM_lantern_base.00N` |
| Parts at the wrong height | Typed Location before Dimensions and then scaled with S | Re-type Dimensions in the sidebar; never mix S with typed Dimensions on these parts |
| Cone arm points the wrong way | Rotation typed on X instead of Y, or +60 instead of −60 | Rotation Y `-60` |
| Silhouette still shaded | Lighting not Flat | Viewport Shading › Lighting › Flat |
| Scope verdict OVER and student wants to keep everything | Normal | As the client: "What's the one shot you'd fight for? Keep that. Cut the camera-only shots first." |
| Treatment budget doesn't match the calculator | Typed by hand | Copy the total from cell E43 |

## Questions to ask in role as client

- "In one sentence, what will I feel at the end of your 30 seconds?"
- "Which shot is the one I'll remember? Is it in your structure?"
- "Your calculator says FITS by 0.5 hours. What happens if you're ill for a week?"
- "Show me your hero as a black shape. Without the colours, who is this?"
- "What does your hero hold or wear that only they would?"

## Formative check (what good looks like by the end)

- Treatment: all seven headings, Structure has five timed beats, Budget matches the calculator. Clarity over polish.
- Scope Calculator: *My project* sheet complete, verdict FITS, and the log says what was cut.
- Silhouettes: three designs at real height beside a stick; a clear winner with reasons.
- Log entry 2 dated, with the images.

## Catch-up route

- Missed the tutorial: open `week02_partC.blend`, do Part D only (20 min), then the Core challenge.
- Behind on the treatment: the template's grey prompts are enough to complete it at home; it must be ready for Week 3 peer review.
- Absent: the Scope Calculator worked example sheet shows every step; ask them to fill in *My project* and email the verdict before Week 3.

## Measured facts (from the build, Blender 5.3.1)

- All three keepers 1.6 m tall. Keeper A 6,720 tris without the lantern (seven default UV spheres); keeper B 84; keeper C 310; the lantern 604.
- Checkpoints: week02_partA 97 KB, partB 132 KB, partC 142 KB.
