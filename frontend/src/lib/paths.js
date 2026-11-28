// The address of every kind of page. Addresses are the same ones the site has always used.
import { COURSES, FOCUS_CITY_COURSES, OTHER_CITY_COURSES } from './data';
import { slugify } from './util';

/** Address part for a course. The state-exam course takes the city's own exam (kcet-physics, mht-cet-physics...). */
export function cSlug(cs, city) {
  if (cs === 'state-cet') return city ? city.cet.slug : 'state-entrance-physics';
  return cs;
}

export const cityPath = (c) => `/physics-teacher-in-${c.slug}/`;
export const onlineCityPath = (c) => `/online-physics-classes-in-${c.slug}/`;
export const areaPath = (c, a) => cityPath(c) + slugify(a) + '/';
export const ccPath = (c, cs) => cityPath(c) + cSlug(cs, c) + '/';
export const acPath = (c, a, cs) => areaPath(c, a) + cSlug(cs, c) + '/';
export const coursePath = (cs) => `/courses/${cSlug(cs)}/`;
export const notesClassPath = (cls) => `/physics-notes/class-${cls}/`;
export const chapterPath = (ch) => `/physics-notes/class-${ch.cls}/${ch.slug}/`;

/** Courses that get a page for every area of this city. */
export const areaCourses = (c) => (c.focus ? FOCUS_CITY_COURSES : OTHER_CITY_COURSES);
export const cityFull = (c) => c.name + (c.aka ? ` (${c.aka})` : '');
export const courseExists = (cs) => Boolean(COURSES[cs]);
