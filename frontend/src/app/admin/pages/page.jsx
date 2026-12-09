'use client';
// A searchable list of every page that is on the website right now (written by the build to /admin/pages.json).
import { useEffect, useMemo, useState } from 'react';

const TYPES = [['', 'All pages'], ['main', 'Main pages'], ['course', 'Courses'], ['notes', 'Chapter notes'], ['blog', 'Blog'], ['city', 'Cities'],
  ['city-course', 'Course in a city'], ['area', 'Areas'], ['area-course', 'Course in an area']];

function typeOf(path) {
  const parts = path.split('/').filter(Boolean);
  if (parts[0] === 'courses') return 'course';
  if (parts[0] === 'physics-notes') return 'notes';
  if (parts[0] === 'blog') return 'blog';
  if (!parts[0] || !/^(physics-teacher-in-|online-physics-classes-in-)/.test(parts[0])) return parts[0] === 'physics-teacher-near-me' ? 'city' : 'main';
  if (parts.length === 1) return 'city';
  if (parts.length === 3) return 'area-course';
  return /-physics$/.test(parts[1]) ? 'city-course' : 'area';
}

export default function PagesPage() {
  const [pages, setPages] = useState(null);
  const [q, setQ] = useState('');
  const [type, setType] = useState('');
  useEffect(() => {
    fetch('/admin/pages.json').then((r) => r.json()).then((rows) => setPages(rows.map(([path, title, noindex]) => ({ path, title, noindex, type: typeOf(path) }))))
      .catch(() => setPages([]));
  }, []);

  const found = useMemo(() => {
    if (!pages) return [];
    const words = q.toLowerCase().split(/\s+/).filter(Boolean);
    return pages.filter((p) => (!type || p.type === type) && words.every((w) => (p.title + ' ' + p.path).toLowerCase().includes(w)));
  }, [pages, q, type]);

  if (!pages) return <><h1>All pages</h1><p className="muted">Loading…</p></>;
  return (
    <>
      <h1>All pages</h1>
      <p className="lede">{pages.length} pages are on the website. Type a city, an area or a course to find a page, then open it.</p>
      <div className="filters">
        <div className="f"><label htmlFor="pq">Search</label><input id="pq" value={q} onChange={(e) => setQ(e.target.value)} placeholder="For example: kothrud neet" /></div>
        <div className="f"><label htmlFor="pt">Type of page</label>
          <select id="pt" value={type} onChange={(e) => setType(e.target.value)}>{TYPES.map(([key, label]) => <option key={key} value={key}>{label}</option>)}</select>
        </div>
      </div>
      <p className="muted">{found.length} found{found.length > 200 ? ', showing the first 200' : ''}.</p>
      <div className="card">
        <table className="table">
          <thead><tr><th>Page title</th><th>Address</th></tr></thead>
          <tbody>
            {found.slice(0, 200).map((p) => (
              <tr key={p.path}>
                <td><a href={p.path} target="_blank" rel="noopener">{p.title}</a>{p.noindex ? <> <span className="tag tag--closed">hidden from Google</span></> : null}</td>
                <td className="muted">{p.path}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}
