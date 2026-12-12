// The small pages: videos, contact, questions and answers, privacy, terms and the HTML sitemap.
import { Faq, JsonLd, Kv, Links, Sec } from '@/components/site/blocks';
import DemoBox from '@/components/site/DemoBox';
import Hero from '@/components/site/Hero';
import { ChatBubbleIcon, PhoneIcon } from '@/components/site/icons';
import { YouTubeBlock } from '@/components/site/shared';
import { cName } from '@/lib/courses';
import { BASE_CITY, BRAND, CITIES, COURSE_ORDER, GA_ID, GENERAL_FAQS, PHONE, POSTS, SITE, T, TEL, TF, WA } from '@/lib/data';
import { cityPath, coursePath, notesClassPath, onlineCityPath } from '@/lib/paths';
import { crumbSchema, faqSchema, orgSchema, pageMeta } from '@/lib/seo';
import { ttl } from '@/lib/util';

const HOME = [['Home', '/']];
const MailLink = () => <a href={'mailto:' + SITE.email}>{SITE.email}</a>;

// ------------------------------------------------------------------ videos
export const videosMeta = () => pageMeta({
  path: '/videos/', title: `Physics Video Classes by ${T} on YouTube | ${BRAND}`,
  desc: `Watch free physics lessons from ${T} (${TF}) on YouTube, for Class 11, Class 12, IIT-JEE and NEET.`,
});

export function VideosPage() {
  return (
    <>
      <JsonLd schema={[crumbSchema(HOME, 'Videos', '/videos/')]} />
      <Hero h1="Physics classes on YouTube" lede={`Free lessons from ${T}. Watch before you book a demo, or use them to revise.`} crumbs={HOME} here="Videos" />
      <Sec><YouTubeBlock /></Sec>
      <DemoBox />
    </>
  );
}

// ------------------------------------------------------------------ contact
export const contactMeta = () => pageMeta({
  path: '/contact/', title: `Contact ${T}: Phone, WhatsApp and Email | ${BRAND}`,
  desc: `Call or WhatsApp ${PHONE} to book a demo physics class with ${T} (${TF}) or to ask about fees and batches.`,
});

export function ContactPage() {
  const rows = [['Phone', PHONE], ['WhatsApp', PHONE], ['Email', SITE.email],
    ['Based in', SITE.show_address ? SITE.address_lines.join(', ') : BASE_CITY + ', Bihar'],
    ['Classes', 'Live online, for students anywhere in India']];
  return (
    <>
      <JsonLd schema={[...orgSchema(), crumbSchema(HOME, 'Contact', '/contact/')]} />
      <Hero h1={`Contact ${T}`} lede="Call or WhatsApp to ask about classes, fees and batch timings, or to book a demo." buttons={false} crumbs={HOME} here="Contact" />
      <Sec>
        <Kv rows={rows} />
        <div className="btns mt">
          <a className="btn btn--go" href={WA} rel="noopener"><ChatBubbleIcon />WhatsApp {T}</a>
          <a className="btn btn--line" href={TEL}><PhoneIcon />Call {PHONE}</a>
          <a className="btn btn--line" href={'mailto:' + SITE.email}>Email</a>
        </div>
      </Sec>
      <DemoBox />
    </>
  );
}

// ------------------------------------------------------------------ questions and answers
export const faqMeta = () => pageMeta({
  path: '/faq/', title: ttl(`FAQ: ${T}'s Online Physics Classes`, [' | ' + BRAND]),
  desc: `Answers about ${T}'s live online physics classes: who teaches, which classes and exams, fees, demo classes and progress reports.`,
});

export function FaqPage() {
  return (
    <>
      <JsonLd schema={[crumbSchema(HOME, 'Questions and answers', '/faq/'), faqSchema(GENERAL_FAQS)]} />
      <Hero h1="Questions and answers" lede="What parents and students usually ask before joining." crumbs={HOME} here="Questions and answers" />
      <Sec><Faq faqs={GENERAL_FAQS} /></Sec>
      <DemoBox />
    </>
  );
}

// ------------------------------------------------------------------ privacy
export const privacyMeta = () => pageMeta({
  path: '/privacy/', title: `Privacy Policy | ${BRAND}`, desc: `What the ${BRAND} website collects and how the details you send are used.`,
});

export function PrivacyPage() {
  return (
    <>
      <JsonLd schema={[crumbSchema(HOME, 'Privacy', '/privacy/')]} />
      <Hero h1="Privacy" lede="What this website collects, and what it does not." buttons={false} crumbs={HOME} here="Privacy" />
      <Sec>
        <div className="prose">
          <h2>What you send us</h2>
          <p>When you fill in the demo form, the name, phone number, class and area you enter are saved so that {T}&apos;s team can call you back. The form also opens WhatsApp on your device with the same details typed into a message. If you call, message or email, we receive your name, phone number and whatever you choose to tell us.</p>
          <h2>How it is used</h2>
          <p>Only to reply to you and to arrange classes. It is not sold or passed to anyone for marketing.</p>
          {GA_ID ? (
            <>
              <h2>Analytics</h2>
              <p>This site uses Google Analytics to count visits and see which pages are read. Google sets cookies for this purpose.</p>
            </>
          ) : (
            <>
              <h2>Cookies and tracking</h2>
              <p>This website sets no cookies of its own and runs no analytics or advertising trackers.</p>
            </>
          )}
          <h2>YouTube</h2>
          <p>Video players on this site load from YouTube only when you press play. From that point YouTube&apos;s own privacy policy applies.</p>
          <h2>Questions</h2>
          <p>Call {PHONE} or write to <MailLink />.</p>
        </div>
      </Sec>
    </>
  );
}

// ------------------------------------------------------------------ terms
export const termsMeta = () => pageMeta({
  path: '/terms/', title: `Terms of Use | ${BRAND}`, desc: `Terms for using the ${BRAND} website, its free physics notes and the demo class request form.`,
});

export function TermsPage() {
  return (
    <>
      <JsonLd schema={[crumbSchema(HOME, 'Terms', '/terms/')]} />
      <Hero h1="Terms of use" lede={`The short version: this site describes ${T}'s classes and offers free notes.`} buttons={false} crumbs={HOME} here="Terms" />
      <Sec>
        <div className="prose">
          <h2>Classes</h2>
          <p>Course details on this site are a general description. Fees, batch timings and the exact plan for a student are confirmed directly with {T} before joining.</p>
          <h2>Notes and formulas</h2>
          <p>The chapter notes are free study aids. They are checked with care, but always confirm formulas and syllabus details against your textbook.</p>
          <h2>Exam information</h2>
          <p>Exam patterns, marks and syllabi are changed by the boards and testing agencies from time to time. Check the official bulletin before relying on any figure given here.</p>
          <h2>Content</h2>
          <p>Text and diagrams on this site belong to {BRAND}. You may share links freely; please do not republish the pages.</p>
          <h2>Contact</h2>
          <p>Call {PHONE} or write to <MailLink />.</p>
        </div>
      </Sec>
    </>
  );
}

// ------------------------------------------------------------------ sitemap (the page for people; the XML ones are made after the build)
export const sitemapMeta = () => pageMeta({
  path: '/sitemap/', title: `Sitemap: Courses, Notes and City Pages | ${BRAND}`, desc: `All main sections of ${BRAND}: courses, chapter notes and city pages.`,
});

export function SitemapPage() {
  const core = [['Home', '/'], ['Online classes', '/online-physics-classes/'], ['About ' + T, '/about-sr-sir/'], ['Videos', '/videos/'],
    ['Questions and answers', '/faq/'], ['Contact', '/contact/'], ['Privacy', '/privacy/'], ['Terms', '/terms/']];
  return (
    <>
      <JsonLd schema={[crumbSchema(HOME, 'Sitemap', '/sitemap/')]} />
      <Hero h1="Sitemap" lede="Every main section of the site. Each city page lists its own areas." buttons={false} crumbs={HOME} here="Sitemap" />
      <Sec>
        <h2>Main pages</h2>
        <Links items={core} />
        <h2 className="chapters-h">Courses</h2>
        <Links items={[['All courses', '/courses/'], ...COURSE_ORDER.map((cs) => [cName(cs), coursePath(cs)])]} />
        <h2 className="chapters-h">Chapter notes</h2>
        <Links items={[['All notes', '/physics-notes/'], ...[9, 10, 11, 12].map((k) => [`Class ${k} notes`, notesClassPath(k)])]} />
        {POSTS.length ? (
          <>
            <h2 className="chapters-h">Blog</h2>
            <Links items={[['All blog posts', '/blog/'], ...POSTS.map((p) => [p.title, `/blog/${p.slug}/`])]} />
          </>
        ) : null}
        <h2 className="chapters-h">Cities</h2>
        <Links items={[['All cities', '/physics-teacher-near-me/'], ...CITIES.map((c) => ['Physics teacher in ' + c.name, cityPath(c)]),
          ...CITIES.map((c) => ['Online classes in ' + c.name, onlineCityPath(c)])]} />
      </Sec>
    </>
  );
}
