// Notes for one chapter: /physics-notes/class-11/motion-in-a-plane/
import { notFound } from 'next/navigation';
import { CHAPTERS } from '@/lib/data';
import { ChapterPage, chapterMeta } from '@/views/NotesPages';

export const dynamicParams = false;
export const generateStaticParams = () => CHAPTERS.map((ch) => ({ cls: `class-${ch.cls}`, chapter: ch.slug }));

const find = ({ cls, chapter }) => CHAPTERS.find((ch) => `class-${ch.cls}` === cls && ch.slug === chapter);

export async function generateMetadata({ params }) {
  const ch = find(await params);
  return ch ? chapterMeta(ch) : {};
}

export default async function Page({ params }) {
  const ch = find(await params);
  if (!ch) notFound();
  return <ChapterPage ch={ch} />;
}
