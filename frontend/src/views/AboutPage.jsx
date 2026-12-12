// About SR Sir.
import { CourseCards, JsonLd, Sec, StepsList } from '@/components/site/blocks';
import DemoBox from '@/components/site/DemoBox';
import Hero from '@/components/site/Hero';
import { TeacherPic, YouTubeBlock } from '@/components/site/shared';
import { cName, cOne } from '@/lib/courses';
import { ALMA, BASE_CITY, BRAND, COURSE_ORDER, GY, SINCE, SITE, T, TF } from '@/lib/data';
import { coursePath } from '@/lib/paths';
import { crumbSchema, orgSchema, pageMeta } from '@/lib/seo';
import { tx } from '@/lib/text';
import { ttl } from '@/lib/util';

const PATH = '/about-sr-sir/';
const HOME = [['Home', '/']];

export const aboutMeta = () => pageMeta({
  path: PATH,
  title: ttl([`About ${T} (${TF}), Physics Teacher from ${ALMA}`, `About ${T} (${TF}), Physics Teacher, ${ALMA}`, `About ${T} (${TF}), Physics Teacher`], [' | ' + BRAND]),
  desc: `${T} (${TF}) graduated from ${ALMA} in ${GY} and has taught physics since ${SINCE}, including IIT-JEE and NEET. He now teaches live online.`,
});

export default function AboutPage() {
  const rows = COURSE_ORDER.map((cs) => [cName(cs), cOne(cs), coursePath(cs)]);
  return (
    <>
      <JsonLd schema={[...orgSchema(), crumbSchema(HOME, 'About ' + T, PATH)]} />
      <Hero h1={`About ${T} (${TF})`} lede={tx('about_lede')} crumbs={HOME} here={'About ' + T} />
      <Sec>
        <div className="teacher">
          <TeacherPic />
          <div className="prose">
            <p>{T} is the name students use for {TF}. He graduated from {ALMA} in {GY} and began teaching physics the following year. In the {SITE.years} years since, he has taught at IIT-JEE coaching institutes in Patna and Delhi and guided {SITE.students} students to selections in IIT-JEE and NEET.</p>
            <p>Today he teaches live online from {BASE_CITY}. That lets students in Bangalore, Pune, Mumbai, Delhi and other cities attend the same classes without travelling.</p>
            <ol className="timeline">
              <li><b>{GY}</b> Graduates from {ALMA}</li>
              <li><b>{SINCE}</b> Starts teaching physics</li>
              <li><b>Today</b> Teaches Classes 9 to 12, IIT-JEE and NEET live online</li>
            </ol>
          </div>
        </div>
      </Sec>
      <Sec>
        <h2>How he teaches</h2>
        <div className="prose">
          <p>His classes follow one order every time: the concept, worked examples, the student&apos;s own attempt, a practice set and a test. Nothing is skipped to save time, because a gap in Class 11 mechanics shows up again in every chapter after it.</p>
          <p>He writes every step of a solution on the board. Students copy the method and not just the answer, and that habit is what carries into the exam hall.</p>
        </div>
        <StepsList />
      </Sec>
      <Sec>
        <h2>What he teaches</h2>
        <CourseCards items={rows} />
      </Sec>
      <Sec>
        <h2>See a class</h2>
        <YouTubeBlock />
      </Sec>
      <DemoBox />
    </>
  );
}
