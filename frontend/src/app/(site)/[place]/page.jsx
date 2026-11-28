// A city: /physics-teacher-in-pune/  and  /online-physics-classes-in-pune/
import { notFound } from 'next/navigation';
import { parsePlace, placeParams } from '@/lib/routes';
import { CityPage, OnlineCityPage, cityMeta, onlineCityMeta } from '@/views/CityPages';

export const dynamicParams = false;
export const generateStaticParams = placeParams;

export async function generateMetadata({ params }) {
  const found = parsePlace((await params).place);
  if (!found) return {};
  return found.kind === 'city' ? cityMeta(found.city) : onlineCityMeta(found.city);
}

export default async function Page({ params }) {
  const found = parsePlace((await params).place);
  if (!found) notFound();
  return found.kind === 'city' ? <CityPage city={found.city} /> : <OnlineCityPage city={found.city} />;
}
