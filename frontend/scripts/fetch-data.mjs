// Runs before "npm run dev" and "npm run build".
// Copies the latest content (cities, courses, notes, contact details...) from the backend into
// src/data/site-data.json, which the pages are built from.
// If the backend cannot be reached, the build uses the copy that ships with the code (site-data.seed.json).
// Set REQUIRE_API=1 to stop instead (the Publish script does this, so it never publishes old content).
import { copyFileSync, existsSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
for (const file of ['.env.local', '.env']) {
  const path = join(root, file);
  if (!existsSync(path)) continue;
  for (const line of readFileSync(path, 'utf8').split('\n')) {
    const m = line.match(/^\s*([A-Z_]+)\s*=\s*(.*)\s*$/);
    if (m && process.env[m[1]] === undefined) process.env[m[1]] = m[2];
  }
}

const api = (process.env.API_URL || 'http://127.0.0.1:8000/api').replace(/\/$/, '');
const target = join(root, 'src/data/site-data.json');
const seed = join(root, 'src/data/site-data.seed.json');

try {
  const res = await fetch(api + '/public/site-data', { signal: AbortSignal.timeout(20000) });
  if (!res.ok) throw new Error('the backend answered ' + res.status);
  const data = await res.json();
  if (!data.cities?.length || !data.courses?.length) throw new Error('the backend returned no cities or courses');
  delete data.generated_at;
  writeFileSync(target, JSON.stringify(data, null, 1));
  console.log(`Content synced from ${api}: ${data.cities.length} cities, ${data.courses.length} courses.`);
} catch (err) {
  if (process.env.REQUIRE_API === '1') {
    console.error(`Could not read the content from ${api}: ${err.message}`);
    process.exit(1);
  }
  if (!existsSync(target)) copyFileSync(seed, target);
  console.warn(`Backend not reachable at ${api} (${err.message}). Building from the saved copy of the content.`);
}
