// Staged indexing. Page types: "core", "course", "notes", "blog", "city", "city-course", "locality", "locality-course".
// Any type listed here is built with <meta name="robots" content="noindex, follow"> and left out of the sitemaps,
// so the strongest pages can be opened to Google first and the rest later. Empty = everything is indexable.
export const NOINDEX_TIERS = [];

// Numbers behind the projectile demo on the home page (keep the picture and the controls in step).
export const SIM = { g: 10, k: 6.4, ox: 40, oy: 262, angle: 50, speed: 24 };
