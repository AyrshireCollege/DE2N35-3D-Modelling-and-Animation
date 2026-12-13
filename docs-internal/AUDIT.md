# Phase 0 audit: DE2N 35 site

Date: 2026-12-13 · Auditor: course builder (Claude) · Scope: whole repo at `9a13244` (main)

Sources read: `docs-internal/spec/DE2N35_SQA_spec_v02.pdf` (SQA v02, April 2007), `CLAUDE.md`, `astro.config.mjs`, every page under `src/content/docs/`, the four components, `README.md`, the deploy workflow.

Checks run:

- `npm run build`: **passes**, 22 pages, 0 errors.
- Alt text: every `<Figure>` and `<Image>` has an `alt`. Six images in `src/assets/screens/` are unused (`board_03/04/05/09/10.jpg`, `h3_camera_to_view.jpg`).
- Blender 5.3.1 (build 2026-12-08) is installed at `C:\Program Files\Blender Foundation\Blender 5.3\`. A headless probe (`--factory-startup`) confirmed the operator labels listed in §4.

---

## 1. What exists

| Area | Pages | State |
|---|---|---|
| Start here | Welcome (splash), The brief, How the unit runs, Course map, Studio rules | Complete, well written |
| Phase 1 | Weeks 1–4 | Complete pages with screenshots |
| Phase 2 | Weeks 5–12 | Complete pages with screenshots |
| Phase 3–4 | Weeks 13–18 | **Missing.** Listed on the course map only |
| Assessment | One page, `assessment/gates` | Checklists for Weeks 4, 12 and 17 |
| Toolkit | Blender keys, Files and folders, About Last Light | Complete |
| Components | `WeekHeader`, `Figure`, `Gates` (timeline), `SiteTitle` | Good. No tier badge, checkpoint or OS-tabs component |
| Build pipeline | none | **No `tools/blender/` scripts, no `examples/last-light/` files, no checkpoint `.blend` downloads.** No screenshot or number on the site can be reproduced from the repo. |
| Lecturer notes | none | **Missing** |

The writing is strong. The voice is plain, friendly and consistent, jargon is mostly explained, the *why* comes before the *how*, and every week ends with a production log entry. The weak points are structural: no tiers, no checkpoints, no macOS keys, no common-problems sections, no export or clean-up workflow, and nothing that proves the steps work in Blender 5.3.

---

## 2. Rubric scores for existing weeks (0–3)

R1 Blender-accurate · R2 reproducible · R3 challenge moves project, no forward refs · R4 Studio Bible · R5 SQA + authentication · R6 fits the time · R7 accessible, both OSes · R8 craft taught · R9 consistent · R10 tiered.
Pass mark: no criterion below 2 **and** a total of 26 or more.

| Wk | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 | R9 | R10 | Total | Pass? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 3 | 1 | 2 | 2 | 1 | 2 | 2 | 1 | 17 | ✗ |
| 2 | 1 | 2 | 3 | 2 | 3 | 2 | 1 | 3 | 2 | 0 | 19 | ✗ |
| 3 | 2 | 2 | 3 | 2 | 3 | 1 | 1 | 3 | 2 | 0 | 19 | ✗ |
| 4 | 2 | 2 | 3 | 2 | 3 | 2 | 1 | 2 | 2 | 0 | 19 | ✗ |
| 5 | 1 | 2 | 3 | 2 | 2 | 2 | 1 | 3 | 2 | 0 | 18 | ✗ |
| 6 | 1 | 1 | 2 | 1 | 2 | 1 | 1 | 2 | 2 | 0 | 13 | ✗ |
| 7 | 1 | 2 | 3 | 2 | 2 | 1 | 1 | 3 | 2 | 0 | 17 | ✗ |
| 8 | 1 | 2 | 3 | 1 | 2 | 2 | 1 | 2 | 2 | 0 | 16 | ✗ |
| 9 | 1 | 2 | 3 | 1 | 2 | 2 | 1 | 3 | 2 | 0 | 17 | ✗ |
| 10 | 1 | 2 | 3 | 2 | 2 | 1 | 1 | 3 | 2 | 0 | 17 | ✗ |
| 11 | 1 | 1 | 2 | 1 | 2 | 1 | 1 | 3 | 1 | 0 | 13 | ✗ |
| 12 | 1 | 2 | 3 | 1 | 2 | 2 | 1 | 2 | 2 | 0 | 16 | ✗ |

No week passes. The same four things pull every week down, and fixing them would lift most weeks by 8–10 points:

- **R10 = 0.** There are no Core / Studio / Stretch tiers anywhere. Only Week 1 has a "Finished early?" step.
- **R7 = 1.** Shortcuts are Windows-only. macOS users get no <kbd>Cmd</kbd> / <kbd>Option</kbd> equivalents and no laptop alternatives except "Emulate Numpad".
- **R1 = 1.** Screenshots were taken in 5.1, the text says 5.2 LTS, and the brief says 5.3. One menu path looks wrong (see §4). No build script backs any claimed number, such as "1,840 triangles" (Week 6) or "7,960 triangles" (Week 12).
- **R4 = 1–2.** Apply transforms, the clean-up checklist and the engine export check are never taught.

### Week-specific findings

| Wk | Findings |
|---|---|
| 1 | Clear, table-driven and reproducible. Object names (`lantern_base`) don't follow the `SM_` convention. The run-sheet gives the challenge only 55 min (23%). There is no `.blend` checkpoint. The "install Blender 5.2 LTS" line is out of date. |
| 2 | Good treatment exemplar table and shape-language teaching. It refers to "the template", but no treatment template exists on the site. Budget: "use the day rate agreed in class", with no worked costing (the spec asks for paperwork that reflects the budget). There is no Scope Calculator. **R1:** "View › Render Viewport Preview": in 5.3 the operator is *Viewport Render*, so the menu item is very likely **View › Viewport Render Image**. |
| 3 | Strong camera-language teaching. The tutorial (greybox room, 10 cameras, markers, Workbench renders) is too much for 75 min for a weak student (**R6 = 1**). Reference sheets are self-study with no exemplar prop or environment sheets (only the keeper sheets in `public/ref/`). |
| 4 | Good pitch structure and MoSCoW scope talk. It refers to a production-plan "template" that doesn't exist. The tutorial is only 45 min. The run-sheet is dominated by pitches, which is right for a gate week but should say so. |
| 5 | Excellent window and table tutorials, with real craft (no booleans). It needs a checkpoint and macOS keys. |
| 6 | The budget table says "for a teaser that stays in Blender", which contradicts the engine-ready export standard. Part A ("delete it and re-add it") is a hidden step. `lantern_flame`, the candle and the cap ring (used in Week 11) are never modelled. Five parts in 90 min is too dense. There is no apply-modifiers / apply-transforms / export step at the first finished asset. |
| 7 | Good modular-kit theory. Six tutorial parts in 90 min is too much (**R6 = 1**). It teaches `Alt+D` linked duplicates but not **collection instances** (the reference sequence lists them). |
| 8 | Uses **Subdivision Surface** for the character. That conflicts with low-poly game production: the triangle count and the exported mesh both depend on the subdivision level, and nobody says to apply it. |
| 9 | Good edge-flow rules. There is no clean-up pass (Merge by Distance, Recalculate Normals, Select Non-Manifold). The budget is checked "with Subdivision at level 1", which is ambiguous. |
| 10 | Teaches per-asset unique UVs, Average Islands Scale and Pack. That is sound, but it doesn't commit to a texture approach (see §3). Four parts in 90 min. |
| 11 | Full PBR (Metallic, Normal), **procedural wood** (does not export to UE5 or Unity without baking) and texture painting. That conflicts with the recommended palette-atlas approach. Lighting appears here although the reference sequence puts it in Week 16. It refers to objects never built (flame, candle). **R2 = 1, R9 = 1.** |
| 12 | Good review pack (turntable, wireframe, ortho reference comparison), and it maps well to O2. It **teaches keyframes, the Graph Editor and interpolation**, which the reference sequence puts in Week 13. There is no export test. Turntables for four or more assets in 60 min of challenge time, before a review slot, is tight. |

### Non-week pages

| Page | Score / notes |
|---|---|
| Welcome | Good. The cards say "Three or more props"; the brief says "3 props". Consistent enough. |
| The brief | Good, and it matches the CLAUDE.md fixed facts. It doesn't mention triangle budgets or engine export. |
| How the unit runs | **Inconsistent:** a "1.5 h tutorial + 2 h challenge" shape doesn't match the week run-sheets (about 85 min of challenge) or the 40/45/15 split. Says "Blender 5.2 LTS". |
| Course map | Good. Weeks 13–18 are placeholders. |
| Studio rules | Good on academic integrity, AI and stock assets. This is **not** the Studio Bible (production standards), which is missing. |
| Assessment / gates | Checklists match the SQA evidence for O1 and O2. Missing: an explicit mapping to each SQA evidence item, "pace and timing" for O3, how authentication is checked, the remediation route, and the hand-in format (file types and naming). One page for all three gates is too thin. |
| Blender keys | Windows only. Says "5.2 LTS". No macOS column. |
| Files and folders | Good. Naming matches `type_name_v###`, but there are no object, material or texture prefix rules. |
| About Last Light | Good progress gallery. Its chain will need updating as checkpoints are rebuilt. |

---

## 3. Gaps against the SQA evidence requirements

| SQA item | Taught | Practised | Assessed | Gap |
|---|---|---|---|---|
| O1 A4 treatment (7 fields) | W2 ✓ | W2 challenge ✓ | W4 ✓ | No downloadable template. No full Last Light exemplar treatment (the spec asks for exemplars). No worked budget. |
| O1 Storyboard ≥ 8 frames, client standard | W3 ✓ | W3 ✓ | W4 ✓ | "Client-presentation standard" is never defined as success criteria. |
| O1 ≥ 3 A4 reference drawings | W3 (self-study) | W3 ✓ | W4 ✓ | Only keeper exemplars exist. No prop or environment exemplar sheets. |
| O1 A4 week-by-week plan | W4 ✓ | W4 ✓ | W4 ✓ | Template referenced but missing. No Last Light exemplar plan. |
| O1 Paperwork reflects budget | ✗ | ✗ | ✗ | **Not taught.** Needs a worked costing and a Scope Calculator. |
| O2 ≥ 4 finished models, to scale, surfaced | W5–11 ✓ | ✓ | W12 ✓ | "Finished" isn't defined (no Studio Bible). |
| O3 Assemble models per storyboard | ✗ | ✗ | ✗ | **Weeks 13–17 missing.** |
| O3 Move models **and** camera | ✗ (W3 static cameras only) | ✗ | gates page ✓ | **Missing.** |
| O3 30 s, pace and timing | ✗ | ✗ | partial | "Pace and timing" isn't in the checklist. |
| O3 Appropriate format | ✗ | ✗ | gates page ✓ | **Missing.** |
| Authentication | logs weekly ✓, versioning ✓ | ✓ | partial | No production-log template. Not stated how the assessor checks logs and versions, or what happens if evidence is thin. |
| Remediation | ✗ | — | ✗ | **No remediation route or Week 18 page.** |

---

## 4. Inconsistencies

1. **Blender version.** The screenshots say 5.1 (W1, W5 asides), the text says 5.2 LTS (keys, how-it-works, W1, W2), and the brief says 5.3. 5.3.1 is installed here. Every screenshot will need re-capturing in 5.3, which matters because the 5.3 Principled BSDF has new inputs (`Weight`, `Thin Wall`), so the W11 node screenshots are out of date.
2. **Texture approach.** W10–11 teach unique UVs, full PBR, procedural nodes and painting. CLAUDE.md recommends a palette atlas plus a small character texture, with Base Color / Roughness / Emission only. Procedural materials don't survive FBX or glTF export.
3. **Budgets.** The numbers match everywhere (2k / 500 / 300 / 10k), but W6 says they're "for a teaser that stays in Blender", and the character is counted with Subdivision on. The measured keeper is 7,960 tris (unverified screenshot claim).
4. **Naming.** The site uses collection-style prefixes on objects (`PROP_`, `KIT_`, `ENV_`, `GREY_`) and bare object names (`lantern_base`). CLAUDE.md wants `SM_` / `SK_` for objects and `M_` / `T_` for materials and textures. `M_` and `T_` are already used in W11.
5. **Session shape.** How-it-works (1.5 h + 2 h), the week run-sheets (about 90 + 85 min plus warm-up and stand-up) and CLAUDE.md (40 / 45 / 15) all disagree.
6. **Sequence drift.** Lighting is in W11 (reference: W16). Keyframes and the Graph Editor are in W12 (reference: W13). Collection instances (reference: W7) aren't taught.
7. **Last Light continuity.** W11 lights `lantern_flame` and a candle that no tutorial builds. W1 and W6 lantern object names will change under the `SM_` rule.
8. **Menu path (R1).** "View › Render Viewport Preview" (W2, W12): the 5.3 operator label is *Viewport Render*. Check in the GUI and fix it.
9. Verified in 5.3.1: Bind Camera to Markers, Bridge Edge Loops, Shade Auto Smooth, Absolute Increment Snap, Unwrap (Angle Based / Conformal / Minimum Stretch), Average Islands Scale, Pack Islands, Smart UV Project, Material Render Method (Dithered / Blended), Transmission Weight, Merge by Distance, Recalculate Normals, Select Non-Manifold, Apply Object Transform, Export FBX, Export glTF 2.0. The default view transform is AgX. Keyboard shortcuts can't be read headless and will be checked against the 5.3 keymap source in Phase 1.

---

## 5. Missing pages and assets

- Weeks 13–18 (student pages).
- Assessment: one page each for O1 (Wk 4), O2 (Wk 12) and O3 (Wk 17), each mapped item by item to the SQA evidence, plus authentication and remediation. Keep `gates` as the overview.
- Toolkit: **Studio Bible**, **Scope Calculator**, treatment template plus Last Light exemplar, production-plan template plus exemplar, production-log template, greenlight sign-off form, clean-up checklist, engine export check (UE5 and Unity 6), macOS / Windows keys.
- Lecturer notes for all 18 weeks.
- `tools/blender/build_weekNN.py`, `examples/last-light/weekNN_partX.blend` checkpoints and a public download location for them.
- Components: a tier badge (or Starlight `Badge`), a `Checkpoint` download card, and an OS `Tabs` pattern for keys.

---

## 6. Change plan (priority order)

**P0 — your decisions (below).** Nothing changes on published pages until they're answered.

1. **Foundations (one PR).** Add the `tools/blender/` scaffold and `examples/last-light/`, a checkpoint download path, the `Checkpoint` and `Keys` (Win/macOS) components, the house MDX template, the lecturer-notes location, and a version-string fix site-wide.
2. **Standards and templates (one PR).** Studio Bible, Scope Calculator, treatment / plan / log templates with Last Light exemplars, clean-up checklist, export-check page.
3. **Assessment (one PR).** O1, O2 and O3 gate pages mapped to SQA, plus authentication, hand-in format and remediation route. Add "pace and timing" to O3.
4. **Weeks 1–12 rework, one Phase 1 loop each.** Rebuild Last Light from scratch with scripts in 5.3, re-capture screenshots, and add tiers, Common problems, checkpoints and lecturer notes. Specific changes:
   - W1: `SM_` naming; rebalance the run-sheet.
   - W2: Scope Calculator, worked budget, template downloads; fix the menu path.
   - W3: split the tutorial so the greybox room comes as a checkpoint and the time goes on cameras and boards; add exemplar prop and environment sheets.
   - W4: plan template plus exemplar.
   - W6: model the flame and candle; apply transforms; first FBX / glTF export check; remove "stays in Blender".
   - W7: collection instances; trim to fit 90 min.
   - W8–9: low-poly character without a live Subdivision Surface (or with it applied at level 1); clean-up checklist; budget measured on the final mesh.
   - W10–11: commit to the chosen texture approach; procedural only as a baked or Stretch option; move the lighting part to W16 or reduce it to a 10-min look-dev light.
   - W12: export test for every asset; supply a prebuilt turntable rig so keyframes are first *taught* in W13 (or keep it and record W12 as the introduction in the ledger).
5. **Weeks 13–18: new, one loop each.**
6. **Phase 2: whole-course review.**

### Audit note: is 10k triangles "low-poly"?

For a stylised character that's seen at teaser distances, 10k is generous. Comparable stylised indie heroes sit at 3–8k. A low budget is what teaches students to spend triangles on silhouette and joints, so a **target of 4–6k with 10k as a hard ceiling** is the better standard. The keeper should be rebuilt to hit about 5k without live subdivision, as the worked example.

---

## 7. Phase 0 questions for the lecturer

**Answered 2026-12-13: all six recommended options approved.** The decisions are recorded in `CLAUDE.md` under "Phase 0 decisions". The lecturer's stated priority is that students learn high-quality techniques and make assets they're proud to show off.

1. **Texture approach.** Option A: shared palette / gradient atlas (512²) for props and kit, plus one small painted character texture, using Base Color / Roughness / Emission (recommended). Option B: keep the current full PBR plus procedural approach.
2. **Character budget.** Option A: target 4–6k with a 10k ceiling, and the character built without live Subdivision Surface (recommended). Option B: keep 10k as the target.
3. **Existing Weeks 1–12.** Option A: rework them in place through the Phase 1 loop, keeping the writing and structure and rebuilding the Last Light example and screenshots in 5.3 (recommended). Option B: keep them as they are and only add the missing sections.
4. **Lecturer notes.** Option A: `docs-internal/lecturer/weekNN.md` in the repo, not published (recommended, because notes contain client-role questions and marking cues that shouldn't be public). Option B: unlisted pages on the site.
5. **Engine for export checks.** UE5, Unity 6 or both? The fixed facts list both. One engine is recommended for the class standard (Unity 6, because its FBX import is quicker in a lab), with the other as a Stretch task.
6. **Blender version.** The site currently says "5.2 LTS". Confirm that everything moves to **5.3** (lab and home installs) and that the "LTS" wording goes.
