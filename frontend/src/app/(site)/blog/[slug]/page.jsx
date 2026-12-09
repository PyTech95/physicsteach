// One blog post: /blog/how-to-solve-physics-numericals/
import { notFound } from 'next/navigation';
import { POSTS } from '@/lib/data';
import { BlogIndexPage, BlogPostPage, blogMeta, postMeta } from '@/views/BlogPages';

// A static build needs at least one address here, so with no posts yet a single "coming soon" page is written.
const EMPTY = 'coming-soon';

export const dynamicParams = false;
export const generateStaticParams = () => (POSTS.length ? POSTS.map((p) => ({ slug: p.slug })) : [{ slug: EMPTY }]);

export async function generateMetadata({ params }) {
  const { slug } = await params;
  const post = POSTS.find((p) => p.slug === slug);
  return post ? postMeta(post) : { ...blogMeta(), robots: { index: false, follow: true } };
}

export default async function Page({ params }) {
  const { slug } = await params;
  const post = POSTS.find((p) => p.slug === slug);
  if (post) return <BlogPostPage post={post} />;
  if (slug === EMPTY && !POSTS.length) return <BlogIndexPage />;
  notFound();
}
