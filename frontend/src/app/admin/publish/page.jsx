'use client';
// Publish: rebuild every page of the website with the saved changes.
import { useEffect, useRef, useState } from 'react';
import { useAdmin } from '@/components/admin/AdminShell';
import { api, ist } from '@/components/admin/api';

export default function PublishPage() {
  const { refreshPublish } = useAdmin();
  const [status, setStatus] = useState(null);
  const [note, setNote] = useState('');
  const timer = useRef(null);

  const load = () => api('/admin/publish').then((s) => {
    setStatus(s);
    clearTimeout(timer.current);
    if (s.status === 'building') timer.current = setTimeout(load, 2000);
    else refreshPublish();
  }).catch(() => { timer.current = setTimeout(load, 4000); });

  useEffect(() => { load(); return () => clearTimeout(timer.current); }, []);     // eslint-disable-line react-hooks/exhaustive-deps

  async function publish() {
    setNote('');
    const res = await api('/admin/publish', { method: 'POST' }).catch((err) => ({ error: err.message }));
    if (res.error) setNote(res.error);
    load();
  }

  async function reset() {
    if (!window.confirm('Put the original cities, courses and wording back? Leads and the admin account are kept.')) return;
    await api('/admin/publish/reset-content', { method: 'POST' }).catch((err) => setNote(err.message));
    setNote('The original content is back in place. Press Publish to rebuild the website with it.');
    load();
  }

  if (!status) return <><h1>Publish</h1><p className="muted">Loading…</p></>;
  const building = status.status === 'building';
  const failed = status.status === 'error';
  let headline = 'The website is up to date.';
  if (building) headline = `Rebuilding the website… ${status.seconds} seconds. A full rebuild takes a few minutes.`;
  else if (failed) headline = 'The last rebuild failed, so the website was left unchanged.';
  else if (status.dirty) headline = 'You have saved changes that are not on the website yet.';

  return (
    <>
      <h1>Publish</h1>
      <p className="lede">Saving a change keeps it in the database. Publishing rebuilds every page of the website with your changes. If something is wrong, the website stays exactly as it was and the reason is shown here.</p>
      {note ? <p className="flash">{note}</p> : null}
      <section className="card stack">
        <p className="pub__state">{headline}</p>
        {status.message && !building ? <pre className={'flash' + (failed ? ' flash--error' : '')} style={{ whiteSpace: 'pre-wrap', fontFamily: 'inherit', margin: 0 }}>{status.message}</pre> : null}
        {status.enabled ? (
          <div><button className="btn" type="button" onClick={publish} disabled={building}>Publish now</button></div>
        ) : (
          <p className="note">The Publish button is switched off on this server. Publish from the command line with <code>bash deploy/publish.sh</code>.</p>
        )}
        {status.published_at ? <p className="muted">Last published {ist(status.published_at)} India time{status.pages ? `: ${status.pages} pages` : ''}.</p> : <p className="muted">Nothing has been published from this panel yet.</p>}
      </section>
      <section className="card stack">
        <h2>Start again from the original website</h2>
        <p>Puts the original contact details, cities, courses and wording back. Leads and the admin account are not touched.</p>
        <div><button className="linkbtn danger" type="button" onClick={reset}>Put all the original content back</button></div>
      </section>
    </>
  );
}
