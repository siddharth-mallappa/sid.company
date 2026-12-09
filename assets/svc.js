// What I do: hover (or a tap / scrolling into view on touch) plays each category's hand-drawn animation,
// and lights up the companies where that work happened.
(function () {
  var list = document.querySelector('#what .svc');
  if (!list) return;
  var rows = document.querySelector('#work .rows');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var touch = matchMedia('(hover: none)').matches;

  // Product marketing: the cursor needs the word's width to drag to its far corner
  var pmw = list.querySelector('[data-cat="pm"] .svc-w');
  if (pmw) { var setW = function () { pmw.parentNode.style.setProperty('--w', pmw.offsetWidth + 'px'); }; setW(); if (document.fonts) document.fonts.ready.then(setW); }

  // Brand: split into letters; each tick, letters try on a colour, a texture or a typeface
  var brand = list.querySelector('[data-cat="brand"] .svc-w');
  var letters = [];
  if (brand) {
    var word = brand.textContent; brand.textContent = '';
    for (var i = 0; i < word.length; i++) {
      var l = document.createElement('span'); l.className = 'svc-l';
      l.innerHTML = '<span class="a"></span><span class="b" aria-hidden="true"></span>';
      l.firstChild.textContent = word[i];
      l.lastChild.textContent = word[i];
      brand.appendChild(l); letters.push(l);
    }
    brand.setAttribute('aria-label', word);
  }
  var timer = null, step = 0;
  function shuffle() {
    step++;
    letters.forEach(function (l, i) {
      var r = (i * 5 + step * 7 + (step >> 1) * i) % 9;   // deterministic but lively
      if (r < 6) { l.setAttribute('data-s', r); l.lastChild.textContent = (r + i) % 2 ? l.firstChild.textContent.toUpperCase() : l.firstChild.textContent.toLowerCase(); }
      else l.removeAttribute('data-s');
    });
  }
  function brandOn() { if (reduce || timer) return; shuffle(); timer = setInterval(shuffle, 240); }
  function brandOff() { clearInterval(timer); timer = null; letters.forEach(function (l) { l.removeAttribute('data-s'); }); }

  function on(el) {
    el.classList.add('on');
    if (rows) rows.setAttribute('data-active', el.getAttribute('data-cat'));
    if (el.getAttribute('data-cat') === 'brand') brandOn();
  }
  function off(el) {
    el.classList.remove('on');
    if (rows) rows.removeAttribute('data-active');
    if (el.getAttribute('data-cat') === 'brand') brandOff();
  }
  [].forEach.call(list.querySelectorAll('.svc-i'), function (el) {
    el.addEventListener('pointerenter', function (e) { if (e.pointerType !== 'touch') on(el); });
    el.addEventListener('pointerleave', function (e) { if (e.pointerType !== 'touch') off(el); });
    el.addEventListener('focus', function () { on(el); });
    el.addEventListener('blur', function () { off(el); });
  });

  // Touch screens: play each one once as it scrolls into view
  if (touch && 'IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target; io.unobserve(el);
        el.classList.add('play');
        if (el.getAttribute('data-cat') === 'brand') { brandOn(); setTimeout(brandOff, 1800); }
        setTimeout(function () { el.classList.remove('play'); }, 2400);
      });
    }, { threshold: .9 });
    [].forEach.call(list.querySelectorAll('.svc-i'), function (el) { io.observe(el); });
  }

  // Footer signature writes itself once
  var sig = document.querySelector('.sig');
  if (sig && 'IntersectionObserver' in window) {
    // watch the footer, not the signature: its own clip hides it from the observer
    var so = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { sig.classList.add('in'); so.disconnect(); } }, { threshold: 0 });
    so.observe(document.querySelector('.foot') || sig);
  } else if (sig) sig.classList.add('in');
})();
