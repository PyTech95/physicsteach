'use client';
import { useState } from 'react';
import { api } from '@/components/admin/api';
import { Messages } from '@/components/admin/fields';

export default function PasswordPage() {
  const [current, setCurrent] = useState('');
  const [next, setNext] = useState('');
  const [again, setAgain] = useState('');
  const [errors, setErrors] = useState([]);
  const [done, setDone] = useState('');

  async function submit(e) {
    e.preventDefault();
    setDone('');
    if (next !== again) { setErrors(['The two new passwords do not match.']); return; }
    try {
      await api('/admin/password', { method: 'POST', body: { current, new: next } });
      setErrors([]); setDone('Password changed.'); setCurrent(''); setNext(''); setAgain('');
    } catch (err) {
      setErrors(err.errors);
    }
  }

  return (
    <>
      <h1>Password</h1>
      <Messages errors={errors} done={done} />
      <form className="card stack narrow" onSubmit={submit}>
        <div className="f"><label htmlFor="c">Current password</label><input id="c" type="password" value={current} onChange={(e) => setCurrent(e.target.value)} autoComplete="current-password" required /></div>
        <div className="f"><label htmlFor="n">New password</label><input id="n" type="password" value={next} onChange={(e) => setNext(e.target.value)} autoComplete="new-password" minLength={10} required />
          <p className="hint">At least 10 characters.</p></div>
        <div className="f"><label htmlFor="a">New password again</label><input id="a" type="password" value={again} onChange={(e) => setAgain(e.target.value)} autoComplete="new-password" minLength={10} required /></div>
        <div><button className="btn" type="submit">Change password</button></div>
      </form>
      <div className="card narrow">
        <h2>Forgot the password?</h2>
        <p>On the server, go to the backend folder and run <code>python -m scripts.create_admin --reset</code>. It removes the admin account and asks for a new ID and password.</p>
      </div>
    </>
  );
}
