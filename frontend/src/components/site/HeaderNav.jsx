'use client';
// The site header. It is a client component because it reacts: it marks the current section, opens the
// mobile menu, and sends the "book a demo" button to the form on this page when there is one.
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useState } from 'react';
import { Logo } from './icons';

/** Which menu entry a page belongs to. */
function currentSection(path) {
  if (path.startsWith('/online-physics-classes')) return '/online-physics-classes/';
  if (path.startsWith('/courses/')) return '/courses/';
  if (path.startsWith('/physics-notes/')) return '/physics-notes/';
  if (path.startsWith('/blog/')) return '/blog/';
  if (path.startsWith('/physics-teacher-')) return '/physics-teacher-near-me/';
  if (path.startsWith('/videos/')) return '/videos/';
  if (path.startsWith('/about-sr-sir/')) return '/about-sr-sir/';
  if (path.startsWith('/contact/')) return '/contact/';
  return '';
}

export default function HeaderNav({ nav, demoLabel, brand, teacher }) {
  const path = usePathname() || '/';
  const current = currentSection(path.endsWith('/') ? path : path + '/');
  const [open, setOpen] = useState(false);

  const items = nav.map(([name, href]) => (
    <li key={href}>
      <Link href={href} prefetch={false} aria-current={href === current ? 'page' : undefined} onClick={() => setOpen(false)}>{name}</Link>
    </li>
  ));

  function toForm(e) {
    const form = document.getElementById('book');
    if (form) {
      e.preventDefault();
      form.scrollIntoView({ behavior: 'smooth' });
    }
  }

  return (
    <header className="hdr">
      <div className="wrap hdr__in">
        <Link className="logo" href="/" prefetch={false} aria-label={`${brand} home`}>
          <Logo /><span><b>{brand}</b><span>with {teacher}</span></span>
        </Link>
        <nav className="nav" aria-label="Main"><ul>{items}</ul></nav>
        <div className="hdr__act">
          <a className="btn btn--go hdr__cta" href="/contact/#book" onClick={toForm}>{demoLabel}</a>
          <button className="menu-btn" type="button" aria-expanded={open} aria-controls="drawer" onClick={() => setOpen(!open)}><i />Menu</button>
        </div>
      </div>
      <div className={'drawer' + (open ? ' is-open' : '')} id="drawer">
        <nav className="wrap" aria-label="Menu"><ul>{items}</ul></nav>
      </div>
    </header>
  );
}
