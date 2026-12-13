# Week 01 spec: Studio onboarding (Phase 1, step 1: PLAN)

## Learning outcomes ("By the end you can…")

| # | Outcome | Serves |
|---|---|---|
| 1 | Move around the 3D Viewport and read it from the front, side and top views | O2 groundwork (software familiarisation; spec says candidates need to be shown the software and given time with it) |
| 2 | Build an object at real-world size from primitives by typing exact values | O2 "make models to scale" |
| 3 | Name, group and save work the studio way (`SM_` names, a collection, `type_name_v###.blend`) | Authentication (versioned files); Studio Bible §6 |
| 4 | Put an object's pivot where it should be (origin on the floor) | Studio Bible §1 |
| 5 | Explain what a teaser does beat by beat, and pitch three game ideas | O1 groundwork (treatment Aims/Structure in W2) |
| 6 | Start a production log with a dated screenshot | Authentication |

## Skills

New (Blender; kept to the essential onboarding set, grouped as 4 skill families):
1. **Navigate:** orbit, pan, zoom, numpad views (+ Emulate Numpad / Emulate 3 Button Mouse for laptops).
2. **Make to size:** Add menu, Adjust Last Operation panel (F9), typed units (`8cm`), N sidebar.
3. **Transform:** G/R/S with axis lock and typed values; Shift+D duplicate.
4. **Organise:** F2 rename, Set Origin › Origin to 3D Cursor, Ctrl+P parent, M collection, versioned save.

Reused: none (first week).

## Last Light state

- Start: nothing.
- End: `prop_lantern_v001.blend`, a lantern blockout of 9 objects parented to `SM_lantern_base`, origin on the floor, in collection `PROPS`. Checkpoints `week01_partA/B/C.blend`.

## Student project state

- Start: nothing.
- End: three one-line game ideas, one chosen, a mood board (12+ images), log entry 1. Studio/Stretch: a real-size primitive blockout of one object from their world.

## Run-sheet (240 min)

| Clock | Min | Block |
|---|---|---|
| 0:00 | 20 | Welcome; three teasers; the five beats |
| 0:20 | 90 | Tutorial A (25) + B (50) + C (15) |
| 1:50 | 10 | Break |
| 2:00 | 95 | Challenge |
| 3:35 | 15 | Show-and-tell (fixed prompt) |
| 3:50 | 10 | Production log entry 1 |
| | **240** | Tutorial 37.5% · challenge 39.6% · critique + log 10.4% (rest: intro and break) |

## Risks

- Laptops with no numpad or middle mouse button → Part A covers Emulate Numpad and Emulate 3 Button Mouse.
- macOS function keys: F2 / F9 need <kbd>Fn</kbd> on most Mac keyboards.
- The Adjust Last Operation panel vanishes after any other click → teach the N sidebar as the fallback.
- Typing `8` instead of `8cm` makes an 8 m part → aside plus common problem.
- Setting the origin after parenting: check in the build whether the children stay put.

## Review (Phase 1, step 4), pass 1

| # | Score | Evidence |
|---|---|---|
| R1 | 3 | Every operation built headless in 5.3.1 (`build_week01.py`). Shortcuts from `keymap_lookup.py` (factory left-select keymap). Menu paths checked in the 5.3 UI source (Set Origin, Statistics, Save As, Units). Screenshots captured from the real 5.3 window. Not screenshotted: the Add menu and Adjust Last Operation popups (popups can't be captured by the window screenshot); both are described in text only. |
| R2 | 3 | Part B table gives every value. Checkpoints after A, B and C. Bars use the Shift+D + right-click + sidebar method, which the build mirrors. |
| R3 | 3 | Core: folder, ideas, mood board. Studio/Stretch blockouts use only today's skills (primitives, typed sizes, names, origin, collection, Statistics, Save As). |
| R4 | 3 | `SM_` names, origin on the floor, `PROPS`, `prop_lantern_v001.blend`, triangle awareness (604, aside). Export is not relevant yet. |
| R5 | 3 | "Counts towards" line (O1 groundwork, authentication). Log entry 1 requires a dated screenshot with Statistics showing. |
| R6 | 2 | Run-sheet adds up to 240. Part B (9 parts in 50 min) is fine on paper for a weak student but untested with a class. Watch Part A timing. |
| R7 | 3 | `Key` gives macOS for every shortcut; Windows/Mac tabs for laptop set-up; Fn note; all images have alt text; jargon defined (primitive, blockout, 3D cursor, origin, parent, active object, collection, static mesh). |
| R8 | 3 | Key ideas explain the why: real scale, blockouts, pivots, triangle cost, version numbers. |
| R9 | 3 | Matches the Studio Bible and brief. The About Last Light page and the home hero now use the 5.3 lantern render. |
| R10 | 2 | Core is clearly achievable. Stretch (three objects plus a hero stand-in under budget) stretches, but isn't hard. Acceptable for Week 1. |
| **Total** | **28/30** | **Pass** (no criterion below 2). |
