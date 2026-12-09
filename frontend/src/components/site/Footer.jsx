import { ALMA, BASE_CITY, BRAND, CITIES, PHONE, SITE, T, TEL, TF } from '@/lib/data';
import { cityPath, courseExists } from '@/lib/paths';
import { SiteLink } from './blocks';

const FOOT_COURSES = [['Class 11 Physics', 'class-11-physics'], ['Class 12 Physics', 'class-12-physics'], ['IIT-JEE Physics', 'iit-jee-physics'],
  ['NEET Physics', 'neet-physics'], ['Board Exam Physics', 'board-exam-physics']];
const FOOT_MORE = [['Online classes', '/online-physics-classes/'], ['Chapter notes', '/physics-notes/'], ['Blog', '/blog/'], ['Videos', '/videos/'],
  ['About SR Sir', '/about-sr-sir/'], ['Questions and answers', '/faq/'], ['Contact', '/contact/'], ['Privacy', '/privacy/'],
  ['Terms', '/terms/'], ['Sitemap', '/sitemap/']];

function Column({ title, items }) {
  return (
    <div>
      <h2>{title}</h2>
      <ul>{items.map(([name, path]) => <li key={path}><SiteLink href={path}>{name}</SiteLink></li>)}</ul>
    </div>
  );
}

export default function Footer() {
  const courses = FOOT_COURSES.filter(([, key]) => courseExists(key)).map(([name, key]) => [name, `/courses/${key}/`]);
  const cities = CITIES.slice(0, 4).map((c) => ['Physics teacher in ' + c.name, cityPath(c)]);
  return (
    <footer className="foot">
      <div className="wrap">
        <div className="foot__grid">
          <div className="foot__brand">
            <b>{BRAND}</b>
            <p>Live online physics classes with {T} ({TF}), {ALMA}.</p>
            <p><a href={TEL}>{PHONE}</a><br /><a href={'mailto:' + SITE.email}>{SITE.email}</a></p>
            <p>Based in {BASE_CITY}, Bihar. Classes are online, across India.</p>
          </div>
          <Column title="Courses" items={[...courses, ['All courses', '/courses/']]} />
          <Column title="Cities" items={[...cities, ['All cities', '/physics-teacher-near-me/']]} />
          <Column title="More" items={FOOT_MORE} />
        </div>
        <div className="foot__base">
          <span>© {new Date().getFullYear()} {BRAND}</span>
          <span>Exam patterns change. Check the official bulletin before you rely on any figure here.</span>
        </div>
      </div>
    </footer>
  );
}
