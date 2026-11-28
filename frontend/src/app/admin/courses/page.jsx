'use client';
// All courses, with how many kinds of page each one gets.
import Link from 'next/link';
import { useEffect, useState } from 'react';
import { api } from '@/components/admin/api';
import { Messages } from '@/components/admin/fields';

export default function CoursesPage() {
  const [courses, setCourses] = useState(null);
  const [errors, setErrors] = useState([]);
  useEffect(() => { api('/admin/courses').then((d) => setCourses(d.courses)).catch((err) => setErrors(err.errors)); }, []);

  if (!courses) return <><h1>Courses</h1><Messages errors={errors} /><p className="muted">Loading…</p></>;
  const yes = (on, c) => (on && !c.hidden ? 'Yes' : 'No');
  return (
    <>
      <div className="head"><h1>Courses</h1><Link className="btn" href="/admin/courses/edit/">Add a course</Link></div>
      <p className="lede">Switch a course on or off, change its text, and choose how many pages it gets.</p>
      <div className="card">
        <table className="table">
          <thead><tr><th>Course</th><th>On the website</th><th>A page per city</th><th>A page per area, main cities</th><th>A page per area, other cities</th><th /></tr></thead>
          <tbody>
            {courses.map((c) => (
              <tr key={c.key} className={c.hidden ? 'off' : undefined}>
                <td><b>{c.name}</b>{c.custom ? <> <span className="tag">added by you</span></> : null}<br /><span className="muted">{c.one}</span></td>
                <td><span className={'tag ' + (c.hidden ? 'tag--closed' : 'tag--enrolled')}>{c.hidden ? 'Hidden' : 'Shown'}</span></td>
                <td>{yes(c.city_pages, c)}</td>
                <td>{c.area_capable ? yes(c.area_focus, c) : '-'}</td>
                <td>{c.area_capable ? yes(c.area_other, c) : '-'}</td>
                <td><Link href={`/admin/courses/edit/?key=${c.key}`}>Edit</Link></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <p className="note">Area pages need a bank of practice questions and study tips for the course, so only the eight main courses can have them. Every other course can have its own page and one page per city.</p>
    </>
  );
}
