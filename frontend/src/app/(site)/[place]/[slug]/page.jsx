// Inside a city: a course (/physics-teacher-in-pune/neet-physics/) or an area (/physics-teacher-in-pune/kothrud/)
import { notFound } from 'next/navigation';
import { parsePlace, parseSecond, secondParams } from '@/lib/routes';
import { AreaPage, CityCoursePage, areaMeta, cityCourseMeta } from '@/views/CityPages';

export const dynamicParams = false;
export const generateStaticParams = secondParams;

function find({ place, slug }) {
  const found = parsePlace(place);
  if (!found || found.kind !== 'city') return null;
  const second = parseSecond(found.city, slug);
  return second ? { city: found.city, ...second } : null;
}

export async function generateMetadata({ params }) {
  const page = find(await params);
  if (!page) return {};
  return page.kind === 'course' ? cityCourseMeta(page.city, page.cs) : areaMeta(page.city, page.area);
}

export default async function Page({ params }) {
  const page = find(await params);
  if (!page) notFound();
  return page.kind === 'course'
    ? <CityCoursePage city={page.city} cs={page.cs} />
    : <AreaPage city={page.city} zone={page.zone} area={page.area} />;
}
