// Talks to the Python backend. Every admin request goes through here.
export const API = (process.env.NEXT_PUBLIC_API_URL || '/api').replace(/\/$/, '');

/**
 * api('/admin/leads')                         -> GET
 * api('/admin/contact', { method: 'PUT', body: {...} })
 * Throws an Error whose .errors is the list of messages to show and .status the HTTP status.
 */
export async function api(path, { method = 'GET', body } = {}) {
  let res;
  try {
    res = await fetch(API + path, {
      method,
      credentials: 'include',                                   // send the sign-in cookie
      headers: { 'X-Requested-With': 'XMLHttpRequest', ...(body ? { 'Content-Type': 'application/json' } : {}) },
      body: body ? JSON.stringify(body) : undefined,
    });
  } catch {
    const err = new Error('Could not reach the server. Check that the backend is running.');
    err.errors = [err.message];
    err.status = 0;
    throw err;
  }
  let data = null;
  try { data = await res.json(); } catch { /* no body */ }
  if (!res.ok) {
    const errors = data && data.errors ? data.errors : ['Something went wrong. Try again.'];
    const err = new Error(errors.join(' '));
    err.errors = errors;
    err.status = res.status;
    throw err;
  }
  return data;
}

/** A date from the API, shown in India time. */
export function ist(iso) {
  if (!iso) return '';
  return new Date(iso).toLocaleString('en-IN', { timeZone: 'Asia/Kolkata', day: '2-digit', month: 'short', year: 'numeric',
    hour: 'numeric', minute: '2-digit', hour12: true });
}
