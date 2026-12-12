// Search-engine details for a page: the <head> tags (through Next.js metadata) and the schema.org data.
import { ALMA, ORG_ID, PERSON_ID, SITE, T, TF } from './data';
import { NOINDEX_TIERS } from './config';
import { fitDesc } from './util';

/** Next.js metadata for one page. `tier` is the page type (see lib/config.js). */
export function pageMeta({ path, title, desc, tier = 'core', noindex = false }) {
  const url = SITE.base + path;
  const hidden = noindex || NOINDEX_TIERS.includes(tier);
  const description = fitDesc(desc);
  return {
    title,
    description,
    alternates: { canonical: url },
    robots: hidden ? { index: false, follow: true } : { index: true, follow: true, 'max-image-preview': 'large' },
    openGraph: { type: 'website', siteName: SITE.brand, title, description, url, locale: 'en_IN',
      images: [SITE.base + '/assets/img/og.png'] },
    twitter: { card: 'summary_large_image' },
  };
}

export function orgSchema() {
  const addr = { '@type': 'PostalAddress', addressLocality: SITE.base_city, addressRegion: 'Bihar', addressCountry: 'IN' };
  if (SITE.show_address) addr.streetAddress = SITE.address_lines.slice(0, 1).join(', ');
  return [
    { '@type': 'EducationalOrganization', '@id': ORG_ID, name: SITE.brand, url: SITE.base + '/',
      logo: SITE.base + '/assets/img/icon-512.png', image: SITE.base + '/assets/img/og.png',
      description: `Live online physics classes with ${T} (${TF}) for Classes 9 to 12, IIT-JEE and NEET.`,
      telephone: SITE.phone_tel, email: SITE.email, address: addr,
      areaServed: { '@type': 'Country', name: 'India' }, sameAs: [SITE.youtube], founder: { '@id': PERSON_ID } },
    { '@type': 'Person', '@id': PERSON_ID, name: TF, alternateName: T, jobTitle: 'Physics teacher',
      alumniOf: { '@type': 'CollegeOrUniversity', name: ALMA }, knowsAbout: ['Physics', 'IIT-JEE physics', 'NEET physics'],
      worksFor: { '@id': ORG_ID }, sameAs: [SITE.youtube] },
    { '@type': 'WebSite', '@id': SITE.base + '/#site', url: SITE.base + '/', name: SITE.brand,
      publisher: { '@id': ORG_ID }, inLanguage: 'en-IN' },
  ];
}

/** crumbs: [[name, path], ...] for the pages above this one. */
export function crumbSchema(crumbs, hereName, herePath) {
  return { '@type': 'BreadcrumbList', itemListElement: [...crumbs, [hereName, herePath]].map(([name, path], i) => (
    { '@type': 'ListItem', position: i + 1, name, item: SITE.base + path })) };
}

export function faqSchema(faqs) {
  return { '@type': 'FAQPage', mainEntity: faqs.map(([q, a]) => (
    { '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) };
}

export function serviceSchema(name, desc, path, place) {
  return { '@type': 'Service', name, description: desc, serviceType: 'Online physics classes', url: SITE.base + path,
    provider: { '@id': ORG_ID }, areaServed: { '@type': 'Place', name: place },
    availableChannel: { '@type': 'ServiceChannel', name: 'Live online class',
      servicePhone: { '@type': 'ContactPoint', telephone: SITE.phone_tel } } };
}

export function courseSchema(name, desc, path) {
  return { '@type': 'Course', name, description: desc, url: SITE.base + path, provider: { '@id': ORG_ID },
    hasCourseInstance: { '@type': 'CourseInstance', courseMode: 'Online', instructor: { '@id': PERSON_ID } } };
}
