'use client';
// Form pieces shared by the admin pages.
import { useId } from 'react';

export function Field({ label, hint, value, onChange, type = 'text', ...rest }) {
  const id = useId();
  return (
    <div className="f">
      <label htmlFor={id}>{label}</label>
      <input id={id} type={type} value={value ?? ''} onChange={(e) => onChange(e.target.value)} {...rest} />
      {hint ? <p className="hint">{hint}</p> : null}
    </div>
  );
}

export function Area({ label, hint, value, onChange, rows = 4, ...rest }) {
  const id = useId();
  return (
    <div className="f">
      <label htmlFor={id}>{label}</label>
      <textarea id={id} rows={rows} value={value ?? ''} onChange={(e) => onChange(e.target.value)} {...rest} />
      {hint ? <p className="hint">{hint}</p> : null}
    </div>
  );
}

export function Check({ label, hint, checked, onChange }) {
  return (
    <label className="check">
      <input type="checkbox" checked={Boolean(checked)} onChange={(e) => onChange(e.target.checked)} />
      <span><b>{label}</b>{hint ? <small>{hint}</small> : null}</span>
    </label>
  );
}

/** A list of question-and-answer pairs. value: [[question, answer], ...] */
export function FaqEditor({ value, onChange }) {
  const set = (i, j, text) => onChange(value.map((row, k) => (k === i ? (j === 0 ? [text, row[1]] : [row[0], text]) : row)));
  return (
    <div className="faqs">
      {value.map(([q, a], i) => (
        <div className="faq-row" key={i}>
          <label>Question {i + 1}<input value={q} onChange={(e) => set(i, 0, e.target.value)} /></label>
          <label>Answer<textarea rows={3} value={a} onChange={(e) => set(i, 1, e.target.value)} /></label>
          <div><button className="linkbtn danger" type="button" onClick={() => onChange(value.filter((_, k) => k !== i))}>Remove this question</button></div>
        </div>
      ))}
      <div><button className="btn btn--line btn--small" type="button" onClick={() => onChange([...value, ['', '']])}>Add a question</button></div>
    </div>
  );
}

/** Messages after saving: a list of problems, or one line saying it worked. */
export function Messages({ errors, done }) {
  if (errors && errors.length) {
    return <div className="flash flash--error" role="alert">{errors.map((e, i) => <p key={i}>{e}</p>)}</div>;
  }
  return done ? <p className="flash" role="status">{done}</p> : null;
}

export const lines = (text) => text.split('\n').map((s) => s.trim()).filter(Boolean);
export const paragraphs = (text) => text.replace(/\r/g, '').split(/\n\s*\n/).map((s) => s.replace(/\s+/g, ' ').trim()).filter(Boolean);
