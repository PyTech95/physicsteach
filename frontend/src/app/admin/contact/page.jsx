'use client';
// Phone, WhatsApp, email, address and the Google codes shown on every page.
import { useEffect, useState } from 'react';
import { useAdmin } from '@/components/admin/AdminShell';
import { api } from '@/components/admin/api';
import { Check, Field, Messages } from '@/components/admin/fields';

export default function ContactPage() {
  const { refreshPublish } = useAdmin();
  const [form, setForm] = useState(null);
  const [errors, setErrors] = useState([]);
  const [done, setDone] = useState('');
  useEffect(() => { api('/admin/contact').then(setForm).catch((err) => setErrors(err.errors)); }, []);
  const set = (key) => (value) => setForm((f) => ({ ...f, [key]: value }));

  async function submit(e) {
    e.preventDefault();
    setDone('');
    try {
      await api('/admin/contact', { method: 'PUT', body: form });
      setErrors([]); setDone('Saved. Press Publish to put the change on every page.');
      refreshPublish();
      window.scrollTo(0, 0);
    } catch (err) {
      setErrors(err.errors);
      window.scrollTo(0, 0);
    }
  }

  if (!form) return <><h1>Contact details</h1><Messages errors={errors} /><p className="muted">Loading…</p></>;
  return (
    <>
      <h1>Contact details</h1>
      <p className="lede">These appear on every page: the top strip, the buttons, the footer and the contact page.</p>
      <Messages errors={errors} done={done} />
      <form className="stack" onSubmit={submit}>
        <section className="card grid2">
          <h2 className="full">Phone and email</h2>
          <Field label="Phone number" type="tel" value={form.phone} onChange={set('phone')} required hint="10 digits. Shown as +91 and used by the Call buttons." />
          <Field label="WhatsApp number" type="tel" value={form.whatsapp} onChange={set('whatsapp')} required hint="10 digits. The demo form and WhatsApp buttons open a chat with this number." />
          <Field label="Email" type="email" value={form.email} onChange={set('email')} required />
          <Field label="Text on the demo button" value={form.demo_label} onChange={set('demo_label')} hint="For example: Book a free demo class" />
        </section>
        <section className="card grid2">
          <h2 className="full">Address</h2>
          <Field label="Address line 1" value={form.address1} onChange={set('address1')} />
          <Field label="Address line 2" value={form.address2} onChange={set('address2')} />
          <div className="full"><Check label="Show the street address on the website" hint="Switch off to show only the city." checked={form.show_address} onChange={set('show_address')} /></div>
        </section>
        <section className="card grid2">
          <h2 className="full">Numbers on the home page</h2>
          <Field label="Years of teaching" value={form.years} onChange={set('years')} hint="For example: 19+" />
          <Field label="Students guided to IIT-JEE and NEET" value={form.students} onChange={set('students')} hint="For example: 300+" />
        </section>
        <section className="card grid2">
          <h2 className="full">Photos of SR Sir</h2>
          <p className="hint full">Until real photos are set, the site shows the drawn teacher. Copy the photo files into <code>frontend/public/assets/img/</code> on the server first, then write their names here and publish.</p>
          <Field label="Portrait (About section)" value={form.photo} onChange={set('photo')} placeholder="img/sr-sir.jpg" hint="An upright photo, about 4 wide by 5 tall." />
          <Field label="Standing cut-out (at the blackboard)" value={form.hero_photo} onChange={set('hero_photo')} placeholder="img/sr-sir-board.png" hint="Transparent background, about 400 by 940 pixels." />
        </section>
        <section className="card grid2">
          <h2 className="full">Website, YouTube and Google</h2>
          <Field label="Website address" type="url" value={form.base} onChange={set('base')} required hint="Used in the sitemap and in the address Google is told to index. Change it only when the domain changes." />
          <Field label="YouTube channel link" type="url" value={form.youtube} onChange={set('youtube')} />
          <Field label="Google Search Console code" value={form.gsc_verification} onChange={set('gsc_verification')} hint={'Only the code inside content="..." from the HTML tag method. Leave empty until you have it.'} />
          <Field label="Google Analytics ID" value={form.ga4_id} onChange={set('ga4_id')} hint="Looks like G-XXXXXXXXXX. Leave empty for no analytics." />
        </section>
        <div className="actions"><button className="btn" type="submit">Save</button></div>
      </form>
    </>
  );
}
