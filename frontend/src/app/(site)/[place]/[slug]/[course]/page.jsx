// A course in an area: /physics-teacher-in-pune/kothrud/neet-physics/
import { notFound } from 'next/navigation';
import { parsePlace, parseSecond, parseThird, thirdParams } from '@/lib/routes';
import { AreaCoursePage, areaCourseMeta } from '@/views/CityPages';

export const dynamicParams = false;
export const generateStaticParams = thirdParams;

function find({ place, slug, course }) {
  const found = parsePlace(place);
  if (!found || found.kind !== 'city') return null;
  const second = parseSecond(found.city, slug);
  if (!second || second.kind !== 'area') return null;
  const cs = parseThird(found.city, course);
  return cs ? { city: found.city, zone: second.zone, area: second.area, cs } : null;
}

export async function generateMetadata({ params }) {
  const page = find(await params);
  return page ? areaCourseMeta(page.city, page.area, page.cs) : {};
}

export default async function Page({ params }) {
  const page = find(await params);
  if (!page) notFound();
  return <AreaCoursePage {...page} />;
}
