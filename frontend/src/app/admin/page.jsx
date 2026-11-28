'use client';
// Dashboard: today's demo requests and a summary of the website.
import Link from 'next/link';
import { useEffect, useState } from 'react';
import { api, ist } from '@/components/admin/api';

export default function DashboardPage() {
  const [data, setData] = useState(null);
  const [error, setError] = useState('');
  useEffect(() => { api('/admin/dashboard').then(setData).catch((err) => setError(err.message)); }, []);

  if (error) return <p className="flash flash--error">{error}</p>;
  if (!data) return <p className="muted">Loading…</p>;
  const { counts, recent, site, publish } = data;
  const labels = Object.fromEntries(data.statuses);
  return (
    <>
      <h1>Dashboard</h1>
      <ul className="stats">
        <li><b>{counts.today}</b><span>demo requests today</span></li>
        <li><b>{counts.week}</b><span>in the last 7 days</span></li>
        <li><b>{counts.by_status.new || 0}</b><span>waiting for a call back</span></li>
        <li><b>{counts.total}</b><span>requests in all</span></li>
      </ul>

      <section className="card">
        <div className="card__head"><h2>Latest demo requests</h2><Link href="/admin/leads/">All leads</Link></div>
        {recent.length ? (
          <table className="table">
            <thead><tr><th>When</th><th>Name</th><th>Phone</th><th>Class / course</th><th>Area</th><th>Status</th></tr></thead>
            <tbody>
              {recent.map((r) => (
                <tr key={r.id}>
                  <td>{ist(r.created_at)}</td><td>{r.name}</td><td><a href={'tel:' + r.phone}>{r.phone}</a></td>
                  <td>{r.course || '-'}</td><td>{r.area || '-'}</td>
                  <td><span className={'tag tag--' + r.status}>{labels[r.status] || r.status}</span></td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : <p className="empty">No demo requests yet. When someone fills in the demo form on the website, the request shows up here.</p>}
      </section>

      <section className="card">
        <div className="card__head"><h2>The website</h2><Link href="/admin/publish/">Publish</Link></div>
        <ul className="stats stats--plain">
          <li><b>{publish.pages || '-'}</b><span>pages in the last publish</span></li>
          <li><b>{data.cities}</b><span>cities switched on</span></li>
          <li><b>{data.areas}</b><span>areas</span></li>
          <li><b>{data.courses}</b><span>courses shown</span></li>
        </ul>
        <dl className="kv">
          <div><dt>Phone on the website</dt><dd>{site.phone}</dd></div>
          <div><dt>WhatsApp</dt><dd>{site.whatsapp}</dd></div>
          <div><dt>Email</dt><dd>{site.email}</dd></div>
          <div><dt>Website address</dt><dd>{site.base}</dd></div>
        </dl>
        <p><Link href="/admin/contact/">Change contact details</Link></p>
      </section>
    </>
  );
}
