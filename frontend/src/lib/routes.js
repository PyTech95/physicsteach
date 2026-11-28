// Which city, area and course a page address stands for, and the full list of addresses to build.
import { CITIES, CITY, CITY_LEVEL_COURSES } from './data';
import { areaCourses, cSlug } from './paths';
import { slugify } from './util';

const TEACHER = 'physics-teacher-in-';
const ONLINE = 'online-physics-classes-in-';

/** First part of the address: "physics-teacher-in-pune" or "online-physics-classes-in-pune". */
export function parsePlace(place) {
  if (place.startsWith(TEACHER) && CITY[place.slice(TEACHER.length)]) return { kind: 'city', city: CITY[place.slice(TEACHER.length)] };
  if (place.startsWith(ONLINE) && CITY[place.slice(ONLINE.length)]) return { kind: 'online', city: CITY[place.slice(ONLINE.length)] };
  return null;
}

/** Second part, inside a city: a course ("neet-physics", "kcet-physics") or an area ("jayanagar"). */
export function parseSecond(city, slug) {
  const cs = CITY_LEVEL_COURSES.find((key) => cSlug(key, city) === slug);
  if (cs) return { kind: 'course', cs };
  for (const zone of city.zones) {
    const area = zone.areas.find((a) => slugify(a) === slug);
    if (area) return { kind: 'area', zone, area };
  }
  return null;
}

/** Third part, inside an area: one of the courses that have area pages in this city. */
export function parseThird(city, slug) {
  return areaCourses(city).find((key) => cSlug(key, city) === slug) || null;
}

export function placeParams() {
  return CITIES.flatMap((c) => [{ place: TEACHER + c.slug }, { place: ONLINE + c.slug }]);
}

export function secondParams() {
  return CITIES.flatMap((c) => [
    ...CITY_LEVEL_COURSES.map((cs) => ({ place: TEACHER + c.slug, slug: cSlug(cs, c) })),
    ...c.zones.flatMap((z) => z.areas.map((a) => ({ place: TEACHER + c.slug, slug: slugify(a) }))),
  ]);
}

export function thirdParams() {
  return CITIES.flatMap((c) => c.zones.flatMap((z) => z.areas.flatMap((a) => (
    areaCourses(c).map((cs) => ({ place: TEACHER + c.slug, slug: slugify(a), course: cSlug(cs, c) }))))));
}
