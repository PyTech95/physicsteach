/* PhysicsTeach — small behaviours only. No framework, no tracking. */
(function () {
  'use strict';

  // Mobile menu
  var btn = document.querySelector('.menu-btn');
  var drawer = document.getElementById('drawer');
  if (btn && drawer) {
    btn.addEventListener('click', function () {
      var open = drawer.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Demo form: saves the request for the admin panel (when the page names a place to send it)
  // and opens WhatsApp with the details filled in. WhatsApp opens even if the save fails.
  var form = document.getElementById('demo-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = document.getElementById('demo-msg');
      var name = form.elements.name.value.trim();
      var phone = form.elements.phone.value.replace(/[^0-9+]/g, '');
      if (!name || phone.replace(/\D/g, '').length < 10) {
        msg.textContent = 'Enter your name and a 10-digit phone number.';
        (name ? form.elements.phone : form.elements.name).focus();
        return;
      }
      msg.textContent = '';
      var api = form.getAttribute('data-api');
      if (api && window.fetch) {
        try {
          fetch(api, {
            method: 'POST', keepalive: true, headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              name: name, phone: phone, course: form.elements.course.value, area: form.elements.area.value.trim(),
              website: form.elements.website ? form.elements.website.value : '', page: location.pathname
            })
          }).catch(function () {});
        } catch (err) { /* WhatsApp still opens */ }
      }
      var lines = [
        'Hello SR Sir, I would like to book a demo class.',
        'Name: ' + name,
        'Phone: ' + phone,
        'Class / course: ' + (form.elements.course.value || 'not chosen'),
        'Area: ' + (form.elements.area.value.trim() || 'not given')
      ];
      var url = 'https://wa.me/' + form.getAttribute('data-wa') + '?text=' + encodeURIComponent(lines.join('\n'));
      var a = document.createElement('a');
      a.href = url; a.target = '_blank'; a.rel = 'noopener';
      document.body.appendChild(a); a.click(); a.remove();
      msg.textContent = 'WhatsApp should now be open with your details. If it did not open, call ' + form.getAttribute('data-phone') + '.';
    });
  }

  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Projectile demo on the home page
  var sim = document.getElementById('sim');
  if (sim) {
    var G = 10, K = 6.4, OX = 40, OY = 262, raf;
    var $ = function (id) { return document.getElementById(id); };
    var aIn = $('sim-a'), uIn = $('sim-u'), path = sim.querySelector('.sim__path'), ball = sim.querySelector('.sim__ball');
    var state = function () {
      var th = aIn.value * Math.PI / 180, u = +uIn.value;
      return { th: th, u: u, T: 2 * u * Math.sin(th) / G, R: u * u * Math.sin(2 * th) / G, H: Math.pow(u * Math.sin(th), 2) / (2 * G) };
    };
    var at = function (c, t) {
      return [OX + c.u * Math.cos(c.th) * t * K, OY - (c.u * Math.sin(c.th) * t - 0.5 * G * t * t) * K];
    };
    var put = function (p) { ball.setAttribute('cx', p[0].toFixed(1)); ball.setAttribute('cy', p[1].toFixed(1)); };
    var draw = function () {
      cancelAnimationFrame(raf);
      var c = state(), d = '';
      for (var i = 0; i <= 40; i++) { var p = at(c, c.T * i / 40); d += (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1); }
      path.setAttribute('d', d);
      $('sim-ao').textContent = aIn.value + '\u00b0';
      $('sim-uo').textContent = uIn.value + ' m/s';
      $('sim-r').textContent = c.R.toFixed(1) + ' m';
      $('sim-h').textContent = c.H.toFixed(1) + ' m';
      $('sim-t').textContent = c.T.toFixed(2) + ' s';
      put(at(c, c.T));
      return c;
    };
    var fly = function () {
      var c = draw();
      if (calm) { return; }
      var t0 = null, dur = Math.max(700, c.T * 420);
      var step = function (ts) {
        if (t0 === null) { t0 = ts; }
        var f = Math.min(1, (ts - t0) / dur);
        put(at(c, c.T * f));
        if (f < 1) { raf = requestAnimationFrame(step); }
      };
      raf = requestAnimationFrame(step);
    };
    aIn.addEventListener('input', draw);
    uIn.addEventListener('input', draw);
    $('sim-go').addEventListener('click', fly);
    draw();
  }

  // Count the headline numbers up once, when they scroll into view. The real numbers are already in the HTML.
  var nums = document.querySelectorAll('[data-count]');
  if (nums.length && 'IntersectionObserver' in window && !calm) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) { return; }
        io.unobserve(en.target);
        var el = en.target, end = +el.getAttribute('data-count'), sfx = el.getAttribute('data-suffix') || '', t0 = null;
        var tick = function (ts) {
          if (t0 === null) { t0 = ts; }
          var f = Math.min(1, (ts - t0) / 900);
          el.textContent = Math.round(end * (1 - Math.pow(1 - f, 3))) + sfx;
          if (f < 1) { requestAnimationFrame(tick); }
        };
        requestAnimationFrame(tick);
      });
    }, { threshold: 0.6 });
    nums.forEach(function (n) { io.observe(n); });
  }

  // YouTube: load the player only when asked, so pages stay fast.
  var play = document.querySelector('.yt__play');
  if (play) {
    play.addEventListener('click', function () {
      var frame = play.parentNode;
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/videoseries?list=' + frame.getAttribute('data-list') + '&autoplay=1';
      f.title = 'Latest physics classes by SR Sir on YouTube';
      f.allow = 'accelerometer; autoplay; encrypted-media; picture-in-picture';
      f.allowFullscreen = true;
      frame.innerHTML = '';
      frame.appendChild(f);
    });
  }
})();
