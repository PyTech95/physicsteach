'use client';
// All blog posts: drafts and published.
import Link from 'next/link';
import { useEffect, useState } from 'react';
import { api } from '@/components/admin/api';
import { Messages } from '@/components/admin/fields';

export default function BlogPage() {
  const [posts, setPosts] = useState(null);
  const [errors, setErrors] = useState([]);
  useEffect(() => { api('/admin/posts').then((d) => setPosts(d.posts)).catch((err) => setErrors(err.errors)); }, []);

  if (!posts) return <><h1>Blog</h1><Messages errors={errors} /><p className="muted">Loading…</p></>;
  return (
    <>
      <div className="head"><h1>Blog</h1><Link className="btn" href="/admin/blog/edit/">Write a post</Link></div>
      <p className="lede">Each published post becomes a page at /blog/… and is added to the sitemap the next time you press Publish.</p>
      {posts.length ? (
        <div className="card">
          <table className="table">
            <thead><tr><th>Post</th><th>Date</th><th>Words</th><th>Status</th><th /></tr></thead>
            <tbody>
              {posts.map((p) => (
                <tr key={p.slug} className={p.published ? undefined : 'off'}>
                  <td><b>{p.title}</b><br /><span className="muted">/blog/{p.slug}/</span></td>
                  <td>{p.date}</td>
                  <td>{p.words}</td>
                  <td><span className={'tag ' + (p.published ? 'tag--enrolled' : 'tag--closed')}>{p.published ? 'Published' : 'Draft'}</span></td>
                  <td><Link href={`/admin/blog/edit/?slug=${p.slug}`}>Edit</Link></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : <p className="empty card">No posts yet. Press “Write a post” to add the first one.</p>}
      <p className="note">One useful post a week does more for search than many thin ones. Answer a question students actually ask, give a worked example, and link to the course or chapter notes it relates to.</p>
    </>
  );
}
