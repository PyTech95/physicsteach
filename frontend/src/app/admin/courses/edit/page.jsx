'use client';
// Add a course, or edit one: /admin/courses/edit/?key=neet-physics  (no key = a new course)
import Link from 'next/link';
import { useRouter, useSearchParams } from 'next/navigation';
import { Suspense, useEffect, useState } from 'react';
import { useAdmin } from '@/components/admin/AdminShell';
import { api } from '@/components/admin/api';
import { Area, Check, FaqEditor, Field, Messages, lines, paragraphs } from '@/components/admin/fields';

const BLANK = { name: '', label: '', one: '', intro: [], plan: [], facts: [], faqs: [], classes: [], board: 'projectile',
  custom: true, hidden: false, city_pages: false, area_focus: false, area_other: false, area_capable: false };

const toForm = (c) => ({ ...c, introText: c.intro.join('\n\n'), planText: c.plan.join('\n'), factsText: c.facts.map((f) => f.join(': ')).join('\n') });

function Editor() {
  const key = useSearchParams().get('key');
  const router = useRouter();
  const { refreshPublish } = useAdmin();
  const [c, setC] = useState(null);
  const [boards, setBoards] = useState({});
  const [errors, setErrors] = useState([]);

  useEffect(() => {
    if (key) api('/admin/courses/' + key).then((d) => { setC(toForm(d.course)); setBoards(d.boards); }).catch((err) => setErrors(err.errors));
    else api('/admin/courses').then((d) => { setC(toForm(BLANK)); setBoards(d.boards); }).catch((err) => setErrors(err.errors));
  }, [key]);

  const set = (field) => (value) => setC((cur) => ({ ...cur, [field]: value }));

  async function run(action) {
    try {
      await action();
      refreshPublish();
      router.push('/admin/courses/');
    } catch (err) {
      setErrors(err.errors);
      window.scrollTo(0, 0);
    }
  }

  function submit(e) {
    e.preventDefault();
    const facts = lines(c.factsText).filter((row) => row.includes(':')).map((row) => [row.slice(0, row.indexOf(':')).trim(), row.slice(row.indexOf(':') + 1).trim()]);
    const body = { name: c.name, label: c.label, one: c.one, intro: paragraphs(c.introText), plan: lines(c.planText), facts, faqs: c.faqs,
      hidden: c.hidden, city_pages: c.city_pages, area_focus: c.area_focus, area_other: c.area_other, board: c.board, classes: c.classes };
    run(() => (key ? api('/admin/courses/' + key, { method: 'PUT', body }) : api('/admin/courses', { method: 'POST', body })));
  }

  if (!c) return <><h1>{key ? 'Course' : 'Add a course'}</h1><Messages errors={errors} /><p className="muted">Loading…</p></>;
  const short = c.label || c.name || 'Course';
  return (
    <>
      <p className="crumbs"><Link href="/admin/courses/">Courses</Link> /</p>
      <h1>{key ? c.name : 'Add a course'}</h1>
      <Messages errors={errors} />
      <form className="stack" onSubmit={submit}>
        <section className="card stack">
          <h2>Text</h2>
          <div className="grid2">
            <Field label="Course name" value={c.name} onChange={set('name')} required hint="For example: Class 8 Physics" />
            {c.custom ? <Field label="Short name" value={c.label} onChange={set('label')} hint="Used in headings such as “Class 8 physics teacher in Pune”. For example: Class 8" /> : null}
          </div>
          <Area label="One-line summary" value={c.one} onChange={set('one')} rows={2} hint="Shown on the course card and under the heading." />
          <Area label="About the course" value={c.introText} onChange={set('introText')} rows={8} hint="Leave an empty line between paragraphs." />
          <Area label="How it is taught (points)" value={c.planText} onChange={set('planText')} rows={5} hint="One point on each line." />
          <Area label="At a glance" value={c.factsText} onChange={set('factsText')} rows={4} hint="One on each line, as  Label: detail.  For example  Mode: Live online classes" />
        </section>
        {c.custom ? (
          <section className="card stack">
            <h2>Syllabus and worked example</h2>
            <fieldset className="checks">
              <legend>Chapter notes to link (optional)</legend>
              {[9, 10, 11, 12].map((n) => (
                <label className="check check--inline" key={n}>
                  <input type="checkbox" checked={c.classes.includes(n)}
                    onChange={(e) => set('classes')(e.target.checked ? [...c.classes, n].sort((a, b) => a - b) : c.classes.filter((x) => x !== n))} />
                  <span>Class {n}</span>
                </label>
              ))}
            </fieldset>
            <div className="f">
              <label htmlFor="board">Worked example on the blackboard</label>
              <select id="board" value={c.board} onChange={(e) => set('board')(e.target.value)}>
                {Object.entries(boards).map(([id, q]) => <option key={id} value={id}>{q.length > 90 ? q.slice(0, 90) + '…' : q}</option>)}
              </select>
            </div>
          </section>
        ) : null}
        <section className="card stack">
          <h2>Questions about this course</h2>
          <FaqEditor value={c.faqs} onChange={set('faqs')} />
        </section>
        <section className="card stack">
          <h2>Pages</h2>
          <Check label="Show this course on the website" hint="Switch off to remove the course and all of its pages." checked={!c.hidden} onChange={(on) => set('hidden')(!on)} />
          <Check label="One page for every city" hint={`For example “${short} physics teacher in Pune”.`} checked={c.city_pages} onChange={set('city_pages')} />
          {c.area_capable ? (
            <>
              <Check label="One page for every area of the main cities" hint="The main cities are the ones marked “main city” under Cities and areas." checked={c.area_focus} onChange={set('area_focus')} />
              <Check label="One page for every area of the other cities" hint="Adds many pages. Add them in steps so Google can keep up." checked={c.area_other} onChange={set('area_other')} />
            </>
          ) : null}
        </section>
        <div className="actions">
          <button className="btn" type="submit">{key ? 'Save' : 'Add course'}</button>
          {key && c.custom ? (
            <button className="linkbtn danger" type="button"
              onClick={() => window.confirm('Remove this course and its pages?') && run(() => api('/admin/courses/' + key, { method: 'DELETE' }))}>Remove this course</button>
          ) : null}
          {key && !c.custom ? (
            <button className="linkbtn" type="button"
              onClick={() => window.confirm('Put the original text and page settings back for this course?') && run(() => api(`/admin/courses/${key}/reset`, { method: 'POST' }))}>Put the original back</button>
          ) : null}
        </div>
      </form>
    </>
  );
}

export default function CourseEditPage() {
  return <Suspense><Editor /></Suspense>;
}
