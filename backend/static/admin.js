/* PhysicsTeach admin: confirm before removing things, and follow a rebuild. */
(function () {
  'use strict';
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-confirm]');
    if (b && !window.confirm(b.getAttribute('data-confirm'))) { e.preventDefault(); }
  });

  var pub = document.getElementById('pub');
  if (pub && pub.getAttribute('data-status') === 'building') {
    var state = document.getElementById('pub-state'), msg = document.getElementById('pub-msg'), btn = document.getElementById('pub-btn');
    var poll = function () {
      fetch('/admin/publish/status', { credentials: 'same-origin' }).then(function (r) { return r.json(); }).then(function (s) {
        if (s.status === 'building') {
          state.textContent = 'Rebuilding the website… ' + s.seconds + ' seconds';
          setTimeout(poll, 1500);
          return;
        }
        btn.disabled = false;
        msg.hidden = !s.message;
        msg.textContent = s.message;
        if (s.status === 'ok') {
          state.textContent = 'Published. The website now shows your changes.';
          msg.className = 'flash';
        } else {
          state.textContent = 'The rebuild failed, so the website was left unchanged.';
          msg.className = 'flash flash--error';
        }
      }).catch(function () { setTimeout(poll, 3000); });
    };
    setTimeout(poll, 1000);
  }
})();
