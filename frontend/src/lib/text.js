// Wording that can be changed from the admin panel (Page text). {teacher}-style tokens are filled in here.
import { ALMA, BASE_CITY, BRAND, GY, PHONE, SINCE, SITE, T, TEXT, TF } from './data';

const TOKENS = { brand: BRAND, teacher: T, teacher_full: TF, alma: ALMA, grad_year: GY, since: SINCE,
  years: SITE.years, students: SITE.students, phone: PHONE, city: BASE_CITY };

export function tx(key) {
  return (TEXT[key] || '').replace(/\{([a-z_]+)\}/g, (all, name) => (name in TOKENS ? String(TOKENS[name]) : all));
}
