# Week 01: Studio onboarding, lecturer notes

## Run-sheet (240 min)

| Clock | Min | Activity | Lecturer is doing |
|---|---|---|---|
| 0:00 | 20 | Welcome; three teasers; label the five beats | Play 3 teasers (pick short announcement teasers from different genres). Pause after each; class calls out the beats. Introduce yourself in role: "I'm your creative director and your client." |
| 0:20 | 25 | Tutorial Part A | Demo slowly. Stop after step 2 to check everyone has an empty grid. Spend real time on laptop users (Emulate Numpad / 3 Button Mouse). |
| 0:45 | 50 | Tutorial Part B | Type the base live from the table, narrating "8cm, not 8". Do the first bar and one Shift+D copy, then let students finish. Circulate. |
| 1:35 | 15 | Tutorial Part C | Demo origin-to-cursor and parenting; show the Statistics count (604). |
| 1:50 | 10 | Break | |
| 2:00 | 95 | Challenge | Desk crits on ideas. Push for one hero, one object, one place. |
| 3:35 | 15 | Show-and-tell | Enforce the I like / I wonder / What if prompt. |
| 3:50 | 10 | Production log | Check every student has a dated entry before they leave. |

## Before the session

- Lab machines on Blender 5.3 with factory settings. On a fresh profile, students first see the first-launch preferences window: tell them to click **Save New Preferences**.
- Have `week01_partA/B/C.blend` open in another window for anyone who falls behind.
- Three teasers queued, with sound checked.
- Check where PureRef is installed; a single slide works as a fallback.

## Demo tips

- Say where the mouse is before every shortcut: "hover over the viewport, then Shift+A".
- The Adjust Last Operation panel is the biggest stumbling block. Show it collapsed, then open it. Show F9. Then deliberately click away to show it vanish, and fix the part in the N sidebar.
- When duplicating bars, the right-click after Shift+D is what keeps the copy in place. Show it twice.
- Parenting: name "active object" out loud and point at the brighter outline.

## Common faults

| Symptom | Cause | Fix |
|---|---|---|
| 8 m lantern | Typed `8`, not `8cm` | Retype with units |
| Parts appear at a strange spot | 3D cursor moved (Shift+right-click moves it, as does left-click with the Cursor tool) | Shift+C; retype the location |
| Children don't follow the base | Base not selected last | Alt+P › Clear Parent, redo |
| Origin not on the floor | Cursor not centred when setting the origin | Shift+C, set origin again |
| Triangle count isn't 604 | Wrong segment counts (often the knob or torus left at their defaults) | Compare per part: base 60, glass 60, bar 28 each, roof 60, knob 120, handle 192 |
| Mac users stuck on F2/F9 | Media keys | Fn + F-key |

All measured numbers come from `examples/last-light/stats.json` (built in Blender 5.3.1).

## In role as client

- "Who's the hero, and why would I care about them in five seconds?"
- "What's the one object the whole teaser is about?"
- "Can you show me this in one location? What would we cut?"
- "Which of your three ideas could you finish in 17 weeks?"

## Formative check: what to look for

- **Core:** project folder exists with the six folders; three ideas each name a hero, object and location; mood board has 12+ images in five groups, AI images labelled.
- **Studio:** palette chosen; notes under each group; hero-prop blockout at real size with SM_ names, origin on the floor and a `_v001` file.
- **Stretch:** three objects plus a hero-height stand-in, each under 500 triangles, with a scale note.
- **Authentication:** log entry 1 is dated and includes the lantern screenshot with Statistics showing. That screenshot, and the `_v001` file, start the evidence trail.

## Catch-up route

A student who missed the session opens `week01_partC.blend` (the finished lantern), saves it as `LastLight/03_Blender/prop_lantern_v001.blend`, and completes the challenge Core tier at home. They must still make their own log entry and mood board.
