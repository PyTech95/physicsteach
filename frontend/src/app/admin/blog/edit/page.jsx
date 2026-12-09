'use client';
// Write a post, or edit one: /admin/blog/edit/?slug=how-to-solve-physics-numericals  (no slug = a new post)
import Link from 'next/link';
import { useRouter, useSearchParams } from 'next/navigation';
import { Suspense, useEffect, useState } from 'react';
import { useAdmin } from '@/components/admin/AdminShell';
import { api } from '@/components/admin/api';
import { Area, Check, Field, Messages } from '@/components/admin/fields';

const BLANK = { title: '', slug: '', description: '', excerpt: '', body: '', course: '', author: '', date: '', published: false };
const HELP = [['## Heading', 'A heading inside the post'], ['### Smaller heading', 'A sub-heading'], ['- point', 'A bullet point (one per line)'],
  ['1. step', 'A numbered step'], ['> tip', 'A highlighted tip or note'], ['$$ R = u² sin 2θ / g', 'A formula on its own line, shown on a board'],
  ['**bold**  *italic*', 'Bold and italic words'], ['[NEET course](/courses/neet-physics/)', 'A link. Use /… for pages of this site']];

function Editor() {
  const slug = useSearchParams().get('slug');
  const router = useRouter();
  const { refreshPublish } = useAdmin();
  const [post, setPost] = useState(null);
  const [courses, setCourses] = useState([]);
  const [errors, setErrors] = useState([]);

  useEffect(() => {
    if (slug) api('/admin/posts/' + slug).then((d) => { setPost({ ...BLANK, ...d.post }); setCourses(d.courses); }).catch((err) => setErrors(err.errors));
    else api('/admin/post-options').then((d) => { setPost(BLANK); setCourses(d.courses); }).catch((err) => setErrors(err.errors));
  }, [slug]);

  const set = (key) => (value) => setPost((p) => ({ ...p, [key]: value }));

  async function run(action) {
    try {
      await action();
      refreshPublish();
      router.push('/admin/blog/');
    } catch (err) {
      setErrors(err.errors);
      window.scrollTo(0, 0);
    }
  }

  function submit(e) {
    e.preventDefault();
    const body = { title: post.title, slug: post.slug, description: post.description, excerpt: post.excerpt, body: post.body,
      course: post.course, author: post.author, date: post.date, published: post.published };
    run(() => (slug ? api('/admin/posts/' + slug, { method: 'PUT', body }) : api('/admin/posts', { method: 'POST', body })));
  }

  if (!post) return <><h1>{slug ? 'Post' : 'Write a post'}</h1><Messages errors={errors} /><p className="muted">Loading…</p></>;
  const words = (post.body.match(/[\p{L}\p{N}]+/gu) || []).length;
  return (
    <>
      <p className="crumbs"><Link href="/admin/blog/">Blog</Link> /</p>
      <h1>{slug ? post.title : 'Write a post'}</h1>
      <Messages errors={errors} />
      <form className="stack" onSubmit={submit}>
        <section className="card stack">
          <h2>Post</h2>
          <Field label="Title" value={post.title} onChange={set('title')} required
            hint={`${post.title.length} characters. The title is also the page heading and the line shown in Google; up to about 60 is best.`} />
          <Area label="Description for Google" value={post.description} onChange={set('description')} rows={2}
            hint={`${post.description.length} characters. One or two sentences saying what the reader will learn; up to about 155.`} />
          <Area label="Summary line" value={post.excerpt} onChange={set('excerpt')} rows={2}
            hint="Shown under the heading and on the blog list. Leave empty to use the description." />
          <Area label={`The post (${words} words)`} value={post.body} onChange={set('body')} rows={24}
            hint="Write in plain text. A blank line starts a new paragraph. The marks below add headings, lists, tips, formulas and links." />
          <table className="table">
            <thead><tr><th>Type this</th><th>To get</th></tr></thead>
            <tbody>{HELP.map(([mark, what]) => <tr key={mark}><td><code>{mark}</code></td><td>{what}</td></tr>)}</tbody>
          </table>
        </section>
        <section className="card stack">
          <h2>Details</h2>
          <div className="grid2">
            <Field label="Page address (optional)" value={post.slug} onChange={set('slug')} placeholder="made from the title"
              hint={slug ? 'Changing this changes the page address, so old links to the post stop working.' : 'Leave empty to make it from the title: /blog/your-title/'} />
            <Field label="Date" type="date" value={post.date} onChange={set('date')} hint="Leave empty for today." />
            <div className="f">
              <label htmlFor="course">Related course (optional)</label>
              <select id="course" value={post.course} onChange={(e) => set('course')(e.target.value)}>
                <option value="">None</option>
                {courses.map(([key, name]) => <option key={key} value={key}>{name}</option>)}
              </select>
              <p className="hint">Adds a link to this course at the end of the post.</p>
            </div>
            <Field label="Author (optional)" value={post.author} onChange={set('author')} placeholder="PhysicsTeach" hint="Leave empty to show the site name." />
          </div>
          <Check label="Published" hint="Switch on when the post is ready. Then press Publish to put it on the website." checked={post.published} onChange={set('published')} />
        </section>
        <div className="actions">
          <button className="btn" type="submit">{slug ? 'Save' : 'Save post'}</button>
          {slug ? (
            <button className="linkbtn danger" type="button"
              onClick={() => window.confirm('Delete this post? Its page will be removed at the next publish.') && run(() => api('/admin/posts/' + slug, { method: 'DELETE' }))}>Delete this post</button>
          ) : null}
        </div>
      </form>
    </>
  );
}

export default function BlogEditPage() {
  return <Suspense><Editor /></Suspense>;
}
