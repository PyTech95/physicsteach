'use client';
import { useRouter } from 'next/navigation';
import { useState } from 'react';
import { api } from '@/components/admin/api';
import { Messages } from '@/components/admin/fields';

export default function LoginPage() {
  const router = useRouter();
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [errors, setErrors] = useState([]);
  const [busy, setBusy] = useState(false);

  async function submit(e) {
    e.preventDefault();
    setBusy(true);
    try {
      await api('/admin/login', { method: 'POST', body: { username, password } });
      router.replace('/admin/');
    } catch (err) {
      setErrors(err.errors);
      setBusy(false);
    }
  }

  return (
    <>
      <h1>Sign in</h1>
      <Messages errors={errors} />
      <form className="stack" onSubmit={submit}>
        <div className="f"><label htmlFor="u">Admin ID</label><input id="u" value={username} onChange={(e) => setUsername(e.target.value)} autoComplete="username" required autoFocus /></div>
        <div className="f"><label htmlFor="p">Password</label><input id="p" type="password" value={password} onChange={(e) => setPassword(e.target.value)} autoComplete="current-password" required /></div>
        <button className="btn" type="submit" disabled={busy}>Sign in</button>
      </form>
    </>
  );
}
