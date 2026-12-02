/* Work cards inside a project card.
   Hover: the clip plays inside the inset thumbnail and a small "View" label follows the cursor.
   Click: the full piece (story player, press ticker, gallery...) opens full screen. Close with ×, Esc or a click outside. */
(function () {
  function init(root) {
    root.querySelectorAll('.wcard').forEach(function (card) {
      if (card.dataset.ready) return; card.dataset.ready = '1';
      var frame = card.querySelector('.wframe'), v = card.querySelector('.wshot video');
      card.addEventListener('pointerenter', function (e) {
        if (e.pointerType !== 'mouse' || !v) return;
        if (!v.src && v.dataset.src) v.src = v.dataset.src;
        var p = v.play(); if (p && p.catch) p.catch(function () {});
        card.classList.add('playing');
      });
      card.addEventListener('pointerleave', function () {
        card.classList.remove('playing'); if (v) { v.pause(); try { v.currentTime = 0; } catch (_) {} }
      });
      frame.addEventListener('pointermove', function (e) {
        var r = frame.getBoundingClientRect();
        frame.style.setProperty('--mx', (e.clientX - r.left) + 'px'); frame.style.setProperty('--my', (e.clientY - r.top) + 'px');
      });
      card.addEventListener('click', function () {
        var d = document.getElementById(card.dataset.open); if (!d) return;
        if (!d.dataset.ready) {
          d.dataset.ready = '1';
          d.querySelector('.wclose').addEventListener('click', function () { d.close(); });
          d.addEventListener('click', function (e) { if (e.target === d) d.close(); });
          d.addEventListener('close', function () {
            d.querySelectorAll('video').forEach(function (x) { x.pause(); });
            document.documentElement.classList.remove('wdlg-open');
            card.focus({ preventScroll: true });
          });
        }
        d.showModal(); document.documentElement.classList.add('wdlg-open');
        d.scrollTop = 0;
        d.querySelectorAll('video.loop').forEach(function (x) { var p = x.play(); if (p && p.catch) p.catch(function () {}); });
        // pieces measured while hidden (story players) get a nudge to lay out at their real size
        dispatchEvent(new Event('resize'));
      });
    });
  }
  window.initWcards = function (root) { init(root || document); };
  init(document);
})();
