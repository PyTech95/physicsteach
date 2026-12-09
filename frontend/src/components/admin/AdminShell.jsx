'use client';
// Frame around every admin page: checks the sign-in, shows the side menu and the "not published yet" bar.
import Link from 'next/link';
import { usePathname, useRouter } from 'next/navigation';
import { createContext, useCallback, useContext, useEffect, useState } from 'react';
import { api } from './api';

const NAV = [['Dashboard', '/admin/'], ['Leads', '/admin/leads/'], ['Contact details', '/admin/contact/'],
  ['Cities and areas', '/admin/cities/'], ['Courses', '/admin/courses/'], ['Blog', '/admin/blog/'], ['Page text', '/admin/text/'],
  ['Publish', '/admin/publish/'], ['All pages', '/admin/pages/'], ['Password', '/admin/password/']];

const AdminContext = createContext({ publish: null, refreshPublish: () => {} });
/** publish: the latest publish status. refreshPublish(): ask the server again (call it after saving something). */
export const useAdmin = () => useContext(AdminContext);

export default function AdminShell({ children }) {
  const path = usePathname() || '/admin/';
  const router = useRouter();
  const open = path.startsWith('/admin/login') || path.startsWith('/admin/setup');
  const [session, setSession] = useState(null);
  const [publish, setPublish] = useState(null);
  const [problem, setProblem] = useState('');

  const refreshPublish = useCallback(() => api('/admin/publish').then(setPublish).catch(() => {}), []);

  useEffect(() => {
    let live = true;
    api('/admin/session').then((s) => {
      if (!live) return;
      setSession(s);
      setProblem('');
      if (!s.admin_exists && !path.startsWith('/admin/setup')) router.replace('/admin/setup/');
      else if (s.admin_exists && !s.signed_in && !open) router.replace('/admin/login/');
      else if (s.signed_in && open) router.replace('/admin/');
      else if (s.signed_in) refreshPublish();
    }).catch((err) => live && setProblem(err.message));
    return () => { live = false; };
  }, [path, open, router, refreshPublish]);

  async function signOut() {
    await api('/admin/logout', { method: 'POST' }).catch(() => {});
    router.replace('/admin/login/');
  }

  async function publishNow() {
    await api('/admin/publish', { method: 'POST' }).catch(() => {});
    router.push('/admin/publish/');
    refreshPublish();
  }

  if (open) {
    return (
      <main className="solo">
        <div className="solo__card">
          <p className="solo__brand"><b>PhysicsTeach</b> admin panel</p>
          {problem ? <p className="flash flash--error" role="alert">{problem}</p> : null}
          {children}
        </div>
      </main>
    );
  }

  if (!session || !session.signed_in) {
    return <main className="solo"><div className="solo__card"><p>{problem || 'Checking your sign-in…'}</p></div></main>;
  }

  const current = (href) => (href === '/admin/' ? path === '/admin/' || path === '/admin' : path.startsWith(href));
  return (
    <AdminContext.Provider value={{ publish, refreshPublish }}>
      <div className="shell">
        <aside className="side">
          <Link className="brand" href="/admin/"><b>PhysicsTeach</b><span>admin panel</span></Link>
          <nav aria-label="Admin">
            <ul>
              {NAV.map(([label, href]) => (
                <li key={href}><Link href={href} aria-current={current(href) ? 'page' : undefined}>{label}</Link></li>
              ))}
            </ul>
          </nav>
          <div className="side__foot">
            <a href="/" target="_blank" rel="noopener">Open the website</a>
            <button className="linkbtn" type="button" onClick={signOut}>Sign out ({session.username})</button>
          </div>
        </aside>
        <main className="main">
          {publish && publish.status === 'building' && !path.startsWith('/admin/publish') ? (
            <div className="pending pending--busy">The website is being rebuilt. <Link href="/admin/publish/">See progress</Link></div>
          ) : null}
          {publish && publish.dirty && publish.status !== 'building' && !path.startsWith('/admin/publish') ? (
            <div className="pending">
              <span>You have saved changes that are not on the website yet.</span>
              <button className="btn btn--dark" type="button" onClick={publishNow}>Publish now</button>
            </div>
          ) : null}
          {children}
        </main>
      </div>
    </AdminContext.Provider>
  );
}
