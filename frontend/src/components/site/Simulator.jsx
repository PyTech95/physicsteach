'use client';
// The projectile demo on the home page. The default throw is drawn on the server, so it shows even before
// (or without) JavaScript; the sliders and the button take over in the browser.
import { useEffect, useRef, useState } from 'react';

function flight({ g }, angle, speed) {
  const th = (angle * Math.PI) / 180;
  return { th, u: speed, T: (2 * speed * Math.sin(th)) / g, R: (speed * speed * Math.sin(2 * th)) / g, H: (speed * Math.sin(th)) ** 2 / (2 * g) };
}

function point({ g, k, ox, oy }, c, t) {
  return [ox + c.u * Math.cos(c.th) * t * k, oy - (c.u * Math.sin(c.th) * t - 0.5 * g * t * t) * k];
}

function pathOf(sim, c) {
  let d = '';
  for (let n = 0; n <= 40; n += 1) {
    const [x, y] = point(sim, c, (c.T * n) / 40);
    d += (n ? 'L' : 'M') + x.toFixed(1) + ' ' + y.toFixed(1);
  }
  return d;
}

export default function Simulator({ sim }) {
  const [angle, setAngle] = useState(sim.angle);
  const [speed, setSpeed] = useState(sim.speed);
  const ball = useRef(null);
  const frame = useRef(0);
  const c = flight(sim, angle, speed);
  const [endX, endY] = point(sim, c, c.T);

  useEffect(() => () => cancelAnimationFrame(frame.current), []);

  function place([x, y]) {
    ball.current.setAttribute('cx', x.toFixed(1));
    ball.current.setAttribute('cy', y.toFixed(1));
  }

  function change(setter) {
    return (e) => {
      cancelAnimationFrame(frame.current);
      setter(Number(e.target.value));
    };
  }

  function throwBall() {
    cancelAnimationFrame(frame.current);
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    let start = null;
    const duration = Math.max(700, c.T * 420);
    const step = (ts) => {
      if (start === null) start = ts;
      const f = Math.min(1, (ts - start) / duration);
      place(point(sim, c, c.T * f));
      if (f < 1) frame.current = requestAnimationFrame(step);
    };
    frame.current = requestAnimationFrame(step);
  }

  const ticks = [0, 10, 20, 30, 40, 50, 60, 70, 80];
  return (
    <div className="sim" id="sim">
      <div className="sim__view">
        <svg viewBox="0 0 600 300" role="img" aria-label="Path of a thrown ball">
          <path d={`M20 ${sim.oy.toFixed(0)}H580`} />
          {ticks.map((m) => <path className="sim__tick" key={m} d={`M${(sim.ox + m * sim.k).toFixed(1)} ${sim.oy.toFixed(0)}v8`} />)}
          {[20, 40, 60, 80].map((m) => (
            <text key={m} x={(sim.ox + m * sim.k).toFixed(1)} y={(sim.oy + 26).toFixed(0)} textAnchor="middle">{m} m</text>
          ))}
          <path className="sim__path" d={pathOf(sim, c)} />
          <circle className="sim__ball" ref={ball} cx={endX.toFixed(1)} cy={endY.toFixed(0)} r="9" />
        </svg>
      </div>
      <div className="sim__ctl">
        <label htmlFor="sim-a">Angle of throw <output id="sim-ao">{angle}°</output>
          <input id="sim-a" type="range" min="20" max="70" value={angle} onChange={change(setAngle)} />
        </label>
        <label htmlFor="sim-u">Speed <output id="sim-uo">{speed} m/s</output>
          <input id="sim-u" type="range" min="10" max="28" value={speed} onChange={change(setSpeed)} />
        </label>
        <dl className="sim__out">
          <div><dt>Range</dt><dd id="sim-r">{c.R.toFixed(1)} m</dd></div>
          <div><dt>Max height</dt><dd id="sim-h">{c.H.toFixed(1)} m</dd></div>
          <div><dt>Time in air</dt><dd id="sim-t">{c.T.toFixed(2)} s</dd></div>
        </dl>
        <div className="btns"><button className="btn btn--go" type="button" id="sim-go" onClick={throwBall}>Throw the ball</button></div>
        <p className="sim__tip">Try 30° and then 60° at the same speed. The ball lands on the same spot. Class 11 explains why.</p>
      </div>
    </div>
  );
}
