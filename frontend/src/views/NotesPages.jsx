// Free chapter notes: the list for all classes, one page per class and one page per chapter.
import { FormulaList, JsonLd, Links, Sec, SiteLink } from '@/components/site/blocks';
import DemoBox from '@/components/site/DemoBox';
import Hero from '@/components/site/Hero';
import { BRAND, CH_BY_CLASS, CHAPTERS, CLASS_BLURB, COURSES, ORG_ID, SITE, T } from '@/lib/data';
import { chapterPath, coursePath, notesClassPath } from '@/lib/paths';
import { crumbSchema, pageMeta } from '@/lib/seo';
import { ttl } from '@/lib/util';

const HOME = [['Home', '/']];
const NOTES = [...HOME, ['Chapter notes', '/physics-notes/']];
export const CLASSES = [9, 10, 11, 12];

// ------------------------------------------------------------------ all notes
export const notesHubMeta = () => pageMeta({
  path: '/physics-notes/', tier: 'notes',
  title: ttl('Physics Notes for Classes 9 to 12: Formulas and Key Topics', [' | ' + BRAND]),
  desc: `Free physics chapter notes for Classes 9 to 12: key topics, formula sheets and common mistakes for every NCERT chapter, from ${T}.`,
});

export function NotesHubPage() {
  return (
    <>
      <JsonLd schema={[crumbSchema(HOME, 'Chapter notes', '/physics-notes/')]} />
      <Hero h1="Physics chapter notes, Classes 9 to 12" crumbs={HOME} here="Chapter notes"
        lede={`Key topics, formulas and the mistakes to avoid for all ${CHAPTERS.length} chapters. Free to read.`} />
      {CLASSES.map((cls) => (
        <Sec key={cls}>
          <h2><SiteLink href={notesClassPath(cls)}>Class {cls} physics notes</SiteLink></h2>
          <p className="sec__intro">{CLASS_BLURB[cls]}</p>
          <ol className="chapters">
            {CH_BY_CLASS[cls].map((ch) => <li key={ch.slug}><SiteLink href={chapterPath(ch)}>{ch.name}</SiteLink></li>)}
          </ol>
        </Sec>
      ))}
      <DemoBox heading="Stuck on a chapter?" sub={`Book a demo class and bring your doubts. ${T} will work through them on the board.`} />
    </>
  );
}

// ------------------------------------------------------------------ one class
export const notesClassMeta = (cls) => pageMeta({
  path: notesClassPath(cls), tier: 'notes',
  title: ttl(`Class ${cls} Physics Notes: Chapters, Formulas and Key Topics`, [' | ' + BRAND]),
  desc: `Class ${cls} physics notes chapter by chapter: key topics, formula sheet and common mistakes for each. Free from ${T}.`,
});

export function NotesClassPage({ cls }) {
  const course = `class-${cls}-physics`;
  return (
    <>
      <JsonLd schema={[crumbSchema(NOTES, `Class ${cls}`, notesClassPath(cls))]} />
      <Hero h1={`Class ${cls} physics notes`} lede={CLASS_BLURB[cls]} crumbs={NOTES} here={`Class ${cls}`} />
      <Sec>
        <ul className="tt">
          {CH_BY_CLASS[cls].map((ch) => (
            <li key={ch.slug}>
              <SiteLink href={chapterPath(ch)}>
                <span className="tt__name">{ch.name}</span>
                <span className="tt__what">{ch.summary.split('. ')[0].replace(/\.+$/, '') + '.'}</span>
                <span className="tt__go">Read notes</span>
              </SiteLink>
            </li>
          ))}
        </ul>
      </Sec>
      {COURSES[course] ? (
        <Sec>
          <h2>Want this taught, not just listed?</h2>
          <p className="sec__intro">{COURSES[course].one}</p>
          <p><SiteLink className="btn btn--line" href={coursePath(course)}>See the Class {cls} physics course</SiteLink></p>
        </Sec>
      ) : null}
      <DemoBox course={`Class ${cls}`} />
    </>
  );
}

// ------------------------------------------------------------------ one chapter
export const chapterMeta = (ch) => pageMeta({
  path: chapterPath(ch), tier: 'notes',
  title: ttl([`${ch.name}: Class ${ch.cls} Physics Notes and Formulas`, `${ch.name}: Class ${ch.cls} Physics Notes`, `${ch.name}: Class ${ch.cls} Notes`], [' | ' + BRAND]),
  desc: `Class ${ch.cls} physics notes on ${ch.name}: key topics, a formula sheet and the mistakes students make most. Free from ${T}.`,
});

export function ChapterPage({ ch }) {
  const cls = ch.cls;
  const sibs = CH_BY_CLASS[cls];
  const i = sibs.findIndex((c) => c.slug === ch.slug);
  const course = `class-${cls}-physics`;
  const crumbs = [...NOTES, [`Class ${cls}`, notesClassPath(cls)]];
  const next = [];
  if (i > 0) next.push(['Previous: ' + sibs[i - 1].name, chapterPath(sibs[i - 1])]);
  if (i < sibs.length - 1) next.push(['Next: ' + sibs[i + 1].name, chapterPath(sibs[i + 1])]);
  next.push([`All Class ${cls} chapters`, notesClassPath(cls)]);
  if (COURSES[course]) next.push([`Class ${cls} physics course`, coursePath(course)]);
  const schema = [
    { '@type': 'LearningResource', name: `${ch.name}: Class ${cls} physics notes`, description: ch.summary,
      url: SITE.base + chapterPath(ch), educationalLevel: `Class ${cls}`, learningResourceType: 'Chapter notes',
      teaches: ch.topics, inLanguage: 'en-IN', isAccessibleForFree: true, provider: { '@id': ORG_ID } },
    crumbSchema(crumbs, ch.name, chapterPath(ch)),
  ];
  return (
    <>
      <JsonLd schema={schema} />
      <Hero h1={`${ch.name}: Class ${cls} physics notes`} lede={ch.summary} buttons={false} crumbs={crumbs} here={ch.name} />
      <Sec>
        <div className="cols">
          <div className="prose">
            <h2>Key topics</h2>
            <ul>{ch.topics.map((t, k) => <li key={k}>{t}</li>)}</ul>
            <h2>Where students slip</h2>
            <ul className="slips">{ch.slips.map((s, k) => <li key={k} dangerouslySetInnerHTML={{ __html: s }} />)}</ul>
            <h2>In the exam</h2>
            <p>{ch.exam}</p>
          </div>
          <aside className="note" aria-label="Formula sheet">
            <h2>Formula sheet</h2>
            <dl><FormulaList formulas={ch.formulas} /></dl>
          </aside>
        </div>
      </Sec>
      <Sec><h2>Keep going</h2><Links items={next} /></Sec>
      <DemoBox course={`Class ${cls}`} heading={`Stuck on ${ch.name}?`}
        sub={`Book a demo class and bring your doubts from this chapter. ${T} will work through them on the board.`} />
    </>
  );
}
