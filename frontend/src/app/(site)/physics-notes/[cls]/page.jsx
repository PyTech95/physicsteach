// Notes for one class: /physics-notes/class-11/
import { notFound } from 'next/navigation';
import { CLASSES, NotesClassPage, notesClassMeta } from '@/views/NotesPages';

export const dynamicParams = false;
export const generateStaticParams = () => CLASSES.map((cls) => ({ cls: `class-${cls}` }));

const find = (slug) => CLASSES.find((cls) => `class-${cls}` === slug);

export async function generateMetadata({ params }) {
  const cls = find((await params).cls);
  return cls ? notesClassMeta(cls) : {};
}

export default async function Page({ params }) {
  const cls = find((await params).cls);
  if (!cls) notFound();
  return <NotesClassPage cls={cls} />;
}
