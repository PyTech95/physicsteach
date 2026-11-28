// Runs after "npm run build". Looks at the pages that were actually written to ./out and creates:
//   sitemap.xml + one sitemap per city, robots.txt, and admin/pages.json (the list shown in the admin panel).
// Pages marked noindex are left out of the sitemaps.
import { mkdirSync, readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { dirname, join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const out = join(root, 'out');
const data = JSON.parse(readFileSync(join(root, 'src/data/site-data.json'), 'utf8'));
const base = data.site.base;
const today = new Date().toISOString().slice(0, 10);

function walk(dir, found = []) {
  for (const name of readdirSync(dir)) {
    const full = join(dir, name);
    if (statSync(full).isDirectory()) {
      if (dir === out && (name === '_next' || name === 'assets' || name === 'admin' || name === '404' || name === '_not-found')) continue;
      walk(full, found);
    } else if (name === 'index.html') {
      found.push(full);
    }
  }
  return found;
}

const text = (s) => s.replace(/&amp;/g, '&').replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>');
const pages = [];
for (const file of walk(out)) {
  const html = readFileSync(file, 'utf8').slice(0, 6000);
  const dir = relative(out, dirname(file)).split('\\').join('/');
  const path = dir ? `/${dir}/` : '/';
  const title = text((html.match(/<title>([^<]*)<\/title>/) || [, ''])[1]);
  const robots = (html.match(/<meta name="robots" content="([^"]*)"/) || [, ''])[1];
  pages.push({ path, title, noindex: robots.includes('noindex') });
}
pages.sort((a, b) => a.path.localeCompare(b.path));

const groups = { main: [] };
for (const p of pages) {
  if (p.noindex) continue;
  const first = p.path.split('/')[1] || '';
  const key = first.startsWith('physics-teacher-in-') ? first.slice('physics-teacher-in-'.length) : 'main';
  (groups[key] ||= []).push(p.path);
}
const urlset = (urls) => '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  + urls.map((u) => `<url><loc>${base}${u}</loc><lastmod>${today}</lastmod></url>\n`).join('') + '</urlset>\n';
const names = [];
for (const [key, urls] of Object.entries(groups)) {
  if (!urls.length) continue;
  writeFileSync(join(out, `sitemap-${key}.xml`), urlset(urls));
  names.push(`sitemap-${key}.xml`);
}
writeFileSync(join(out, 'sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  + names.map((n) => `<sitemap><loc>${base}/${n}</loc><lastmod>${today}</lastmod></sitemap>\n`).join('') + '</sitemapindex>\n');
writeFileSync(join(out, 'robots.txt'), `User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /api/\n\nSitemap: ${base}/sitemap.xml\n`);
mkdirSync(join(out, 'admin'), { recursive: true });
writeFileSync(join(out, 'admin', 'pages.json'), JSON.stringify(pages.map((p) => [p.path, p.title, p.noindex ? 1 : 0])));

console.log(`Sitemaps: ${names.length} files, ${pages.filter((p) => !p.noindex).length} addresses.`);
console.log(`PAGES ${pages.length}`);
