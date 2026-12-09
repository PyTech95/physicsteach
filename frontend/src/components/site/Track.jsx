'use client';
// Counts taps on the Call and WhatsApp buttons in Google Analytics (as "click_call" and "click_whatsapp").
// It is only added to the page when an Analytics ID is set under Contact details in the admin panel.
import { useEffect } from 'react';

export default function Track() {
  useEffect(() => {
    function onClick(e) {
      const link = e.target.closest ? e.target.closest('a[href]') : null;
      if (!link || typeof window.gtag !== 'function') return;
      const href = link.getAttribute('href');
      if (href.startsWith('tel:')) window.gtag('event', 'click_call', { page_path: window.location.pathname });
      else if (href.includes('wa.me/')) window.gtag('event', 'click_whatsapp', { page_path: window.location.pathname });
    }
    document.addEventListener('click', onClick);
    return () => document.removeEventListener('click', onClick);
  }, []);
  return null;
}
