// Home page.
import { CourseCards, Faq, FormulaList, JsonLd, Links, Sec, SiteLink, StepsList, Ticks } from '@/components/site/blocks';
import DemoBox from '@/components/site/DemoBox';
import Hero from '@/components/site/Hero';
import { ICONS } from '@/components/site/icons';
import { OnlineFeats, TeacherPic, YouTubeBlock } from '@/components/site/shared';
import Simulator from '@/components/site/Simulator';
import Stat from '@/components/site/Stat';
import { SIM } from '@/lib/config';
import { cName, cOne } from '@/lib/courses';
import { ALMA, BASE_CITY, CHAPTERS, CITIES, CITY, COURSE_ORDER, FOCUS_ORDER, GENERAL_FAQS, GY, N_CITIES, POSTS, SITE, T, TF } from '@/lib/data';
import { areaPath, cityPath, coursePath, notesClassPath } from '@/lib/paths';
import { faqSchema, orgSchema, pageMeta } from '@/lib/seo';
import { tx } from '@/lib/text';
import { PostCards } from './BlogPages';

export const homeMeta = () => pageMeta({ path: '/', title: tx('home_title'), desc: tx('home_desc') });

const EXAMS_TAUGHT = ['JEE Main', 'JEE Advanced', 'NEET', 'Olympiad (NSEP)', 'CBSE', 'ISC', 'State boards', 'MHT-CET', 'KCET', 'CUET'];
const digits = (s) => String(s).replace(/\D/g, '');

export default function HomePage() {
  const rows = COURSE_ORDER.map((cs) => [cName(cs), cOne(cs), coursePath(cs)]);
  const feats = [
    ['video', 'Live online classes', `Taught live by ${T}, with doubts taken as they come up.`],
    ['cap', 'Full syllabus coverage', 'Every chapter in order, from the basics up to exam level.'],
    ['list', 'Practice sets', 'A set of problems after each topic, so the method sticks.'],
    ['chat', 'Mentor support', 'Guidance on what to study next and how to fix weak areas.'],
    ['chart', 'Progress reports', 'Regular tests, with a report shared with parents.'],
    ['₹', 'Affordable fees', 'Call or WhatsApp for the fee for your class.'],
  ];
  const rest = CITIES.filter((c) => !FOCUS_ORDER.includes(c.slug)).map((c) => [c.name, cityPath(c)]);
  const sample = CHAPTERS.find((c) => c.slug === 'motion-in-a-plane') || CHAPTERS[0];
  const faqs = GENERAL_FAQS.slice(0, 5);

  return (
    <>
      <JsonLd schema={[...orgSchema(), faqSchema(faqs)]} />
      <Hero h1={tx('home_h1')} lede={tx('home_lede')} board="projectile" facts
        guideAlt="Illustration of a physics teacher explaining a problem at the blackboard" />

      <div className="exams">
        <div className="wrap"><b>Classes for</b>{EXAMS_TAUGHT.map((e) => <span key={e}>{e}</span>)}</div>
      </div>

      <section className="stats" aria-label="At a glance">
        <div className="wrap">
          <ul>
            <Stat value={Number(digits(SITE.years))} suffix="+" text={SITE.years} label="years of teaching physics" />
            <Stat value={Number(digits(SITE.students))} suffix="+" text={SITE.students} label="students guided to IIT-JEE and NEET" />
            <Stat value={COURSE_ORDER.length} label="courses, from Class 8 to B.Tech" />
            <Stat value={CHAPTERS.length} label="chapters of free notes on this site" />
          </ul>
        </div>
      </section>

      <Sec cls="sec--sky">
        <div className="split">
          <img className="split__art" src="/assets/img/online-class.svg" width="520" height="340"
            alt="Illustration of a live online physics class on a laptop and a phone, with the teacher at the board and a student asking a doubt" />
          <div>
            <span className="live">Live class</span>
            <h2>Live online classes, wherever you live</h2>
            <p className="sec__intro">The board, the teacher and your doubts, on the screen you already own.</p>
            <OnlineFeats n={4} />
            <p className="mt"><SiteLink className="btn btn--line" href="/online-physics-classes/">How online classes work</SiteLink></p>
          </div>
        </div>
      </Sec>

      <Sec>
        <h2>Choose your class</h2>
        <p className="sec__intro">Every course is taught live by {T}. Pick the class or exam you are preparing for.</p>
        <CourseCards items={rows} />
      </Sec>

      <Sec cls="sec--white">
        <div className="split">
          <img className="split__art" src="/assets/img/student-live.svg" width="460" height="340" loading="lazy"
            alt="Illustration of a student with headphones attending a live online physics class and asking a doubt" />
          <div>
            <h2>What every student gets</h2>
            <p className="sec__intro">The same six things in every course, whichever class you join.</p>
            <ul className="feat">
              {feats.map(([icon, title, text]) => {
                const Icon = ICONS[icon];
                return <li key={title}><i>{Icon ? <Icon /> : icon}</i><b>{title}</b><span>{text}</span></li>;
              })}
            </ul>
          </div>
        </div>
      </Sec>

      <Sec cls="sec--navy">
        <h2>Try a little physics</h2>
        <p className="sec__intro">Change the angle and the speed, then throw the ball. This is the first kind of problem Class 11 mechanics asks.</p>
        <Simulator sim={SIM} />
      </Sec>

      <Sec>
        <h2>How every class runs</h2>
        <p className="sec__intro">Physics is learnt by solving, so each class moves from watching to doing.</p>
        <StepsList />
      </Sec>

      <Sec cls="sec--mint">
        <h2>For students and for parents</h2>
        <div className="duo">
          <div className="card">
            <img src="/assets/img/avatar-student.svg" alt="Illustration of a student" width="88" height="88" loading="lazy" />
            <div><h3>For students</h3>
              <Ticks items={['Live classes where you can stop and ask', 'Numericals solved step by step on the board', 'A practice set after every topic']} />
            </div>
          </div>
          <div className="card">
            <img src="/assets/img/avatar-parent.svg" alt="Illustration of a parent" width="88" height="88" loading="lazy" />
            <div><h3>For parents</h3>
              <Ticks items={['Regular tests and a progress report', 'One teacher from the first class to the exam', `Speak to ${T} directly on call or WhatsApp`]} />
            </div>
          </div>
        </div>
      </Sec>

      <Sec cls="sec--white">
        <h2>Who is {T}?</h2>
        <div className="teacher">
          <TeacherPic />
          <div className="prose">
            <p>{T} is the name students use for {TF}. He graduated from {ALMA} in {GY} and started teaching physics the next year. Since then he has taught at IIT-JEE coaching institutes in Patna and Delhi and guided {SITE.students} students to selections in IIT-JEE and NEET.</p>
            <p>He now teaches live online from {BASE_CITY}, so a student in Bangalore, Pune, Mumbai or Delhi can attend the same class without travelling.</p>
            <div className="btns">
              <SiteLink className="btn btn--line" href="/about-sr-sir/">More about {T}</SiteLink>
              <a className="btn btn--line" href={SITE.youtube} rel="noopener">His YouTube channel</a>
            </div>
          </div>
        </div>
      </Sec>

      <Sec>
        <h2>Watch him teach before you decide</h2>
        <YouTubeBlock />
      </Sec>

      <Sec cls="sec--sky">
        <h2>Join from any city</h2>
        <p className="sec__intro">Classes are online, so where you live does not limit you. Each city page explains the boards and entrance exams students there prepare for.</p>
        <div className="citycards">
          {FOCUS_ORDER.map((slug) => {
            const c = CITY[slug];
            const top = c.zones.flatMap((z) => z.areas.slice(0, 2)).slice(0, 8);
            return (
              <div className="citycard" key={slug}>
                <h3><SiteLink href={cityPath(c)}>Physics teacher in {c.name}</SiteLink></h3>
                <p>{c.online}</p>
                <Links items={[...top.map((a) => [a, areaPath(c, a)]), ['All areas in ' + c.name, cityPath(c)]]} />
              </div>
            );
          })}
        </div>
        <h3 className="chapters-h">Also in</h3>
        <Links items={[...rest, [`All ${N_CITIES} cities`, '/physics-teacher-near-me/']]} />
      </Sec>

      <Sec>
        <div className="split">
          <aside className="note" aria-label="Sample formula sheet">
            <h3>{sample.name}, Class 11</h3>
            <dl><FormulaList formulas={sample.formulas.slice(0, 3)} /></dl>
          </aside>
          <div>
            <h2>Free chapter notes</h2>
            <p className="sec__intro">Key topics, a formula sheet and the mistakes to avoid for every physics chapter from Class 9 to Class 12. No sign-up.</p>
            <Links items={[9, 10, 11, 12].map((k) => [`Class ${k} physics notes`, notesClassPath(k)])} />
          </div>
        </div>
      </Sec>

      {POSTS.length ? (
        <Sec cls="sec--sky">
          <h2>From the blog</h2>
          <p className="sec__intro">Study methods, exam advice and the ideas students ask about most.</p>
          <PostCards posts={POSTS.slice(0, 3)} />
          <p className="mt"><SiteLink className="btn btn--line" href="/blog/">All blog posts</SiteLink></p>
        </Sec>
      ) : null}

      <Sec cls="sec--white">
        <h2>Questions parents and students ask</h2>
        <Faq faqs={faqs} />
        <p className="fine"><SiteLink href="/faq/">All questions and answers</SiteLink></p>
      </Sec>

      <DemoBox />
    </>
  );
}
