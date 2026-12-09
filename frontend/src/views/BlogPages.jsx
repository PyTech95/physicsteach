// The blog: the list of posts and one page per post. Posts are written in the admin panel (Blog).
import { JsonLd, Links, Sec, SiteLink } from '@/components/site/blocks';
import DemoBox from '@/components/site/DemoBox';
import Hero from '@/components/site/Hero';
import RichText from '@/components/site/RichText';
import { cName, cOne, formCourse } from '@/lib/courses';
import { BRAND, COURSES, ORG_ID, POSTS, SITE, T } from '@/lib/data';
import { coursePath } from '@/lib/paths';
import { crumbSchema, pageMeta } from '@/lib/seo';
import { ttl } from '@/lib/util';

const HOME = [['Home', '/']];
const BLOG = [...HOME, ['Blog', '/blog/']];
export const postPath = (post) => `/blog/${post.slug}/`;

function niceDate(date) {
  return new Date(date + 'T00:00:00Z').toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
}

/** Cards for a list of posts. Used on the blog page and on the home page. */
export function PostCards({ posts }) {
  return (
    <ul className="posts">
      {posts.map((p) => (
        <li key={p.slug}>
          <SiteLink className="postcard" href={postPath(p)}>
            <span className="postcard__date">{niceDate(p.date)}</span>
            <h3>{p.title}</h3>
            <p>{p.excerpt}</p>
            <span className="card__go">Read the post</span>
          </SiteLink>
        </li>
      ))}
    </ul>
  );
}

// ------------------------------------------------------------------ all posts
export const blogMeta = () => pageMeta({
  path: '/blog/', tier: 'blog', noindex: !POSTS.length,
  title: ttl('Physics Blog: Study Methods and Exam Advice for 9–12, JEE, NEET', [' | ' + BRAND]),
  desc: `Articles from ${BRAND} on how to study physics, solve numericals and prepare for boards, IIT-JEE and NEET, with worked examples.`,
});

export function BlogIndexPage() {
  return (
    <>
      <JsonLd schema={[crumbSchema(HOME, 'Blog', '/blog/')]} />
      <Hero h1="Physics blog" lede="How to study physics, how to solve the problems that trip students up, and how to prepare for boards, IIT-JEE and NEET."
        buttons={false} crumbs={HOME} here="Blog" />
      <Sec>
        {POSTS.length ? <PostCards posts={POSTS} /> : <p>The first posts are being written. Please check back soon.</p>}
      </Sec>
      <DemoBox />
    </>
  );
}

// ------------------------------------------------------------------ one post
export const postMeta = (post) => pageMeta({
  path: postPath(post), tier: 'blog', title: ttl(post.title, [' | ' + BRAND]), desc: post.description,
});

export function BlogPostPage({ post }) {
  const path = postPath(post);
  const course = post.course && COURSES[post.course] ? post.course : '';
  const others = POSTS.filter((p) => p.slug !== post.slug).slice(0, 4);
  const author = post.author || BRAND;
  const schema = [
    { '@type': 'BlogPosting', headline: post.title, description: post.description, url: SITE.base + path,
      mainEntityOfPage: SITE.base + path, datePublished: post.date, dateModified: String(post.updated_at || post.date).slice(0, 10),
      image: SITE.base + '/assets/img/og.png', inLanguage: 'en-IN',
      author: post.author ? { '@type': 'Person', name: post.author } : { '@id': ORG_ID }, publisher: { '@id': ORG_ID } },
    crumbSchema(BLOG, post.title, path),
  ];
  return (
    <>
      <JsonLd schema={schema} />
      <Hero h1={post.title} lede={post.excerpt} buttons={false} crumbs={BLOG} here={post.title} />
      <Sec cls="sec--white">
        <article className="post prose">
          <p className="post__meta">{niceDate(post.date)} · {author}</p>
          <RichText body={post.body} />
        </article>
      </Sec>
      {course ? (
        <Sec>
          <h2>Want this taught live?</h2>
          <p className="sec__intro">{cOne(course)}</p>
          <p><SiteLink className="btn btn--line" href={coursePath(course)}>See the {cName(course)} course with {T}</SiteLink></p>
        </Sec>
      ) : null}
      {others.length ? (
        <Sec>
          <h2>More from the blog</h2>
          <Links items={[...others.map((p) => [p.title, postPath(p)]), ['All blog posts', '/blog/']]} />
        </Sec>
      ) : null}
      <DemoBox course={course ? formCourse(course) : ''} />
    </>
  );
}
