# Week 04: Greenlight, lecturer notes

## Run-sheet (240 min)

| Clock | Min | Activity | Lecturer is doing |
|---|---|---|---|
| 0:00 | 10 | Warm-up: 80 cm treasure chest | Timer on. While they model, set out the printed sign-off forms (one per student). |
| 0:10 | 20 | Key ideas | Show the Last Light plan. Put the crunch table on screen: "It fits in total. Does it fit every week?" Then Must / Should / Could with one student's idea as the example. |
| 0:30 | 10 | Tutorial Part A | Walk the folder tree. Anyone without folders downloads the zip. |
| 0:40 | 20 | Tutorial Part B | Demo the output path slowly and say what `//` and `../` mean. Show Batch Rename once; it's a dialog that closes if you click away. |
| 1:00 | 10 | Tutorial Part C | Read three rows of the Last Light plan aloud: task, done when, hours. Ask "how would you check that row?" |
| 1:10 | 45 | Challenge | Desk crits on plans: total matches the calculator? Any row too big? Publish the pitch order on the board. |
| 1:55 | 10 | Break | |
| 2:05 | 100 | Greenlight pitches | 3 min pitch + 2 min questions and sign-off each. Keep a strict timer. Fill in the form *during* the questions. |
| 3:45 | 10 | Hand-in | Everyone uploads `Surname_O1` to MyLearning before leaving. Photograph signed forms. |
| 3:55 | 5 | Production log | Entry 4: plan, changes, crunch weeks. |

## Before the session

- Print `templates/DE2N35_Greenlight_Signoff.docx`, one per student, plus spares.
- Open `week04_partB.blend` and the Last Light plan on the lecturer PC.
- Check the MyLearning hand-in area is open and named Outcome 1.
- The three Word files were built with python-docx and checked for structure, not opened in Word on the build machine: open each once.
- More than 20 students? 100 minutes won't fit. Split the pitches across two rooms or start them during the challenge.

## Demo tips

- Type the output path; don't use the folder button, which may write an absolute path. If the file was never saved, `//` has nothing to be relative to: save first.
- On Windows the path displays as `//..\05_Renders\frames\LL_`. That's Blender converting the slashes. Both work.
- Batch Rename: Edit › Batch Rename… (Ctrl+F2). Type Objects, Selected, Operation Find/Replace. It is case-sensitive by default.
- Save Incremental is greyed out until the file has a name.

## Common faults

| Fault | Cause | Fix |
|---|---|---|
| Plan hours don't match the calculator | Guessed again | Copy row by row from the calculator |
| Rows like "modelling" or "animation" | Task too big | One asset or shot per row |
| "Done when: finished" | Not checkable | Ask: "what would I look at to check it?" |
| Storyboard says 10 shots, treatment says 8 | Old version filed | File the latest; version numbers |
| Absolute output path | Used the folder picker | Retype with `//` |
| Plan stops at Week 17 | Old template | Weeks 5–18 |

## Questions to ask in role as client

- "Which week is your crunch, and what's your plan for it?"
- "If you were two weeks behind in Week 12, what would you cut?"
- "How will I know your hero is finished in Week 9? Show me the 'done when'."
- "Your budget is £___. Where does that number come from?"
- "What's the one shot this teaser can't lose?"
- Then make it smaller: one fewer shot, one simpler prop, or a second character turned into a prop. Write it on the form.

## Formative check / gate (what good looks like)

- Treatment: seven headings, budget matches the calculator.
- Storyboard: 8+ panels, exactly 30 s, captioned, moves marked.
- Three A4 sheets with real sizes.
- Plan: Weeks 5–18, every row with a task, a checkable "done when" and hours; total equals the calculator; gates marked.
- Signed form photographed; log entries 1–4 dated with images.

## Marking and "Not yet"

- Mark against [assessment/outcome-1](../../src/content/docs/assessment/outcome-1.mdx): all four evidence items must be present and clear. Artistic quality is not assessed for Outcome 1.
- "Not yet": write the specific fixes and a resubmission date on the form. The page suggests the end of Week 5; **confirm this policy** (it was proposed during the build, not set by you).
- Week 18 is the final remediation slot.

## Catch-up route

- Absent: they pitch in Week 5 during the challenge (5 min) and hand in by the end of Week 5.
- No plan yet: the template plus the Last Light example takes about 40 minutes.
- No master scene: open `week04_partB.blend` to see the target, then do Part B on their own storyboard file (15 min).

## Measured facts (from the build, Blender 5.3.1)

- Master scene: 31 objects, 5 collections, 7 `GREY_` pieces, EEVEE, frames 1–720, output `//../05_Renders/frames/LL_` PNG.
- Last Light plan: 37.5 h of 38.0 h plannable. Weeks 5–12: 18.0 h of 26.0 available. Weeks 13–17: 19.5 h of 16.25 available (3.25 h short).
- Checkpoint week04_partB: 103 KB.
