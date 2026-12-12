// The demo-class section at the foot of most pages: the form on the left, what to expect on the right.
import { DEMO, PHONE, SITE, T, TEL } from '@/lib/data';
import { tx } from '@/lib/text';
import { Sec } from './blocks';
import DemoForm from './DemoForm';

const COURSE_OPTIONS = ['Class 9', 'Class 10', 'Class 11', 'Class 12', 'IIT-JEE', 'NEET', 'Olympiad', 'Class 12 board exam',
  'Foundation (Classes 8 to 10)', 'B.Tech', 'Other'];

/** area and course pre-fill the form on city and course pages. */
export default function DemoBox({ area = '', course = '', heading, sub }) {
  const options = course && !COURSE_OPTIONS.includes(course) ? [course, ...COURSE_OPTIONS] : COURSE_OPTIONS;
  const fine = `Your details are sent to ${T}'s team so they can call you back, and the button opens WhatsApp with them filled in.`;
  return (
    <Sec id="book">
      <div className="book">
        <div className="book__main">
          <h2>{heading || DEMO}</h2>
          <p>{sub || tx('demo_sub')}</p>
          <DemoForm whatsapp={SITE.whatsapp} phone={PHONE} tel={TEL} options={options} course={course} area={area} fine={fine} />
        </div>
        <aside className="book__side">
          <img src="/assets/img/avatar-student.svg" alt="Illustration of a student" width="88" height="88" loading="lazy" />
          <h3>What happens in a demo class</h3>
          <ol>
            <li>You join from home on a phone or laptop.</li>
            <li>{T} teaches one topic at the student&apos;s level.</li>
            <li>The student asks doubts.</li>
            <li>You decide afterwards.</li>
          </ol>
        </aside>
      </div>
    </Sec>
  );
}
