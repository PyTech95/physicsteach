// The content of the website: one JSON file, copied from MongoDB by scripts/fetch-data.mjs before every build.
// Import from here in server components only. Client components get what they need as props,
// so this file never travels to the browser.
import raw from '@/data/site-data.json';

export const SITE = raw.site;
export const TEXT = raw.text;

// ---- names used all over the site
export const BRAND = SITE.brand;
export const T = SITE.teacher;                 // "SR Sir"
export const TF = SITE.teacher_full;           // "S. Ranjan"
export const ALMA = SITE.alma;
export const GY = SITE.grad_year;
export const SINCE = SITE.since;
export const PHONE = SITE.phone_display;
export const TEL = 'tel:' + SITE.phone_tel;
export const WA = `https://wa.me/${SITE.whatsapp}?text=${encodeURIComponent('Hello SR Sir, I would like to book a demo class.')}`;
export const DEMO = SITE.demo_label;
export const BASE_CITY = SITE.base_city;
export const ORG_ID = SITE.base + '/#org';
export const PERSON_ID = SITE.base + '/#sr-sir';
// Google Analytics ID: the one saved in the admin panel, otherwise the one in frontend/.env.production.
export const GA_ID = SITE.ga4_id || process.env.NEXT_PUBLIC_GA_ID || '';

// ---- cities
export const EXAMS = Object.fromEntries(raw.exams.map((e) => [e.slug, e]));
export const CITIES = raw.cities.map((c) => ({ ...c, cet: EXAMS[c.exam] || EXAMS['cuet-physics'] || raw.exams[0] }));
export const CITY = Object.fromEntries(CITIES.map((c) => [c.slug, c]));
export const N_CITIES = CITIES.length;
export const FOCUS_ORDER = CITIES.filter((c) => c.focus).map((c) => c.slug);
export const FIRST_CITIES = CITIES.slice(0, 4).map((c) => c.name).join(', ') + (N_CITIES > 4 ? ` and ${N_CITIES - 4} more` : '');

// Position of each area inside its city. Area pages use it to take turns with questions, tips and examples.
export const AREA_INDEX = new Map();
for (const c of CITIES) {
  c.zones.flatMap((z) => z.areas).forEach((a, i) => AREA_INDEX.set(`${c.slug}|${a}`, i));
}

// ---- courses
const byOrder = (key) => (a, b) => (a[key] ?? 9999) - (b[key] ?? 9999);
const EVERY_COURSE = Object.fromEntries(raw.courses.map((c) => [c.key, c]));
const shown = raw.courses.filter((c) => !c.hidden);

export const COURSES = Object.fromEntries(shown.map((c) => [c.key, c]));
export const COURSE_ORDER = [...shown].sort(byOrder('order')).map((c) => c.key);
const inCityOrder = [...shown].sort(byOrder('city_order'));
/** Courses with a page for every area of a main city. */
export const FOCUS_CITY_COURSES = inCityOrder.filter((c) => c.area_capable && c.area_focus).map((c) => c.key);
/** Courses with a page for every area of the other cities. */
export const OTHER_CITY_COURSES = inCityOrder.filter((c) => c.area_capable && c.area_other).map((c) => c.key);
/** Courses with one page per city. */
export const CITY_LEVEL_COURSES = inCityOrder
  .filter((c) => c.city_pages || FOCUS_CITY_COURSES.includes(c.key) || OTHER_CITY_COURSES.includes(c.key))
  .map((c) => c.key);

export const PRACTICE = Object.fromEntries(raw.courses.map((c) => [c.key, c.practice || []]));
export const TIPS = Object.fromEntries(raw.courses.map((c) => [c.key, c.tips || []]));
export const MORE_FAQS = Object.fromEntries(raw.courses.map((c) => [c.key, c.more_faqs || []]));
export const BOARD_OPTIONS = Object.fromEntries(raw.courses.map((c) => [c.key, c.board_options || []]));
/** A mixed bank of school-level questions for the plain area pages. */
export const MIXED = ['class-11-physics', 'class-9-physics', 'class-12-physics', 'class-10-physics']
  .flatMap((key) => (EVERY_COURSE[key] ? EVERY_COURSE[key].practice : []));

// ---- notes, worked examples and shared copy
export const CHAPTERS = raw.chapters;
export const CH_BY_CLASS = Object.fromEntries([9, 10, 11, 12].map((cls) => [cls, CHAPTERS.filter((c) => c.cls === cls)]));
export const CLASS_BLURB = raw.class_blurbs;
export const BOARDS = raw.boards;
export const BOARD_IDS = Object.keys(BOARDS);
export const FIGS = raw.figures;
export const STEPS = raw.steps;
export const GENERAL_FAQS = raw.general_faqs;

// ---- blog posts that are marked published, newest first
export const POSTS = raw.posts || [];
