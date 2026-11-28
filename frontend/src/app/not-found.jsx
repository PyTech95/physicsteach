// Shown for any address that is not a page (written to out/404.html by the build).
import Hero from '@/components/site/Hero';
import { JsonLd, Links, Sec } from '@/components/site/blocks';
import { BRAND } from '@/lib/data';
import SiteLayout from './(site)/layout';

export const metadata = { title: `Page not found | ${BRAND}`, description: 'This page could not be found.', robots: { index: false, follow: true } };

export default function NotFound() {
  return (
    <SiteLayout>
      <JsonLd schema={[]} />
      <Hero h1="That page is not here" lede="The link may be old or mistyped. These will get you back on track." buttons={false} />
      <Sec>
        <Links items={[['Home', '/'], ['Courses', '/courses/'], ['Chapter notes', '/physics-notes/'], ['Cities', '/physics-teacher-near-me/'], ['Contact', '/contact/']]} />
      </Sec>
    </SiteLayout>
  );
}
