// The location pages: the list of cities, a city, a course in a city, an area, a course in an area,
// and "online classes in <city>". Classes are online everywhere, so what changes from page to page is the
// local detail: boards, state exam, the part of the city, and which questions, tips and chapters are shown.
import { CourseCards, Faq, FormulaList, JsonLd, Kv, Links, Paras, Sec, SiteLink, StepsList, Ticks } from '@/components/site/blocks';
import DemoBox from '@/components/site/DemoBox';
import Hero from '@/components/site/Hero';
import { OnlineFeats } from '@/components/site/shared';
import { cClasses, cKw, cLabel, cName, cOne, courseFacts, courseFaqs, courseIntro, formCourse, localAngle } from '@/lib/courses';
import { ALMA, AREA_INDEX, BASE_CITY, BOARD_IDS, BOARD_OPTIONS, BRAND, CH_BY_CLASS, CITIES, CITY_LEVEL_COURSES, COURSES, FIRST_CITIES,
  GY, MIXED, MORE_FAQS, N_CITIES, PHONE, PRACTICE, SINCE, SITE, T, TF, TIPS } from '@/lib/data';
import { FEES_FAQ, ONLINE_FAQS, ORDER_LINE, PLAN_TAIL, bestFaq, demoFaq, homeTuitionFaq } from '@/lib/faqs';
import { acPath, areaCourses, areaPath, ccPath, chapterPath, cityFull, cityPath, onlineCityPath } from '@/lib/paths';
import { pick, pickFit } from '@/lib/pick';
import { crumbSchema, faqSchema, pageMeta, serviceSchema } from '@/lib/seo';
import { joinAnd, rotate, tc, ttl, upperFirst } from '@/lib/util';
import { Syllabus } from './CoursePages';

const HUB = '/physics-teacher-near-me/';
const ONLINE_BASE = '/online-physics-classes/';
const HOME = [['Home', '/']];
const CITY_CRUMBS = [...HOME, ['Cities', HUB]];
const ONLINE_CRUMBS = [...HOME, ['Online classes', ONLINE_BASE]];

function combinations(n, size) {
  const out = [];
  const walk = (start, chosen) => {
    if (chosen.length === size) { out.push(chosen); return; }
    for (let i = start; i < n; i += 1) walk(i + 1, [...chosen, i]);
  };
  walk(0, []);
  return out;
}
const TRIOS = combinations(8, 3);        // 56 different sets of three practice questions
const PAIRS = combinations(6, 2);        // 15 different pairs of study tips

const placeFull = (city) => `${city.name}, ${city.state}, India`;
const areaK = (city, area) => AREA_INDEX.get(`${city.slug}|${area}`);

/** Link to the city's state-exam page, when those pages are switched on. */
function CetMore({ city }) {
  if (!CITY_LEVEL_COURSES.includes('state-cet')) return null;
  return <> <SiteLink href={ccPath(city, 'state-cet')}>More on {city.cet.name} physics in {city.name}</SiteLink>.</>;
}

/** Where an area sits in its city, and which nearby areas share the same classes. */
function zoneSentence(zone, area) {
  const inp = zone.inp || zone.name;
  const others = zone.areas.filter((a) => a !== area);
  let near = '';
  if (others.length) {
    const k = zone.areas.indexOf(area) % others.length;
    near = joinAnd([...others.slice(k), ...others.slice(0, k)].slice(0, 3));
  }
  if (zone.name.toLowerCase().includes(area.toLowerCase())) {
    return `The same online classes are open to students across ${inp}${near ? ', including ' + near : ''}.`;
  }
  let s = `${area} is in ${inp}, ${zone.blurb}.`;
  if (near) s += ` The same online classes are open to students in nearby ${near}.`;
  return s;
}

// ================================================================== all cities
export const citiesHubMeta = () => pageMeta({
  path: HUB, tier: 'city', title: ttl(`Physics Teacher Near Me: Online Classes in ${N_CITIES} Cities`, [' | ' + BRAND]),
  desc: `Find live online physics classes with ${T} (${TF}) for your city: ${FIRST_CITIES}. Classes 9 to 12, IIT-JEE and NEET.`,
});

export function CitiesHubPage() {
  return (
    <>
      <JsonLd schema={[crumbSchema(HOME, 'Cities', HUB)]} />
      <Hero h1={`Physics teacher near you: live online classes in ${N_CITIES} cities`} crumbs={HOME} here="Cities"
        lede={`${T} teaches online from ${BASE_CITY}, so the class is as near as your phone. Choose your city to see the boards and entrance exams students there prepare for.`} />
      <Sec>
        <ul className="citygrid">
          {CITIES.map((c) => <li key={c.slug}><SiteLink href={cityPath(c)}>{c.name}</SiteLink></li>)}
        </ul>
      </Sec>
      <Sec>
        <h2>City by city</h2>
        <div className="dir">
          {CITIES.map((c) => {
            const top = c.zones.flatMap((z) => z.areas.slice(0, 3)).slice(0, 9);
            return (
              <div key={c.slug}>
                <h3><SiteLink href={cityPath(c)}>Physics teacher in {cityFull(c)}</SiteLink></h3>
                <p>{c.study}</p>
                <Links items={top.map((a) => [a, areaPath(c, a)])} />
              </div>
            );
          })}
        </div>
      </Sec>
      <DemoBox />
    </>
  );
}

// ================================================================== one city
export const cityMeta = (city) => pageMeta({
  path: cityPath(city), tier: 'city',
  title: ttl(`Physics Teacher in ${city.name} for 9–12, JEE & NEET`, [' | ' + T, ' – ' + BRAND]),
  desc: `Live online physics classes for students in ${city.name} with ${T} (${TF}) of ${ALMA}. Classes 9 to 12, IIT-JEE, NEET and ${city.cet.name}. Book a demo class.`,
});

export function CityPage({ city }) {
  const { name, cet } = city;
  const path = cityPath(city);
  const lede = `Live online physics classes for students across ${cityFull(city)}, taught by ${T} (${TF}), an ${ALMA} graduate who has taught physics since ${SINCE}.`;
  const rows = CITY_LEVEL_COURSES.map((cs) => [cName(cs, city), cOne(cs, city), ccPath(city, cs)]);
  const faqs = [homeTuitionFaq(name), bestFaq(name), FEES_FAQ, demoFaq(name)];
  return (
    <>
      <JsonLd schema={[serviceSchema('Online physics classes for students in ' + name, lede, path, placeFull(city)),
        crumbSchema(CITY_CRUMBS, name, path), faqSchema(faqs)]} />
      <Hero h1={`Physics teacher in ${name}`} lede={lede} board={pick(city.slug, BOARD_IDS)} crumbs={CITY_CRUMBS} here={name} />
      <Sec><h2>Physics courses for students in {name}</h2><CourseCards items={rows} /></Sec>
      <Sec>
        <h2>How students in {name} prepare</h2>
        <div className="prose">
          <p>{city.study}</p>
          <p>{city.online}</p>
          <h3>{cet.name} physics</h3>
          <p>{cet.blurb}<CetMore city={city} /></p>
          <p><SiteLink className="btn btn--line" href={onlineCityPath(city)}>How online classes work for {name} students</SiteLink></p>
        </div>
      </Sec>
      <Sec>
        <h2>Areas in {name}</h2>
        <p className="sec__intro">Classes are online, so every part of the city is covered. Pick your area for local details.</p>
        {city.zones.map((z) => (
          <div className="zone" key={z.name}>
            <h3>{z.name}</h3>
            <p>{upperFirst(z.blurb) + '.'}</p>
            <Links items={z.areas.map((a) => [a, areaPath(city, a)])} />
          </div>
        ))}
      </Sec>
      <Sec><h2>How every class runs</h2><StepsList /></Sec>
      <Sec><h2>Questions from {name}</h2><Faq faqs={faqs} /></Sec>
      <DemoBox area={name} />
    </>
  );
}

// ================================================================== a course in a city
function cityCourseText(city, cs) {
  const { name } = city;
  const kw = cKw(cs, city);
  const path = ccPath(city, cs);
  return {
    path, kw, label: cLabel(cs, city), cname: cName(cs, city),
    lede: pick(path, [
      `${T} (${TF}) teaches ${kw} physics in live online classes that students anywhere in ${name} can join from home. He is an ${ALMA} graduate and has taught physics since ${SINCE}.`,
      `Live online ${kw} physics classes for students in ${name}, taught by ${T} (${TF}) of ${ALMA}, who has taught physics since ${SINCE}.`]),
    desc: pickFit(path + 'd', [
      `Live online ${kw} physics classes for students in ${name} with ${T} (${TF}), ${ALMA} graduate teaching since ${SINCE}. Book a demo class.`,
      `Looking for a ${kw} physics teacher in ${name}? ${T} (${TF}) of ${ALMA} teaches live online: concept first, then numericals and doubts.`]),
  };
}

export const cityCourseMeta = (city, cs) => {
  const t = cityCourseText(city, cs);
  return pageMeta({ path: t.path, tier: 'city-course', desc: t.desc,
    title: ttl([`${tc(t.label)} Physics Teacher in ${city.name}`, `${tc(t.label)} Physics in ${city.name}`], [' | ' + T, ' – ' + BRAND]) });
};

export function CityCoursePage({ city, cs }) {
  const { name } = city;
  const { path, kw, label, cname, lede } = cityCourseText(city, cs);
  const c = COURSES[cs];
  const acs = areaCourses(city);
  const classes = cClasses(cs, city);
  const [facts, note] = courseFacts(cs, city);
  const faqs = [...courseFaqs(cs, city).slice(0, 2), homeTuitionFaq(name), bestFaq(name, kw), FEES_FAQ];
  const others = CITY_LEVEL_COURSES.filter((x) => x !== cs).map((x) => [cName(x, city), ccPath(city, x)]);
  const crumbs = [...CITY_CRUMBS, [name, cityPath(city)]];
  return (
    <>
      <JsonLd schema={[serviceSchema(`${label} physics classes for students in ${name}`, lede, path, placeFull(city)),
        crumbSchema(crumbs, cname, path), faqSchema(faqs)]} />
      <Hero h1={`${label} physics teacher in ${name}`} lede={lede} board={c.board} crumbs={crumbs} here={cname} />
      <Sec>
        <h2>What the {kw} course covers</h2>
        <div className="cols">
          <div className="prose"><Paras items={courseIntro(cs, city)} /></div>
          <Ticks items={[...c.plan, PLAN_TAIL]} />
        </div>
      </Sec>
      {classes.length ? <Sec><h2>Syllabus</h2><Syllabus classes={classes} /></Sec> : null}
      {facts.length ? <Sec><h2>At a glance</h2><Kv rows={facts} note={note} /></Sec> : null}
      <Sec>
        <h2>Preparing in {name}</h2>
        <div className="prose"><p>{city.study}</p><p>{localAngle(cs, city)}</p><p>{city.online}</p></div>
      </Sec>
      <Sec>
        <h2>{label} physics by area</h2>
        {city.zones.map((z) => (
          <div className="zone" key={z.name}>
            <h3>{z.name}</h3>
            <Links items={z.areas.map((a) => [a, acs.includes(cs) ? acPath(city, a, cs) : areaPath(city, a)])} />
          </div>
        ))}
      </Sec>
      <Sec><h2>Questions about {kw} physics in {name}</h2><Faq faqs={faqs} /></Sec>
      <Sec>
        <h2>Other physics courses in {name}</h2>
        <Links items={[...others, ['All about classes in ' + name, cityPath(city)]]} />
      </Sec>
      <DemoBox area={name} course={formCourse(cs, city)} />
    </>
  );
}

// ================================================================== an area
function areaText(city, area) {
  const place = `${area}, ${city.name}`;
  const path = areaPath(city, area);
  return {
    path, place,
    lede: pick(path, [
      `Live online physics classes for students in ${place}, taught by ${T} (${TF}). He graduated from ${ALMA} in ${GY} and has taught physics since ${SINCE}.`,
      `${T} (${TF}) takes live online physics classes that students in ${place} can join from home, from Class 9 up to IIT-JEE and NEET. He is an ${ALMA} graduate and has taught since ${SINCE}.`,
      `Students in ${place} can study physics with ${T}, an ${ALMA} graduate who has taught since ${SINCE}. Classes are live and online, for Classes 9 to 12, IIT-JEE and NEET.`]),
    desc: pickFit(path + 'd', [
      `Live online physics classes for students in ${place} with ${T} (${TF}) of ${ALMA}. Classes 9 to 12, IIT-JEE and NEET.`,
      `Physics teacher for ${place}: ${T} (${TF}) of ${ALMA} teaches live online for Classes 9 to 12, IIT-JEE, NEET and ${city.cet.name}. Book a demo class.`,
      `Looking for a physics teacher in ${place}? ${T} (${TF}) teaches live online, concept first, then numericals and doubts. Call ${PHONE}.`]),
  };
}

export const areaMeta = (city, area) => {
  const t = areaText(city, area);
  return pageMeta({ path: t.path, tier: 'locality', desc: t.desc, title: ttl(`Physics Teacher in ${t.place}`, [' | ' + T, ' – ' + BRAND]) });
};

export function AreaPage({ city, zone, area }) {
  const { name } = city;
  const { path, place, lede } = areaText(city, area);
  const acs = areaCourses(city);
  const k = areaK(city, area);
  const near = zone.areas.filter((a) => a !== area);
  const rows = CITY_LEVEL_COURSES.map((cs) => [cName(cs, city), cOne(cs, city), acs.includes(cs) ? acPath(city, area, cs) : ccPath(city, cs)]);
  const qs = [0, 1, 2].map((j) => MIXED[(k * 5 + j * 11) % MIXED.length]);
  const tipCourse = acs.length ? acs[k % acs.length] : null;
  const faqs = [homeTuitionFaq(area, k + 1), bestFaq(area, '', k + 1), FEES_FAQ, demoFaq(area)];
  const crumbs = [...CITY_CRUMBS, [name, cityPath(city)]];
  return (
    <>
      <JsonLd schema={[serviceSchema('Online physics classes for students in ' + place, lede, path, `${area}, ${placeFull(city)}`),
        crumbSchema(crumbs, area, path), faqSchema(faqs)]} />
      <Hero h1={`Physics teacher in ${place}`} lede={lede} board={pick(path + 'b', BOARD_IDS)} crumbs={crumbs} here={area} />
      <Sec><h2>Physics classes for students in {area}</h2><CourseCards items={rows} /></Sec>
      <Sec>
        <h2>Studying physics from {area}</h2>
        <div className="prose"><p>{zoneSentence(zone, area)}</p><p>{city.study}</p><p>{city.online}</p></div>
      </Sec>
      <Sec cls="sec--white">
        <h2>Three physics questions to try</h2>
        <p className="sec__intro">Solve each on paper first, then open the answer.</p>
        <Faq faqs={qs} />
        {tipCourse ? <p className="mt"><b>A tip for {cKw(tipCourse, city)} physics.</b> {TIPS[tipCourse][(k * 5) % 6]}</p> : null}
      </Sec>
      <Sec><h2>How every class runs</h2><StepsList /></Sec>
      <Sec><h2>Questions from {area}</h2><Faq faqs={faqs} /></Sec>
      <Sec>
        <h2>Nearby areas in {name}</h2>
        <Links items={[...near.slice(0, 14).map((a) => [a, areaPath(city, a)]), ['All areas in ' + name, cityPath(city)]]} />
      </Sec>
      <DemoBox area={place} />
    </>
  );
}

// ================================================================== a course in an area
function areaCourseText(city, area, cs) {
  const place = `${area}, ${city.name}`;
  const kw = cKw(cs, city);
  const path = acPath(city, area, cs);
  return {
    path, place, kw, label: cLabel(cs, city), cname: cName(cs, city),
    lede: pick(path, [
      `${T} (${TF}) teaches ${kw} physics in live online classes that students in ${area} join from home. He graduated from ${ALMA} in ${GY} and has taught physics since ${SINCE}.`,
      `Students in ${place} can study ${kw} physics with ${T}, an ${ALMA} graduate who has taught the subject since ${SINCE}. Every class is live and online.`,
      `Live online ${kw} physics classes for students in ${place}, taught by ${T} (${TF}) of ${ALMA}, who has taught physics since ${SINCE}.`]),
    desc: pickFit(path + 'd', [
      `Live online ${kw} physics classes for students in ${place} with ${T} (${TF}) of ${ALMA}, teaching since ${SINCE}. Book a demo class.`,
      `${upperFirst(kw)} physics for students in ${place}: live online classes with ${T}, an ${ALMA} graduate with ${SITE.years} years of teaching. Call ${PHONE}.`,
      `Looking for a ${kw} physics teacher in ${place}? ${T} (${TF}) teaches live online: concept first, then numericals and doubts. Book a demo.`]),
  };
}

export const areaCourseMeta = (city, area, cs) => {
  const t = areaCourseText(city, area, cs);
  return pageMeta({ path: t.path, tier: 'locality-course', desc: t.desc, title: ttl([`${tc(t.label)} Physics Teacher in ${t.place}`, `${tc(t.label)} Physics in ${t.place}`, `${tc(t.label)} Physics, ${t.place}`], [' | ' + T]) });
};

/** A different chapter on each area's page, pulled from the notes. */
function ChapterSpot({ cs, city, area, label }) {
  const pool = cClasses(cs, city).flatMap((cls) => CH_BY_CLASS[cls]);
  if (!pool.length) return null;
  const ch = pool[(areaK(city, area) * 3 + areaCourses(city).indexOf(cs)) % pool.length];
  return (
    <Sec>
      <h2>A chapter from the {label} course: {ch.name}</h2>
      <div className="cols">
        <div className="prose">
          <p>{ch.summary}</p>
          <p><b>Where students slip.</b> <span dangerouslySetInnerHTML={{ __html: ch.slips[0] }} /></p>
          <p><SiteLink href={chapterPath(ch)}>Full notes on {ch.name}</SiteLink></p>
        </div>
        <aside className="note" aria-label="Formulas">
          <h3>Formulas to know</h3>
          <dl><FormulaList formulas={ch.formulas.slice(0, 3)} /></dl>
        </aside>
      </div>
    </Sec>
  );
}

export function AreaCoursePage({ city, zone, area, cs }) {
  const { name } = city;
  const { path, place, kw, label, cname, lede } = areaCourseText(city, area, cs);
  const c = COURSES[cs];
  const acs = areaCourses(city);
  const k = areaK(city, area);
  const near = zone.areas.filter((a) => a !== area);
  const boards = BOARD_OPTIONS[cs];
  const [tipA, tipB] = PAIRS[(k * 7) % PAIRS.length];
  const practice = TRIOS[(k * 11) % TRIOS.length].map((i) => PRACTICE[cs][i]);
  const [facts, note] = courseFacts(cs, city);
  const faqs = [
    ...rotate([...courseFaqs(cs, city), ...(MORE_FAQS[cs] || [])], k).slice(0, 2),
    homeTuitionFaq(area, k), bestFaq(area, kw, k),
    [FEES_FAQ, demoFaq(area), ONLINE_FAQS[0], ONLINE_FAQS[1]][k % 4],
  ];
  const others = acs.filter((x) => x !== cs).map((x) => [cName(x, city), acPath(city, area, x)]);
  const zk = zone.areas.indexOf(area);
  const turn = near.length ? zk % near.length : 0;
  const same = [...near.slice(turn), ...near.slice(0, turn)].slice(0, 8).map((a) => [a, acPath(city, a, cs)]);
  const cityCrumbs = [...CITY_CRUMBS, [name, cityPath(city)]];
  const crumbs = [...cityCrumbs, [area, areaPath(city, area)]];
  return (
    <>
      <JsonLd schema={[serviceSchema(`${label} physics classes for students in ${place}`, lede, path, `${area}, ${placeFull(city)}`),
        crumbSchema(crumbs, cname, path), faqSchema(faqs)]} />
      <Hero h1={`${label} physics teacher in ${place}`} lede={lede} board={boards[k % boards.length]} crumbs={crumbs} here={cname} />
      <Sec>
        <h2>Preparing from {area}</h2>
        <div className="prose">
          <p>{zoneSentence(zone, area)}</p>
          <p>{city.study} {localAngle(cs, city)}</p>
          <p>{city.online}</p>
        </div>
      </Sec>
      <ChapterSpot cs={cs} city={city} area={area} label={kw} />
      <Sec cls="sec--white">
        <h2>Three {kw} physics questions to try</h2>
        <p className="sec__intro">Solve each on paper first, then open the answer.</p>
        <Faq faqs={practice} />
      </Sec>
      <Sec>
        <h2>How to study {kw} physics</h2>
        <div className="cols">
          <div className="prose">
            <p>{courseIntro(cs, city)[0]}</p>
            <ul><li>{TIPS[cs][tipA]}</li><li>{TIPS[cs][tipB]}</li></ul>
            <p>{ORDER_LINE} <SiteLink href={ccPath(city, cs)}>Full {kw} syllabus and course details</SiteLink>.</p>
          </div>
          <Ticks items={[...c.plan, PLAN_TAIL]} />
        </div>
      </Sec>
      {facts.length ? <Sec><h2>At a glance</h2><Kv rows={facts} note={note} /></Sec> : null}
      <Sec><h2>Questions about {kw} physics in {area}</h2><Faq faqs={faqs} /></Sec>
      <Sec>
        <h2>More for students in {area}</h2>
        <Links items={[...others, ['All classes in ' + area, areaPath(city, area)]]} />
        <h3 className="chapters-h">{label} physics in nearby areas</h3>
        <Links items={[...same, [`${label} physics across ${name}`, ccPath(city, cs)]]} />
      </Sec>
      <DemoBox area={place} course={formCourse(cs, city)} />
    </>
  );
}

// ================================================================== online classes in a city
export const onlineCityMeta = (city) => pageMeta({
  path: onlineCityPath(city), tier: 'city',
  title: ttl(`Online Physics Classes in ${city.name} for 9–12, JEE & NEET`, [' | ' + T, ' – ' + BRAND]),
  desc: `Live online physics classes in ${city.name} with ${T} (${TF}) of ${ALMA}. Join from home for Classes 9 to 12, IIT-JEE, NEET and ${city.cet.name}. Book a demo class.`,
});

export function OnlineCityPage({ city }) {
  const { name, cet } = city;
  const path = onlineCityPath(city);
  const lede = `Live online physics classes for students in ${cityFull(city)}, taught by ${T} (${TF}) of ${ALMA}. Join from home for Classes 9 to 12, IIT-JEE, NEET and ${cet.name}.`;
  const rows = CITY_LEVEL_COURSES.map((cs) => [cName(cs, city), cOne(cs, city), ccPath(city, cs)]);
  const top = city.zones.flatMap((z) => z.areas.slice(0, 4)).slice(0, 16);
  const faqs = [
    [`Are online physics classes available in ${name}?`,
      `Yes. ${T} teaches live online, so a student anywhere in ${name} can join from home. There is no centre to travel to.`],
    ['Is this live teaching or recorded video?',
      `Live teaching. ${T} takes each class in real time and answers doubts during it. Free recorded lessons are on his YouTube channel.`],
    [`Which classes and exams are covered for ${name} students?`, `Physics for Classes 9 to 12, IIT-JEE, NEET, board exams and ${cet.name}.`],
    FEES_FAQ, demoFaq(name),
  ];
  return (
    <>
      <JsonLd schema={[serviceSchema('Online physics classes for students in ' + name, lede, path, placeFull(city)),
        crumbSchema(ONLINE_CRUMBS, name, path), faqSchema(faqs)]} />
      <Hero h1={`Online physics classes in ${name}`} lede={lede} board={pick(city.slug + 'o', BOARD_IDS)} crumbs={ONLINE_CRUMBS} here={name} />
      <Sec cls="sec--sky">
        <div className="split">
          <img className="split__art" src="/assets/img/online-class.svg" width="520" height="340"
            alt="Illustration of a live online physics class on a laptop and a phone" />
          <div>
            <span className="live">Live class</span>
            <h2>How online classes work for students in {name}</h2>
            <p className="sec__intro">{city.online} Call it online tuition, online coaching or online training: here it means a live class with {T}.</p>
            <OnlineFeats />
          </div>
        </div>
      </Sec>
      <Sec><h2>Online physics courses for {name} students</h2><CourseCards items={rows} /></Sec>
      <Sec cls="sec--white">
        <h2>What {name} students prepare for</h2>
        <div className="prose"><p>{city.study}</p><p>{cet.blurb}<CetMore city={city} /></p></div>
      </Sec>
      <Sec>
        <h2>What an online student in {name} gets</h2>
        <Kv rows={[['Travel', 'No travel at all. The class starts at home.'],
          ['Teacher', `${T} teaches every class, from the first one to the exam.`],
          ['Doubts', 'Asked during the live class, the moment they come up.'],
          ['Practice', 'A set of problems after each topic, and regular tests.'],
          ['For parents', 'A progress report after tests.'],
          ['To join', 'A phone, tablet or laptop and a steady internet connection.']]} />
      </Sec>
      <Sec cls="sec--sky">
        <h2>Joining from across {name}</h2>
        <p className="sec__intro">Online means every area is covered. A few of them:</p>
        <Links items={[...top.map((a) => [a, areaPath(city, a)]), ['All areas in ' + name, cityPath(city)]]} />
      </Sec>
      <Sec cls="sec--white"><h2>Questions about online classes in {name}</h2><Faq faqs={faqs} /></Sec>
      <Sec>
        <h2>More for {name}</h2>
        <Links items={[['Physics teacher in ' + name, cityPath(city)], ['How online classes work', ONLINE_BASE], ['All cities', HUB]]} />
      </Sec>
      <DemoBox area={name} />
    </>
  );
}
