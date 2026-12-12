// Small text helpers. Safe to use in server and client components.

export function slugify(s) {
  return s.toLowerCase().replace(/&/g, ' and ').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
}

/** Title-case a label without touching words that already carry capitals ("IIT-JEE", "KCET"). */
export function tc(label) {
  return label.split(/\s+/).filter(Boolean)
    .map((w) => (/[A-Z]/.test(w) || /^[0-9]/.test(w) ? w : w[0].toUpperCase() + w.slice(1).toLowerCase()))
    .join(' ');
}

/** Page title. `main` may be a list of wordings, longest first: the first one that fits is used.
 *  Each suffix is added only while the title stays within the limit (60 characters, about what Google shows). */
export function ttl(main, suffixes = [], limit = 60) {
  const options = Array.isArray(main) ? main : [main];
  let out = options.find((o) => o.length <= limit) || options[options.length - 1];
  for (const sfx of suffixes) {
    if (out.length + sfx.length > limit) break;
    out += sfx;
  }
  return out;
}

/** Meta description within the length Google shows: whole sentences are dropped from the end until it fits.
 *  An initial such as the "S." in a name is not treated as the end of a sentence. */
export function fitDesc(text, limit = 160) {
  const parts = String(text || '').trim().split(/(?<=[.?!])(?<!\b[A-Z]\.)\s+/);
  while (parts.length > 1 && parts.join(' ').length > limit) parts.pop();
  return parts.join(' ');
}

export function joinAnd(items) {
  if (items.length <= 1) return items.join('');
  return items.slice(0, -1).join(', ') + ' and ' + items[items.length - 1];
}

/** The same list, started k places further on. Lets neighbouring pages show different items first. */
export function rotate(items, k) {
  if (!items.length) return [];
  const n = k % items.length;
  return items.slice(n).concat(items.slice(0, n));
}

export const upperFirst = (s) => (s ? s[0].toUpperCase() + s.slice(1) : s);
