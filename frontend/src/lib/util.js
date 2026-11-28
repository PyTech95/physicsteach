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

/** Page title: add each suffix only while the title stays a sensible length. */
export function ttl(main, suffixes = [], limit = 66) {
  let out = main;
  for (const sfx of suffixes) {
    if (out.length + sfx.length > limit) break;
    out += sfx;
  }
  return out;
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
