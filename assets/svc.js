// What I do: hover (or a tap / scrolling into view on touch) plays each category's hand-drawn animation,
// and lights up the companies where that work happened.
(function () {
  var list = document.querySelector('#what .svc');
  if (!list) return;
  var rows = document.querySelector('#work .rows');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var touch = matchMedia('(hover: none)').matches;

  // Brand: split into letters, each with a handwritten twin that swaps in, a few at a time
  var brand = list.querySelector('[data-cat="brand"] .svc-w');
  var letters = [];
  if (brand) {
    var word = brand.textContent; brand.textContent = '';
    for (var i = 0; i < word.length; i++) {
      var l = document.createElement('span'); l.className = 'svc-l';
      l.innerHTML = '<span class="a"></span><span class="b" aria-hidden="true"></span>';
      l.firstChild.textContent = word[i];
      l.lastChild.textContent = i % 2 ? word[i].toUpperCase() : word[i].toLowerCase();
      l.lastChild.style.setProperty('--r', ((i * 37) % 7 - 3) + 'deg');
      brand.appendChild(l); letters.push(l);
    }
    brand.setAttribute('aria-label', word);
  }
  var timer = null, step = 0;
  function shuffle() {
    step++;
    letters.forEach(function (l, i) { l.classList.toggle('on', i === step % letters.length); });
  }
  function brandOn() { if (reduce || timer) return; shuffle(); timer = setInterval(shuffle, 150); }
  function brandOff() { clearInterval(timer); timer = null; letters.forEach(function (l) { l.classList.remove('on'); }); }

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
