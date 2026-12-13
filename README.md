# DE2N 35 · 3D Modelling and Animation

Learner site for the SQA HN unit **DE2N 35 3D Modelling and Animation** at Ayrshire College. It's built with [Astro Starlight](https://starlight.astro.build) and published on GitHub Pages:

**https://ayrshirecollege.github.io/DE2N35-3D-Modelling-and-Animation/**

This site holds teaching content only. Hand-ins, learner data and grades stay in MyLearning.

## Working locally

```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # outputs to dist/
```

## Where things live

| Path | What |
| --- | --- |
| `src/content/docs/` | Pages (`.mdx`). The folder structure sets the URLs. |
| `src/content/docs/phase-1/week-0N.mdx` | Weekly sessions: tutorial plus challenge |
| `src/assets/screens/` | Screenshots and renders. Astro converts them to WebP automatically. |
| `src/components/` | `WeekHeader`, `Figure`, `Gates` (course timeline), `SiteTitle`, `Key` (Windows + macOS shortcut), `Tier` (Core / Studio / Stretch), `Checkpoint` (catch-up `.blend` download) |
| `src/styles/theme.css` | Ayrshire College palette, Nunito Sans, and component styles |
| `astro.config.mjs` | Sidebar order and site settings |
| `public/checkpoints/` | Catch-up `.blend` files, written by the build scripts |
| `tools/blender/` | Headless Blender 5.3 build scripts for the *Last Light* example (see its README) |
| `examples/last-light/` | The checkpoint chain and `stats.json` of measured numbers |
| `docs-internal/` | Not published: SQA spec, audit, ledger, lecturer notes, page templates |
| `CLAUDE.md` | The course builder brief and the approved Phase 0 decisions |

## Adding or reworking a week

1. Build the *Last Light* example first with `tools/blender/build_weekNN.py`.
2. Start from `docs-internal/templates/week-template.mdx`.
3. Add the page to the sidebar in `astro.config.mjs`.
4. Put any screenshots in `src/assets/screens/` and use them with `<Figure src={...} alt="..." />`. Always write alt text.
5. `npm run build && npm run check`: zero build errors, no broken links, alt text on every image.

Labels for sections: `<span class="label label-tut">`, `label-chal` and `label-gate`.

## Deploying

Every push to `main` builds and deploys the site through `.github/workflows/deploy.yml`. In the repo, **Settings › Pages › Source** must be set to **GitHub Actions**.

## Accessibility

The site is built to WCAG 2.2 AA: every image has alt text, the colour pairs meet contrast requirements, and the site is keyboard-navigable (Starlight default). Keep it that way when adding content.
