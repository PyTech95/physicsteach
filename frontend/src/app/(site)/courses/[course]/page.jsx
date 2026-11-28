// One page per course: /courses/neet-physics/
import { notFound } from 'next/navigation';
import { COURSE_ORDER } from '@/lib/data';
import { cSlug } from '@/lib/paths';
import { CoursePage, courseMeta } from '@/views/CoursePages';

export const dynamicParams = false;
export const generateStaticParams = () => COURSE_ORDER.map((cs) => ({ course: cSlug(cs) }));

const find = (slug) => COURSE_ORDER.find((cs) => cSlug(cs) === slug);

export async function generateMetadata({ params }) {
  const cs = find((await params).course);
  return cs ? courseMeta(cs) : {};
}

export default async function Page({ params }) {
  const cs = find((await params).course);
  if (!cs) notFound();
  return <CoursePage cs={cs} />;
}
