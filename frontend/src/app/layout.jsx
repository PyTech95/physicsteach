// Root layout: the <html> shell shared by the website and the admin panel.
import { SITE } from '@/lib/data';

export const metadata = {
  metadataBase: new URL(SITE.base),
  icons: { icon: [{ url: '/assets/img/favicon.svg', type: 'image/svg+xml' }], apple: '/assets/img/apple-touch-icon.png' },
  verification: SITE.gsc_verification ? { google: SITE.gsc_verification } : undefined,
};

export const viewport = { themeColor: '#1F3D36', width: 'device-width', initialScale: 1 };

export default function RootLayout({ children }) {
  return (
    <html lang="en-IN">
      <body>{children}</body>
    </html>
  );
}
