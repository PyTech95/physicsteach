'use client';
// Creating the admin account. Works once: after an admin exists, this page sends you to the sign-in page.
import { useRouter, useSearchParams } from 'next/navigation';
import { Suspense, useState } from 'react';
import { api } from '@/components/admin/api';
import { Messages } from '@/components/admin/fields';

function SetupForm() {
  const router = useRouter();
  const fromLink = useSearchParams().get('code') || '';
  const [code, setCode] = useState(fromLink);
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [again, setAgain] = useState('');
  const [errors, setErrors] = useState([]);

  async function submit(e) {
    e.preventDefault();
    if (password !== again) { setErrors(['The two passwords do not match.']); return; }
    try {
      await api('/admin/setup', { method: 'POST', body: { code, username, password } });
      router.replace('/admin/');
    } catch (err) {
      setErrors(err.errors);
    }
  }

  return (
    <>
      <h1>Create the admin account</h1>
      <p>This page works once. Choose the ID and password you will sign in with. Nobody else is shown them.</p>
      <Messages errors={errors} />
      <form className="stack" onSubmit={submit}>
        {fromLink ? null : (
          <div className="f">
            <label htmlFor="c">Setup code</label>
            <input id="c" value={code} onChange={(e) => setCode(e.target.value)} required autoComplete="off" />
            <p className="hint">The code is the SETUP_CODE value in backend/.env. If that is empty, it is printed in the backend log when the app starts.</p>
          </div>
        )}
        <div className="f"><label htmlFor="u">Admin ID</label><input id="u" value={username} onChange={(e) => setUsername(e.target.value)} autoComplete="username" required />
          <p className="hint">3 to 32 letters or numbers, no spaces. For example: admin</p></div>
        <div className="f"><label htmlFor="p">Password</label><input id="p" type="password" value={password} onChange={(e) => setPassword(e.target.value)} autoComplete="new-password" minLength={10} required />
          <p className="hint">At least 10 characters.</p></div>
        <div className="f"><label htmlFor="p2">Password again</label><input id="p2" type="password" value={again} onChange={(e) => setAgain(e.target.value)} autoComplete="new-password" minLength={10} required /></div>
        <button className="btn" type="submit">Create admin account</button>
      </form>
    </>
  );
}

export default function SetupPage() {
  return <Suspense><SetupForm /></Suspense>;
}
