# PS1 visual direction: approved standards

**Decision (lecturer, 2026-12-13):** "PS1 should be our aimed visual direction throughout, once we get past the blockout phase. Don't directly copy the Grant Abbitt video but linking to it is fine for further study."

So: Weeks 1–5 (blockout, greybox, pre-production) stay as they are. From Week 6 (hero prop) onward every finished asset, and the final teaser, aims for a PS1-era look: low triangle counts, small pixel-sharp textures, simple surfaces.

**Status: approved by the lecturer, 2026-12-13.** The standards below replace the Phase 0 texture and budget decisions. Items marked "to be tested" or "to be confirmed" still need a build to prove them.

## 1. Triangle budgets (replaces Studio Bible §2)

| Asset | Aim for | Never over | Was |
| --- | --- | --- | --- |
| Hero character | 800–2,000 | 3,000 | 4,000–6,000 / 10,000 |
| Hero prop | 300–800 | 1,000 | up to 2,000 |
| Small prop | up to 150 | 300 | up to 500 |
| Kit piece | up to 50 | 150 | up to 300 |

The Last Light lantern blockout is 604 triangles, inside the hero-prop budget. The Week 8 build will measure the real keeper count; the character numbers get confirmed (or adjusted) then, and recorded.

## 2. Textures (replaces Studio Bible §5 sizes)

- Palette atlas for props and kit: **128 × 128** (`T_palette_128.png`), was 512².
- Character: one painted texture, **256 × 256** (`T_keeper_basecolor_256.png`), was 512².
- A hero prop may have its own painted 128² if the palette can't carry its detail.
- Every Image Texture node set to **Interpolation › Closest** (checked in 5.3.1: Linear, Closest, Cubic, Smart), so pixels stay sharp instead of blurring.
- Materials: **Base Color only**, Roughness a single high value, optional Emission (the lantern). No normal or roughness maps.
- The same texel density across assets still applies; it is just lower.

## 3. Modelling

- Characters built from **overlapping pieces** (the PS1 method) rather than one welded mesh; joints hidden by overlap.
- The topology rules still apply to each piece: no non-manifold geometry, loose verts or flipped normals.
- Faces read as flat planes; smoothing only where it is meant (Shade Auto Smooth, as now).

## 4. Lighting and render

- EEVEE, as now. The brief's delivery (1920 × 1080, 720 frames, H.264 + PNG) does not change.
- Stretch option, to be tested in the Week 16–17 build: render small (for example 480 × 270) and scale up 4× with no smoothing, for chunky PS1 pixels. Not promised until the build proves it.

## 5. Engine export (Unity 6)

- Texture import: Filter Mode **Point (no filter)**, so Unity doesn't blur the pixels either. To be confirmed during the Week 12 export test.

## 6. Teaching

- Weeks 8–9 follow the PS1 character method, rebuilt on the Last Light keeper. Grant Abbitt's "Blender Low Poly Character: PS1 Style Modeling for Beginners" (youtube.com/watch?v=uIHuqFLa_X0) is linked for further study and credited. Nothing is copied from it, including its paid reference image.
- Week 9's joint edge-loop lesson becomes tidy-up, checks and export; deformation moves to Week 14 rigging (overlapping pieces are weighted per part).
- Weeks 1–5 get one line saying where the look is heading, so students design with it in mind.
- Every week names where the skill carries over beyond animation.

## Affected pages when approved

Studio Bible (§2, §5, naming examples), CLAUDE.md Phase 0 table, ledger, Weeks 6–18 as each is rebuilt, Scope Calculator estimates (lower complexity hours may follow from the build).
