// Layout of the public website: top strip, header, page, footer and the Call / WhatsApp bar on phones.
import Script from 'next/script';
import { preload } from 'react-dom';
import '@/styles/site.css';
import Footer from '@/components/site/Footer';
import HeaderNav from '@/components/site/HeaderNav';
import Track from '@/components/site/Track';
import { ChatBubbleIcon, PhoneIcon } from '@/components/site/icons';
import { BRAND, DEMO, PHONE, SITE, T, TEL, WA } from '@/lib/data';
import { tx } from '@/lib/text';

const NAV = [['Online Classes', '/online-physics-classes/'], ['Courses', '/courses/'], ['Notes', '/physics-notes/'], ['Blog', '/blog/'],
  ['Cities', '/physics-teacher-near-me/'], ['Videos', '/videos/'], ['About SR Sir', '/about-sr-sir/'], ['Contact', '/contact/']];

export default function SiteLayout({ children }) {
  preload('/assets/fonts/gabarito.woff2', { as: 'font', type: 'font/woff2', crossOrigin: 'anonymous' });
  preload('/assets/fonts/hind-400.woff2', { as: 'font', type: 'font/woff2', crossOrigin: 'anonymous' });
  return (
    <>
      <a className="skip" href="#main">Skip to content</a>
      <div className="topbar">
        <div className="wrap">
          <span>{tx('topbar')}</span>
          <span className="topbar__r"><a href={TEL}>{PHONE}</a><a href={SITE.youtube} rel="noopener">YouTube channel</a></span>
        </div>
      </div>
      <HeaderNav nav={NAV} demoLabel={DEMO} brand={BRAND} teacher={T} />
      <main id="main">{children}</main>
      <Footer />
      <div className="bar">
        <a className="btn btn--line" href={TEL}><PhoneIcon />Call</a>
        <a className="btn btn--go" href={WA} rel="noopener"><ChatBubbleIcon />WhatsApp</a>
      </div>
      {SITE.ga4_id ? (
        <>
          <Script src={`https://www.googletagmanager.com/gtag/js?id=${SITE.ga4_id}`} strategy="afterInteractive" />
          <Script id="ga4" strategy="afterInteractive">
            {`window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','${SITE.ga4_id}');`}
          </Script>
          <Track />
        </>
      ) : null}
    </>
  );
}
