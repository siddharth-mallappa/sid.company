// Work, by type: filter the cards by tag. Footer signature writes itself once.
(function () {
  var bar = document.querySelector('.ptags-bar'), grid = document.querySelector('.pgrid');
  if (bar && grid) {
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var t = b.getAttribute('data-t');
      [].forEach.call(bar.children, function (x) { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); });
      [].forEach.call(grid.children, function (li) {
        li.hidden = !!t && (' ' + li.getAttribute('data-tags') + ' ').indexOf(' ' + t + ' ') < 0;
      });
    });
  }
  var sig = document.querySelector('.sig');
  if (sig && 'IntersectionObserver' in window) {
    var so = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { sig.classList.add('in'); so.disconnect(); } }, { threshold: 0 });
    so.observe(document.querySelector('.foot') || sig);
  } else if (sig) sig.classList.add('in');
})();
