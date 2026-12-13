// Post-build checks for dist/: broken internal links and images without alt text.
// Usage: npm run build && npm run check
import { readFileSync, readdirSync, existsSync, statSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';

const DIST = resolve('dist');
const BASE = (process.env.BASE || '/').replace(/\/?$/, '/');
const pages = [];
(function walk(dir) {
	for (const f of readdirSync(dir)) {
		const p = join(dir, f);
		if (statSync(p).isDirectory()) walk(p);
		else if (f.endsWith('.html')) pages.push(p);
	}
})(DIST);

const problems = [];
const exists = (target) => {
	const p = join(DIST, decodeURIComponent(target));
	return existsSync(p) && (statSync(p).isFile() || existsSync(join(p, 'index.html')));
};

for (const page of pages) {
	const html = readFileSync(page, 'utf8');
	const rel = page.slice(DIST.length);
	for (const m of html.matchAll(/<img\b[^>]*>/g)) {
		if (!/\salt="[^"]*\S[^"]*"/.test(m[0]) && !/aria-hidden="true"/.test(m[0])) problems.push(`${rel}: <img> without alt: ${m[0].slice(0, 80)}`);
	}
	// Headings with no text (e.g. only a component) give empty "On this page" links.
	for (const m of html.matchAll(/<h[2-4](\s[^>]*)?>/g)) {
		const id = (m[1] || '').match(/\sid="([^"]*)"/)?.[1] ?? '';
		if (/^-?\d*$/.test(id)) problems.push(`${rel}: heading with no text: ${html.slice(m.index, m.index + 90)}`);
	}
	// In-page links must point at an id that exists.
	const ids = new Set([...html.matchAll(/\sid="([^"]+)"/g)].map((x) => x[1]));
	for (const m of html.matchAll(/\shref="#([^"]+)"/g)) {
		if (m[1] !== '_top' && !ids.has(m[1])) problems.push(`${rel}: link to missing anchor #${m[1]}`);
	}
	for (const m of html.matchAll(/\s(?:href|src)="([^"#?]+)[^"]*"/g)) {
		let url = m[1];
		if (/^(https?:|mailto:|data:|\/\/)/.test(url)) continue;
		if (url.startsWith('/')) {
			if (!url.startsWith(BASE)) {
				problems.push(`${rel}: link outside base: ${url}`);
				continue;
			}
			url = url.slice(BASE.length);
		} else {
			url = join(dirname(rel), url).replace(/\\/g, '/').replace(/^\//, '');
		}
		if (!exists(url)) problems.push(`${rel}: broken link: ${m[1]}`);
	}
}

if (problems.length) {
	console.error(problems.join('\n'));
	console.error(`\n${problems.length} problem(s) in ${pages.length} pages.`);
	process.exit(1);
}
console.log(`check-site: ${pages.length} pages, no broken internal links or anchors, no empty headings, every <img> has alt text.`);
