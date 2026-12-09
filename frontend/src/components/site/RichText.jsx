// Turns a blog post's text into the page. Posts are written in plain text with a few marks:
//
//   ## Heading            ### Smaller heading
//   - a point             1. a numbered step
//   > a tip or note       $$ a formula on its own line
//   **bold**  *italic*    [link text](/courses/neet-physics/)
//
// A blank line starts a new paragraph. HTML typed into a post is shown as text, never run.
import { SiteLink } from './blocks';

function link(text, href, key) {
  if (href.startsWith('/')) return <SiteLink href={href} key={key}>{text}</SiteLink>;
  if (/^(https?:\/\/|mailto:|tel:)/.test(href)) return <a href={href} rel="noopener" key={key}>{text}</a>;
  return text;
}

function inline(text) {
  const out = [];
  const marks = /\*\*([^*]+)\*\*|\*([^*\s][^*]*)\*|\[([^\]]+)\]\(([^)\s]+)\)/g;
  let last = 0;
  let m;
  while ((m = marks.exec(text))) {
    if (m.index > last) out.push(text.slice(last, m.index));
    if (m[1] !== undefined) out.push(<strong key={m.index}>{m[1]}</strong>);
    else if (m[2] !== undefined) out.push(<em key={m.index}>{m[2]}</em>);
    else out.push(link(m[3], m[4], m.index));
    last = marks.lastIndex;
  }
  if (last < text.length) out.push(text.slice(last));
  return out;
}

/** Group the lines of a post into blocks: headings, paragraphs, lists, notes and formulas. */
function blocks(body) {
  const out = [];
  let para = [];
  const flush = () => { if (para.length) { out.push({ type: 'p', text: para.join(' ') }); para = []; } };
  const close = () => { if (out.length) out[out.length - 1].open = false; };
  const push = (type, item) => {
    flush();
    const prev = out[out.length - 1];
    if (prev && prev.type === type && prev.open) prev.items.push(item);
    else out.push({ type, items: [item], open: true });
  };
  for (const raw of String(body || '').split('\n')) {
    const line = raw.trim();
    let m;
    if (!line) { flush(); close(); }
    else if ((m = line.match(/^###\s+(.*)/))) { flush(); close(); out.push({ type: 'h3', text: m[1] }); }
    else if ((m = line.match(/^##\s+(.*)/))) { flush(); close(); out.push({ type: 'h2', text: m[1] }); }
    else if ((m = line.match(/^[-•]\s+(.*)/))) push('ul', m[1]);
    else if ((m = line.match(/^\d+[.)]\s+(.*)/))) push('ol', m[1]);
    else if ((m = line.match(/^>\s*(.*)/))) push('note', m[1]);
    else if ((m = line.match(/^\$\$\s*(.*)/))) push('formula', m[1]);
    else { close(); para.push(line); }
  }
  flush();
  return out;
}

export default function RichText({ body }) {
  return blocks(body).map((b, i) => {
    if (b.type === 'h2') return <h2 key={i}>{inline(b.text)}</h2>;
    if (b.type === 'h3') return <h3 key={i}>{inline(b.text)}</h3>;
    if (b.type === 'ul') return <ul key={i}>{b.items.map((t, k) => <li key={k}>{inline(t)}</li>)}</ul>;
    if (b.type === 'ol') return <ol key={i}>{b.items.map((t, k) => <li key={k}>{inline(t)}</li>)}</ol>;
    if (b.type === 'note') return <blockquote className="tip" key={i}>{b.items.map((t, k) => <p key={k}>{inline(t)}</p>)}</blockquote>;
    if (b.type === 'formula') return <div className="formulas" key={i}>{b.items.map((t, k) => <p key={k}>{t}</p>)}</div>;
    return <p key={i}>{inline(b.text)}</p>;
  });
}
