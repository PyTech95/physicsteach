'use client';
// All cities: switch one on or off, or open it to edit its text, zones and areas.
import Link from 'next/link';
import { useEffect, useState } from 'react';
import { useAdmin } from '@/components/admin/AdminShell';
import { api } from '@/components/admin/api';
import { Messages } from '@/components/admin/fields';

export default function CitiesPage() {
  const { refreshPublish } = useAdmin();
  const [data, setData] = useState(null);
  const [errors, setErrors] = useState([]);
  const [done, setDone] = useState('');
  const load = () => api('/admin/cities').then(setData).catch((err) => setErrors(err.errors));
  useEffect(() => { load(); }, []);

  async function toggle(city) {
    setDone('');
    try {
      const res = await api(`/admin/cities/${city.slug}/toggle`, { method: 'POST' });
      setErrors([]); setDone(`${city.name} switched ${res.enabled ? 'on' : 'off'}. Press Publish to apply.`);
      await load();
      refreshPublish();
    } catch (err) {
      setErrors(err.errors);
    }
  }

  if (!data) return <><h1>Cities and areas</h1><Messages errors={errors} /><p className="muted">Loading…</p></>;
  return (
    <>
      <div className="head"><h1>Cities and areas</h1><Link className="btn" href="/admin/cities/edit/">Add a city</Link></div>
      <p className="lede">Every area gets its own page, plus one page for each course switched on for areas.</p>
      <Messages errors={errors} done={done} />
      <div className="card">
        <table className="table">
          <thead><tr><th>City</th><th>State exam</th><th>Zones</th><th>Areas</th><th>On the website</th><th /></tr></thead>
          <tbody>
            {data.cities.map((c) => (
              <tr key={c.slug} className={c.enabled ? undefined : 'off'}>
                <td><b>{c.name}</b>{c.focus ? <> <span className="tag tag--new">main city</span></> : null}{c.builtin ? null : <> <span className="tag">added by you</span></>}<br /><span className="muted">{c.state}</span></td>
                <td>{data.exams[c.exam] || c.exam}</td>
                <td>{c.zones}</td>
                <td>{c.areas}</td>
                <td><span className="inline"><span className={'tag ' + (c.enabled ? 'tag--enrolled' : 'tag--closed')}>{c.enabled ? 'On' : 'Off'}</span>
                  <button className="linkbtn" type="button" onClick={() => toggle(c)}>{c.enabled ? 'Switch off' : 'Switch on'}</button></span></td>
                <td><Link href={`/admin/cities/edit/?slug=${c.slug}`}>Edit</Link></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <p className="note">A main city gets a page for every area in each of the courses switched on for main cities (eight to begin with). Other cities get four. You can change which courses under <Link href="/admin/courses/">Courses</Link>.</p>
    </>
  );
}
