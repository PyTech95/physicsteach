'use client';
// One headline number on the home page. The real number is in the HTML; in the browser it counts up once
// when it scrolls into view (unless the visitor has asked for reduced motion).
import { useEffect, useRef } from 'react';

export default function Stat({ value, suffix = '', text, label }) {
  const ref = useRef(null);
  useEffect(() => {
    const el = ref.current;
    const calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!el || calm || !('IntersectionObserver' in window)) return undefined;
    const io = new IntersectionObserver((entries) => {
      if (!entries[0].isIntersecting) return;
      io.disconnect();
      let start = null;
      const tick = (ts) => {
        if (start === null) start = ts;
        const f = Math.min(1, (ts - start) / 900);
        el.textContent = Math.round(value * (1 - (1 - f) ** 3)) + suffix;
        if (f < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }, { threshold: 0.6 });
    io.observe(el);
    return () => io.disconnect();
  }, [value, suffix]);
  return <li><b ref={ref}>{text ?? value + suffix}</b><span>{label}</span></li>;
}
