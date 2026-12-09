'use client';
// The "book a demo class" form. It saves the request through the backend (so it shows in the admin panel)
// and opens WhatsApp with the same details. WhatsApp opens even if the save fails.
import { useState } from 'react';
import { PhoneIcon } from './icons';

const API = (process.env.NEXT_PUBLIC_API_URL || '/api').replace(/\/$/, '');

export default function DemoForm({ whatsapp, phone, tel, options, course = '', area = '', fine }) {
  const [message, setMessage] = useState('');

  function submit(e) {
    e.preventDefault();
    const form = e.currentTarget;
    const name = form.elements.name.value.trim();
    const number = form.elements.phone.value.replace(/[^0-9+]/g, '');
    if (!name || number.replace(/\D/g, '').length < 10) {
      setMessage('Enter your name and a 10-digit phone number.');
      (name ? form.elements.phone : form.elements.name).focus();
      return;
    }
    const chosen = form.elements.course.value;
    const where = form.elements.area.value.trim();
    try {
      fetch(API + '/leads', {
        method: 'POST', keepalive: true, headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, phone: number, course: chosen, area: where, website: form.elements.website.value, page: window.location.pathname }),
      }).catch(() => {});
    } catch { /* WhatsApp still opens */ }
    if (typeof window.gtag === 'function') window.gtag('event', 'generate_lead', { course: chosen || 'not chosen', page_path: window.location.pathname });
    const lines = ['Hello SR Sir, I would like to book a demo class.', 'Name: ' + name, 'Phone: ' + number,
      'Class / course: ' + (chosen || 'not chosen'), 'Area: ' + (where || 'not given')];
    window.open(`https://wa.me/${whatsapp}?text=${encodeURIComponent(lines.join('\n'))}`, '_blank', 'noopener');
    setMessage(`WhatsApp should now be open with your details. If it did not open, call ${phone}.`);
  }

  return (
    <form className="lead" id="demo-form" onSubmit={submit} noValidate>
      <div className="hp" aria-hidden="true">
        <label htmlFor="f-web">Leave this box empty</label>
        <input id="f-web" name="website" tabIndex={-1} autoComplete="off" />
      </div>
      <div><label htmlFor="f-name">Student or parent name</label><input id="f-name" name="name" autoComplete="name" required /></div>
      <div><label htmlFor="f-phone">Phone number</label><input id="f-phone" name="phone" type="tel" inputMode="tel" autoComplete="tel" required /></div>
      <div>
        <label htmlFor="f-course">Class or course</label>
        <select id="f-course" name="course" defaultValue={course}>
          {course ? null : <option value="">Choose one</option>}
          {options.map((o) => <option key={o}>{o}</option>)}
        </select>
      </div>
      <div><label htmlFor="f-area">Area and city</label><input id="f-area" name="area" defaultValue={area} autoComplete="address-level2" /></div>
      <div className="full btns">
        <button className="btn btn--go" type="submit">Send on WhatsApp</button>
        <a className="btn btn--line" href={tel}><PhoneIcon />Call {phone}</a>
      </div>
      <p className="full fine">{fine}</p>
      <p className="full form-msg" id="demo-msg" role="status" aria-live="polite">{message}</p>
    </form>
  );
}
