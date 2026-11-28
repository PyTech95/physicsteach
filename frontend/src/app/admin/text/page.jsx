'use client';
// Headings and wording most likely to change, and the general questions and answers.
import Link from 'next/link';
import { useEffect, useState } from 'react';
import { useAdmin } from '@/components/admin/AdminShell';
import { api } from '@/components/admin/api';
import { FaqEditor, Messages } from '@/components/admin/fields';

const TOKENS = ['{teacher}', '{teacher_full}', '{alma}', '{since}', '{grad_year}', '{years}', '{students}', '{phone}', '{brand}', '{city}'];

export default function TextPage() {
  const { refreshPublish } = useAdmin();
  const [fields, setFields] = useState(null);
  const [values, setValues] = useState({});
  const [faqs, setFaqs] = useState([]);
  const [errors, setErrors] = useState([]);
  const [done, setDone] = useState('');

  const load = () => api('/admin/text').then((data) => {
    setFields(data.fields);
    setValues(Object.fromEntries(data.fields.map((f) => [f.key, f.value])));
    setFaqs(data.general_faqs);
  }).catch((err) => setErrors(err.errors));
  useEffect(() => { load(); }, []);

  async function submit(e) {
    e.preventDefault();
    setDone('');
    try {
      await api('/admin/text', { method: 'PUT', body: { text: values, general_faqs: faqs } });
      await load();
      setErrors([]); setDone('Saved. Press Publish to put the change on the website.');
      refreshPublish();
    } catch (err) {
      setErrors(err.errors);
    }
    window.scrollTo(0, 0);
  }

  if (!fields) return <><h1>Page text</h1><Messages errors={errors} /><p className="muted">Loading…</p></>;
  return (
    <>
      <h1>Page text</h1>
      <p className="lede">Headings and wording you are most likely to change. Course text is under <Link href="/admin/courses/">Courses</Link>; city text is under <Link href="/admin/cities/">Cities and areas</Link>.</p>
      <p className="note">These words are filled in for you wherever you type them: {TOKENS.map((t) => <span key={t}><code>{t}</code> </span>)}. Clear a box and save to get the original wording back.</p>
      <Messages errors={errors} done={done} />
      <form className="stack" onSubmit={submit}>
        <section className="card stack">
          <h2>Headings and lines</h2>
          {fields.map((f) => (
            <div className="f" key={f.key}>
              <label htmlFor={'t-' + f.key}>{f.label}</label>
              {f.rows === 1
                ? <input id={'t-' + f.key} value={values[f.key]} onChange={(e) => setValues({ ...values, [f.key]: e.target.value })} />
                : <textarea id={'t-' + f.key} rows={f.rows} value={values[f.key]} onChange={(e) => setValues({ ...values, [f.key]: e.target.value })} />}
              {f.hint ? <p className="hint">{f.hint}</p> : null}
              {f.value !== f.original ? <p className="hint">Original: {f.original}</p> : null}
            </div>
          ))}
        </section>
        <section className="card stack">
          <h2>Questions and answers</h2>
          <p className="hint">The first five show on the home page. All of them show on the Questions and answers page.</p>
          <FaqEditor value={faqs} onChange={setFaqs} />
        </section>
        <div className="actions"><button className="btn" type="submit">Save</button></div>
      </form>
    </>
  );
}
