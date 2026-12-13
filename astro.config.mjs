// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// SITE and BASE are set by the GitHub Pages workflow from the repository name,
// so the site works whatever the repo is called. Locally both fall back to root.
const site = process.env.SITE || 'http://localhost:4321';
const base = process.env.BASE || '/';

export default defineConfig({
	site,
	base,
	integrations: [
		starlight({
			title: '3D Modelling & Animation',
			description:
				'HNC unit DE2N 35 at Ayrshire College: build, light and animate a 30-second game teaser in Blender.',
			favicon: '/favicon.svg',
			customCss: ['@fontsource-variable/nunito-sans', './src/styles/theme.css'],
			lastUpdated: false,
			pagination: true,
			tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 3 },
			components: {
				SiteTitle: './src/components/SiteTitle.astro',
			},
			sidebar: [
				{
					label: 'Start here',
					items: [
						{ label: 'Welcome to the studio', link: '/' },
						{ slug: 'start/the-brief' },
						{ slug: 'start/how-it-works' },
						{ slug: 'start/course-map' },
						{ slug: 'start/studio-rules' },
					],
				},
				{
					label: 'Phase 1 · Pre-production',
					items: [
						{ slug: 'phase-1/week-01' },
						{ slug: 'phase-1/week-02' },
						{ slug: 'phase-1/week-03' },
						{ slug: 'phase-1/week-04' },
					],
				},
				{
					label: 'Phase 2 · Modelling & surfacing',
					items: [
						{ slug: 'phase-2/week-05' },
						{ slug: 'phase-2/week-06' },
						{ slug: 'phase-2/week-07' },
						{ slug: 'phase-2/week-08' },
						{ slug: 'phase-2/week-09' },
						{ slug: 'phase-2/week-10' },
						{ slug: 'phase-2/week-11' },
						{ slug: 'phase-2/week-12' },
					],
				},
				{
					label: 'Assessment',
					items: [{ slug: 'assessment/gates' }, { slug: 'assessment/outcome-1' }],
				},
				{
					label: 'Toolkit',
					items: [
						{ slug: 'toolkit/studio-bible' },
						{ slug: 'toolkit/blender-keys' },
						{ slug: 'toolkit/files-and-folders' },
						{ slug: 'toolkit/last-light' },
					],
				},
			],
		}),
	],
});
