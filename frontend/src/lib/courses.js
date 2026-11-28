// How a course is named and described, on its own page and on a city's page.
// The "state-cet" course is special: in a city it becomes that city's state exam (KCET, MHT-CET, CUET...).
import { COURSES } from './data';
import { cetFaqs } from './faqs';

export function cName(cs, city) {
  if (cs === 'state-cet' && city) return city.cet.name + ' Physics';
  return COURSES[cs].name;
}

/** Label that reads well before "physics teacher in ...". */
export function cLabel(cs, city) {
  if (cs === 'state-cet') return city ? city.cet.name : 'State entrance';
  return { 'board-exam-physics': 'Class 12 board exam', 'foundation-physics': 'Foundation' }[cs] || COURSES[cs].label;
}

/** The same label for use in the middle of a sentence. */
export function cKw(cs, city) {
  const lab = cLabel(cs, city);
  return { Foundation: 'foundation', 'State entrance': 'state entrance' }[lab] || lab;
}

export function cClasses(cs, city) {
  if (cs === 'state-cet' && city) return city.cet.classes;
  return COURSES[cs].classes;
}

export function cOne(cs, city) {
  if (cs === 'state-cet' && city) return city.cet.one;
  return COURSES[cs].one;
}

export function courseFaqs(cs, city) {
  if (cs === 'state-cet') return city ? cetFaqs(city) : [];
  return COURSES[cs].faqs;
}

export function courseIntro(cs, city) {
  if (cs === 'state-cet' && city) {
    const intro = COURSES[cs].intro;
    return [city.cet.blurb, intro[intro.length - 1] + ' ' + city.cet.angle];
  }
  return COURSES[cs].intro;
}

/** Rows for the "At a glance" table, plus an optional note under it. */
export function courseFacts(cs, city) {
  if (cs === 'state-cet' && city) {
    const cet = city.cet;
    const both = cet.classes.length === 2 && cet.classes[0] === 11 && cet.classes[1] === 12;
    return [[['Exam', cet.full], ['Syllabus taught', both ? 'Class 11 and 12 physics' : 'Class 12 physics'], ['Mode', 'Live online classes']], ''];
  }
  const c = COURSES[cs];
  return [c.facts, c.facts_note || ''];
}

/** Value preselected in the demo form's course menu. */
export function formCourse(cs, city) {
  const lab = cLabel(cs, city);
  const fixed = { Foundation: 'Foundation (Classes 8 to 10)', 'State entrance': '' };
  return lab in fixed ? fixed[lab] : lab;
}

/** One true, local sentence about preparing for this course in this city. */
export function localAngle(cs, city) {
  const { cet, boards: b, name: n } = city;
  if (cs === 'iit-jee-physics') {
    if (cet.kind === 'board') {
      return 'JEE preparation also covers what the Tamil Nadu +2 board paper needs, which matters here because TNEA cut-offs are built on board marks.';
    }
    return `Students here who prepare for JEE Main are also covered for ${cet.name}, which asks more direct questions from the same syllabus.`;
  }
  if (cs === 'neet-physics') {
    return `NEET follows the NCERT syllabus whichever board a school uses, so students across ${n} prepare from the same material.`;
  }
  if (cs === 'class-11-physics' || cs === 'class-12-physics') {
    return `Schools in ${n} follow ${b}. The physics is shared across them; what differs is the style of the exam paper, so mention your board at the demo.`;
  }
  if (cs === 'class-9-physics' || cs === 'class-10-physics' || cs === 'foundation-physics') {
    return `Schools in ${n} follow ${b}. Mention the board when you book, since the chapter order differs between them.`;
  }
  if (cs === 'olympiad-physics') {
    return `NSEP is written at an exam centre the student chooses while registering with IAPT, so students in ${n} sit it close to home. The preparation is the same in every city, and so are these classes.`;
  }
  if (cs === 'board-exam-physics') {
    return `Schools in ${n} follow ${b}. The Class 12 physics syllabus is largely shared across boards; the style of the question paper is what changes.`;
  }
  if (cs === 'state-cet') return cet.angle;
  return `Schools in ${n} follow ${b}. Mention the student's class and board when you book, so the classes start at the right level.`;
}
