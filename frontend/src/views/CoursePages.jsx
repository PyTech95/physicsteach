// The course list and one page per course.
import { Fragment } from 'react';
import { CourseCards, Faq, JsonLd, Kv, Links, Paras, Sec, SiteLink, StepsList, Ticks } from '@/components/site/blocks';
import DemoBox from '@/components/site/DemoBox';
import Hero from '@/components/site/Hero';
import { cName, cOne, courseFacts, formCourse } from '@/lib/courses';
import { BRAND, CH_BY_CLASS, CITIES, CITY_LEVEL_COURSES, COURSE_ORDER, COURSES, T, TF } from '@/lib/data';
import { FEES_FAQ, PLAN_TAIL, demoFaq } from '@/lib/faqs';
import { ccPath, chapterPath, coursePath } from '@/lib/paths';
import { courseSchema, crumbSchema, faqSchema, pageMeta } from '@/lib/seo';
import { ttl } from '@/lib/util';

const HOME = [['Home', '/']];
const CRUMBS = [...HOME, ['Courses', '/courses/']];

/** Chapter list for each class, every chapter linked to its notes. */
export function Syllabus({ classes }) {
  return classes.map((cls) => (
    <Fragment key={cls}>
      <h3 className="chapters-h">Class {cls}</h3>
      <ol className="chapters">
        {CH_BY_CLASS[cls].map((ch) => <li key={ch.slug}><SiteLink href={chapterPath(ch)}>{ch.name}</SiteLink></li>)}
      </ol>
    </Fragment>
  ));
}

// ------------------------------------------------------------------ all courses
export const coursesHubMeta = () => pageMeta({
  path: '/courses/', tier: 'course', title: ttl('Physics Courses: Classes 9–12, IIT-JEE, NEET, Boards', [' | ' + BRAND]),
  desc: `Live online physics courses with ${T}: Class 9, 10, 11, 12, IIT-JEE, NEET, Olympiad, board exams, state entrance exams, foundation and B.Tech.`,
});

export function CoursesHubPage() {
  const n = COURSE_ORDER.length;
  const count = { 10: 'Ten', 11: 'Eleven', 12: 'Twelve' }[n] || String(n);
  const rows = COURSE_ORDER.map((cs) => [cName(cs), cOne(cs), coursePath(cs)]);
  return (
    <>
      <JsonLd schema={[crumbSchema(HOME, 'Courses', '/courses/')]} />
      <Hero h1="Physics courses" lede={`${count} courses, one teacher. Pick the class or exam you are preparing for.`} crumbs={HOME} here="Courses" />
      <Sec><CourseCards items={rows} /></Sec>
      <Sec><h2>How every class runs</h2><StepsList /></Sec>
      <DemoBox />
    </>
  );
}

// ------------------------------------------------------------------ one course
export const courseMeta = (cs) => pageMeta({
  path: coursePath(cs), tier: 'course', title: ttl([`${cName(cs)} Online Classes with ${T}`, `${cName(cs)} Online Classes`], [' | ' + BRAND]),
  desc: `${COURSES[cs].one} Live online with ${T} (${TF}).`,
});

/** The state-exam course lists each exam once, with the cities it is taught for. */
function ExamsByCity({ cs }) {
  const seen = [];
  const blocks = [];
  for (const city of CITIES) {
    const cet = city.cet;
    if (seen.includes(cet.slug)) continue;
    seen.push(cet.slug);
    const where = CITIES.filter((x) => x.cet.slug === cet.slug).map((x) => [x.name, ccPath(x, cs)]);
    blocks.push(<div className="zone" key={cet.slug}><h3>{cet.name} physics</h3><p>{cet.blurb}</p><Links items={where} /></div>);
  }
  return <Sec><h2>Exams covered, city by city</h2>{blocks}</Sec>;
}

export function CoursePage({ cs }) {
  const c = COURSES[cs];
  const name = cName(cs);
  const [facts, note] = courseFacts(cs);
  const faqs = [...c.faqs, FEES_FAQ, demoFaq()];
  const cityLevel = CITY_LEVEL_COURSES.includes(cs);
  return (
    <>
      <JsonLd schema={[courseSchema(name, c.one, coursePath(cs)), crumbSchema(CRUMBS, name, coursePath(cs)), faqSchema(faqs)]} />
      <Hero h1={`${name}, live online with ${T}`} lede={c.one} board={c.board} crumbs={CRUMBS} here={name} />
      <Sec>
        <h2>What the course covers</h2>
        <div className="cols">
          <div className="prose"><Paras items={c.intro} /></div>
          {c.plan.length ? <Ticks items={[...c.plan, PLAN_TAIL]} /> : null}
        </div>
      </Sec>
      {cs === 'state-cet' && cityLevel ? <ExamsByCity cs={cs} /> : null}
      {c.classes.length && cs !== 'state-cet' ? (
        <Sec>
          <h2>Syllabus</h2>
          <p className="sec__intro">Each chapter links to free notes with the key topics and formulas.</p>
          <Syllabus classes={c.classes} />
        </Sec>
      ) : null}
      {facts.length ? <Sec><h2>At a glance</h2><Kv rows={facts} note={note} /></Sec> : null}
      <Sec><h2>How every class runs</h2><StepsList /></Sec>
      {cityLevel && cs !== 'state-cet' ? (
        <Sec>
          <h2>{name} in your city</h2>
          <p className="sec__intro">Classes are online. These pages add the boards and exams that matter where you live.</p>
          <Links items={CITIES.map((x) => [x.name, ccPath(x, cs)])} />
        </Sec>
      ) : null}
      <Sec><h2>Questions about this course</h2><Faq faqs={faqs} /></Sec>
      <DemoBox course={formCourse(cs)} />
    </>
  );
}
