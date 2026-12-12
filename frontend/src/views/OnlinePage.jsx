// "Online physics classes": how the live classes work.
import { CourseCards, Faq, JsonLd, Links, Sec, StepsList, Ticks } from '@/components/site/blocks';
import DemoBox from '@/components/site/DemoBox';
import Hero from '@/components/site/Hero';
import { OnlineFeats } from '@/components/site/shared';
import { cName, cOne } from '@/lib/courses';
import { ALMA, BRAND, CITIES, COURSE_ORDER, T, TF } from '@/lib/data';
import { FEES_FAQ, ONLINE_FAQS, demoFaq } from '@/lib/faqs';
import { coursePath, onlineCityPath } from '@/lib/paths';
import { crumbSchema, faqSchema, pageMeta, serviceSchema } from '@/lib/seo';
import { tx } from '@/lib/text';
import { ttl } from '@/lib/util';

const PATH = '/online-physics-classes/';
const HOME = [['Home', '/']];

export const onlineMeta = () => pageMeta({
  path: PATH,
  title: ttl([`Live Online Physics Classes with ${T}: 9–12, JEE & NEET`, 'Live Online Physics Classes: 9–12, JEE & NEET'], [' | ' + BRAND]),
  desc: `Live online physics classes with ${T} (${TF}) of ${ALMA} for Classes 9 to 12, IIT-JEE and NEET. Join from any city and ask doubts in class. Book a demo.`,
});

export default function OnlinePage() {
  const lede = tx('online_lede');
  const faqs = [...ONLINE_FAQS, FEES_FAQ, demoFaq()];
  const rows = COURSE_ORDER.map((cs) => [cName(cs), cOne(cs), coursePath(cs)]);
  return (
    <>
      <JsonLd schema={[serviceSchema('Live online physics classes', lede, PATH, 'India'), crumbSchema(HOME, 'Online classes', PATH), faqSchema(faqs)]} />
      <Hero h1={tx('online_h1')} lede={lede} board="pendulum" crumbs={HOME} here="Online classes" />
      <Sec cls="sec--sky">
        <div className="split">
          <img className="split__art" src="/assets/img/online-class.svg" width="520" height="340"
            alt="Illustration of a live online physics class on a laptop and a phone, with the teacher at the board and a student asking a doubt" />
          <div>
            <span className="live">Live class</span>
            <h2>What an online class looks like</h2>
            <p className="sec__intro">The board, the teacher and your doubts, on the screen you already own.</p>
            <OnlineFeats />
          </div>
        </div>
      </Sec>
      <Sec>
        <h2>How every online class runs</h2>
        <p className="sec__intro">The order is the same each time, so students know what to expect.</p>
        <StepsList />
      </Sec>
      <Sec cls="sec--white">
        <div className="split split--rev">
          <img className="split__art" src="/assets/img/student-live.svg" width="460" height="340" loading="lazy"
            alt="Illustration of a student with headphones attending the class on a laptop" />
          <div>
            <h2>What you need to join</h2>
            <Ticks items={['A phone, tablet or laptop', 'A steady internet connection', 'A notebook and a pen, because physics is learnt by writing',
              'A quiet corner for the length of the class', 'Earphones, if the house is noisy']} />
          </div>
        </div>
      </Sec>
      <Sec>
        <h2>Courses taught online</h2>
        <CourseCards items={rows} />
      </Sec>
      <Sec cls="sec--sky">
        <h2>Online classes in your city</h2>
        <p className="sec__intro">Each city page covers the boards and entrance exams students there prepare for.</p>
        <Links items={CITIES.map((c) => ['Online classes in ' + c.name, onlineCityPath(c)])} />
      </Sec>
      <Sec cls="sec--white">
        <h2>Questions about online classes</h2>
        <Faq faqs={faqs} />
      </Sec>
      <DemoBox />
    </>
  );
}
