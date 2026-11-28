// Building blocks shared by every page: sections, link lists, course cards, tables, questions and answers.
import Link from 'next/link';
import { STEPS } from '@/lib/data';
import { courseIcon } from './icons';

/** Internal link. Prefetch is off because pages list hundreds of links (areas, chapters). */
export function SiteLink({ href, children, ...rest }) {
  return <Link href={href} prefetch={false} {...rest}>{children}</Link>;
}

/** A full-width band of the page with the content held to the site width. */
export function Sec({ cls = '', id, children }) {
  return (
    <section className={'sec' + (cls ? ' ' + cls : '')} id={id}>
      <div className="wrap">{children}</div>
    </section>
  );
}

/** items: [[text, path], ...] */
export function Links({ items }) {
  return (
    <ul className="links">
      {items.map(([text, path]) => <li key={path + text}><SiteLink href={path}>{text}</SiteLink></li>)}
    </ul>
  );
}

export function Ticks({ items }) {
  return <ul className="ticks">{items.map((item, i) => <li key={i}>{item}</li>)}</ul>;
}

/** The five steps every class follows. */
export function StepsList({ row = true }) {
  return (
    <ol className={'steps' + (row ? ' steps--row' : '')}>
      {STEPS.map(([title, text]) => <li key={title}><h3>{title}</h3><p>{text}</p></li>)}
    </ol>
  );
}

/** items: [[name, summary, path], ...] -> a grid of course cards */
export function CourseCards({ items }) {
  return (
    <ul className="cards">
      {items.map(([name, what, path]) => {
        const { Icon, text, tone } = courseIcon(name);
        return (
          <li key={path}>
            <SiteLink className={`card card--${tone}`} href={path}>
              <span className="card__ico">{Icon ? <Icon /> : text}</span>
              <h3>{name}</h3>
              <p>{what}</p>
              <span className="card__go">See course</span>
            </SiteLink>
          </li>
        );
      })}
    </ul>
  );
}

/** A two-column table of facts. rows: [[label, value], ...] */
export function Kv({ rows, note = '' }) {
  return (
    <>
      <table className="kv">
        <tbody>{rows.map(([k, v]) => <tr key={k}><th scope="row">{k}</th><td>{v}</td></tr>)}</tbody>
      </table>
      {note ? <p className="fine">{note}</p> : null}
    </>
  );
}

/** Questions that open to show their answers. faqs: [[question, answer], ...] */
export function Faq({ faqs }) {
  return (
    <div className="faq">
      {faqs.map(([q, a], i) => <details key={i}><summary>{q}</summary><p>{a}</p></details>)}
    </div>
  );
}

export function Paras({ items }) {
  return items.map((text, i) => <p key={i}>{text}</p>);
}

/** Text with hyphenated names such as IIT-JEE kept on one line. */
export function Nb({ text }) {
  const parts = String(text).split(/([\p{L}\p{N}_]+(?:-[\p{L}\p{N}_]+)+)/u);
  return parts.map((part, i) => (i % 2 ? <span className="nb" key={i}>{part}</span> : part));
}

/** schema.org data for the page, read by search engines. */
export function JsonLd({ schema }) {
  const json = JSON.stringify({ '@context': 'https://schema.org', '@graph': schema }).replace(/</g, '\\u003c');
  return <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: json }} />;
}

/** Formula text comes from the notes data and carries its own <sub>/<sup> markup. */
export function Formula({ html }) {
  return <dd dangerouslySetInnerHTML={{ __html: html }} />;
}

export function FormulaList({ formulas }) {
  return formulas.map(([name, html]) => <div key={name}><dt>{name}</dt><Formula html={html} /></div>);
}
