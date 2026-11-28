'use client';
// Add a city, or edit one: /admin/cities/edit/?slug=pune  (no slug = a new city)
import Link from 'next/link';
import { useRouter, useSearchParams } from 'next/navigation';
import { Suspense, useEffect, useState } from 'react';
import { useAdmin } from '@/components/admin/AdminShell';
import { api } from '@/components/admin/api';
import { Area, Check, Field, Messages } from '@/components/admin/fields';

const BLANK = { name: '', aka: '', state: '', focus: false, enabled: true, boards: '', study: '', online: '', exam: 'cuet-physics', zones: [] };
const newZone = () => ({ name: '', inp: '', blurb: '', areasText: '' });
const toForm = (city) => ({ ...city, zones: city.zones.map((z) => ({ name: z.name, inp: z.inp || '', blurb: z.blurb, areasText: z.areas.join(', ') })) });

function Editor() {
  const slug = useSearchParams().get('slug');
  const router = useRouter();
  const { refreshPublish } = useAdmin();
  const [city, setCity] = useState(null);
  const [exams, setExams] = useState({});
  const [errors, setErrors] = useState([]);

  useEffect(() => {
    if (slug) {
      api('/admin/cities/' + slug).then((d) => { setCity(toForm(d.city)); setExams(d.exams); }).catch((err) => setErrors(err.errors));
    } else {
      api('/admin/cities').then((d) => { setCity({ ...BLANK, zones: [newZone()] }); setExams(d.exams); }).catch((err) => setErrors(err.errors));
    }
  }, [slug]);

  const set = (key) => (value) => setCity((c) => ({ ...c, [key]: value }));
  const setZone = (i, key) => (value) => setCity((c) => ({ ...c, zones: c.zones.map((z, k) => (k === i ? { ...z, [key]: value } : z)) }));

  async function submit(e) {
    e.preventDefault();
    const body = { ...city, zones: city.zones.map((z) => ({ name: z.name, inp: z.inp, blurb: z.blurb, areas: [z.areasText] })) };
    try {
      if (slug) await api('/admin/cities/' + slug, { method: 'PUT', body });
      else await api('/admin/cities', { method: 'POST', body });
      refreshPublish();
      router.push('/admin/cities/');
    } catch (err) {
      setErrors(err.errors);
      window.scrollTo(0, 0);
    }
  }

  async function remove() {
    if (!window.confirm(`Remove ${city.name} and all of its pages?`)) return;
    try {
      await api('/admin/cities/' + slug, { method: 'DELETE' });
      refreshPublish();
      router.push('/admin/cities/');
    } catch (err) {
      setErrors(err.errors);
    }
  }

  if (!city) return <><h1>{slug ? 'City' : 'Add a city'}</h1><Messages errors={errors} /><p className="muted">Loading…</p></>;
  const count = (text) => text.split(/[\n,]/).filter((a) => a.trim()).length;
  return (
    <>
      <p className="crumbs"><Link href="/admin/cities/">Cities and areas</Link> /</p>
      <h1>{slug ? city.name : 'Add a city'}</h1>
      <Messages errors={errors} />
      <form className="stack" onSubmit={submit}>
        <section className="card stack">
          <h2>City</h2>
          <div className="grid2">
            <Field label="City name" value={city.name} onChange={set('name')} required
              hint={slug ? `Page address: /physics-teacher-in-${slug}/ (stays the same if you change the name).` : 'The page address is made from this name and cannot be changed later.'} />
            <Field label="Other name (optional)" value={city.aka} onChange={set('aka')} hint="For example: Bengaluru" />
            <Field label="State" value={city.state} onChange={set('state')} required />
            <div className="f">
              <label htmlFor="exam">State exam taught for this city</label>
              <select id="exam" value={city.exam} onChange={(e) => set('exam')(e.target.value)}>
                {Object.entries(exams).map(([key, name]) => <option key={key} value={key}>{name}</option>)}
              </select>
              <p className="hint">CUET suits any city that has no state exam in this list.</p>
            </div>
          </div>
          <Field label="School boards" value={city.boards} onChange={set('boards')} required
            hint="Finish the sentence “Schools here follow …”. For example: CBSE, ICSE and the Maharashtra state board" />
          <Area label="How students in this city prepare" value={city.study} onChange={set('study')} rows={4}
            hint="Two or three true, specific sentences. This is what makes the city pages different from each other." />
          <Area label="Why online classes suit this city" value={city.online} onChange={set('online')} rows={3} hint="One or two sentences." />
          <Check label="Main city" hint="Main cities get more course pages for every area." checked={city.focus} onChange={set('focus')} />
          <Check label="Show this city on the website" hint="Switch off to remove the city and all of its pages." checked={city.enabled} onChange={set('enabled')} />
        </section>

        <section className="card stack">
          <h2>Zones and areas</h2>
          <p className="hint">Each area gets its own pages. Renaming or removing an area removes its old pages, so links to them stop working.</p>
          {city.zones.map((z, i) => (
            <fieldset className={'zone' + (z.name ? '' : ' zone--new')} key={i}>
              <legend>{z.name || 'New zone'}</legend>
              <div className="grid2">
                <Field label="Zone name" value={z.name} onChange={setZone(i, 'name')} placeholder="For example: South Bangalore" />
                <Field label="Name inside a sentence (optional)" value={z.inp} onChange={setZone(i, 'inp')} placeholder="For example: the western suburbs" />
              </div>
              <Field label="What this part of the city is like" value={z.blurb} onChange={setZone(i, 'blurb')}
                placeholder="For example: the older residential south, home to many PU colleges"
                hint="Finishes the sentence “Jayanagar is in South Bangalore, …”. Start with a small letter, no full stop." />
              <Area label={`Areas (${count(z.areasText)})`} value={z.areasText} onChange={setZone(i, 'areasText')}
                rows={Math.max(3, Math.ceil(count(z.areasText) / 4) + 1)} hint="Separate areas with commas or new lines." />
              <div><button className="linkbtn danger" type="button" onClick={() => setCity((c) => ({ ...c, zones: c.zones.filter((_, k) => k !== i) }))}>Remove this zone</button></div>
            </fieldset>
          ))}
          <div><button className="btn btn--line btn--small" type="button" onClick={() => setCity((c) => ({ ...c, zones: [...c.zones, newZone()] }))}>Add a zone</button></div>
        </section>
        <div className="actions">
          <button className="btn" type="submit">{slug ? 'Save' : 'Add city'}</button>
          {slug && !city.builtin ? <button className="linkbtn danger" type="button" onClick={remove}>Remove this city</button> : null}
        </div>
      </form>
    </>
  );
}

export default function CityEditPage() {
  return <Suspense><Editor /></Suspense>;
}
