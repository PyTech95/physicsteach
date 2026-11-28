'use client';
// Every request sent from the demo form: search, mark the status, add a note, download as CSV.
import { useCallback, useEffect, useState } from 'react';
import { API, api, ist } from '@/components/admin/api';
import { Messages } from '@/components/admin/fields';

function LeadCard({ lead, statuses, onChanged }) {
  const [status, setStatus] = useState(lead.status);
  const [note, setNote] = useState(lead.note);
  const wa = lead.phone.length === 10 ? '91' + lead.phone : lead.phone.replace('+', '');

  async function save(e) {
    e.preventDefault();
    await api('/admin/leads/' + lead.id, { method: 'PATCH', body: { status, note } });
    onChanged('Lead updated.');
  }
  async function remove() {
    if (!window.confirm(`Delete the request from ${lead.name}? This cannot be undone.`)) return;
    await api('/admin/leads/' + lead.id, { method: 'DELETE' });
    onChanged('Lead deleted.');
  }

  return (
    <article className="lead">
      <div className="lead__who">
        <h2>{lead.name}</h2>
        <p><a href={'tel:' + lead.phone}>{lead.phone}</a> · <a href={'https://wa.me/' + wa} target="_blank" rel="noopener">WhatsApp</a></p>
        <p className="muted">{ist(lead.created_at)}</p>
      </div>
      <dl className="lead__what">
        <div><dt>Class / course</dt><dd>{lead.course || 'Not chosen'}</dd></div>
        <div><dt>Area</dt><dd>{lead.area || 'Not given'}</dd></div>
        <div><dt>Sent from</dt><dd>{lead.page ? <a href={lead.page} target="_blank" rel="noopener">{lead.page}</a> : '-'}</dd></div>
      </dl>
      <form className="lead__act" onSubmit={save}>
        <label>Status
          <select value={status} onChange={(e) => setStatus(e.target.value)}>
            {statuses.map(([key, label]) => <option key={key} value={key}>{label}</option>)}
          </select>
        </label>
        <label>Note<input value={note} onChange={(e) => setNote(e.target.value)} placeholder="For example: call back Sunday 6 pm" /></label>
        <div className="row">
          <button className="btn btn--small" type="submit">Save</button>
          <button className="linkbtn danger" type="button" onClick={remove}>Delete</button>
        </div>
      </form>
    </article>
  );
}

export default function LeadsPage() {
  const [q, setQ] = useState('');
  const [status, setStatus] = useState('');
  const [page, setPage] = useState(1);
  const [data, setData] = useState(null);
  const [errors, setErrors] = useState([]);
  const [done, setDone] = useState('');

  const load = useCallback((search, st, pg) => {
    const params = new URLSearchParams({ q: search, status: st, page: String(pg) });
    return api('/admin/leads?' + params).then(setData).catch((err) => setErrors(err.errors));
  }, []);
  useEffect(() => { load('', '', 1); }, [load]);

  function show(e) {
    e.preventDefault();
    setPage(1); setDone('');
    load(q, status, 1);
  }
  function go(pg) { setPage(pg); load(q, status, pg); }
  function changed(message) { setDone(message); load(q, status, page); }

  if (!data) return <><h1>Leads</h1><Messages errors={errors} /><p className="muted">Loading…</p></>;
  const csv = `${API}/admin/leads/export.csv?${new URLSearchParams({ q, status })}`;
  return (
    <>
      <h1>Leads</h1>
      <p className="lede">Every request sent from the demo form on the website. {data.counts.total} in all, {data.counts.by_status.new || 0} new.</p>
      <Messages errors={errors} done={done} />
      <form className="filters" onSubmit={show}>
        <div className="f"><label htmlFor="q">Search</label><input id="q" value={q} onChange={(e) => setQ(e.target.value)} placeholder="Name, phone, area or course" /></div>
        <div className="f"><label htmlFor="s">Status</label>
          <select id="s" value={status} onChange={(e) => setStatus(e.target.value)}>
            <option value="">All</option>
            {data.statuses.map(([key, label]) => <option key={key} value={key}>{label} ({data.counts.by_status[key] || 0})</option>)}
          </select>
        </div>
        <button className="btn btn--line" type="submit">Show</button>
        <a className="btn btn--line" href={csv}>Download as Excel file (CSV)</a>
      </form>
      {data.rows.length ? (
        <div className="leads">
          {data.rows.map((lead) => <LeadCard key={lead.id + lead.status + lead.note} lead={lead} statuses={data.statuses} onChanged={changed} />)}
        </div>
      ) : <p className="empty card">{q || status ? 'No requests match this search.' : 'No demo requests yet. When someone fills in the demo form on the website, the request shows up here.'}</p>}
      {data.pages > 1 ? (
        <nav className="pager" aria-label="Pages">
          {data.page > 1 ? <button className="linkbtn" type="button" onClick={() => go(data.page - 1)}>Newer</button> : null}
          <span>Page {data.page} of {data.pages}</span>
          {data.page < data.pages ? <button className="linkbtn" type="button" onClick={() => go(data.page + 1)}>Older</button> : null}
        </nav>
      ) : null}
    </>
  );
}
