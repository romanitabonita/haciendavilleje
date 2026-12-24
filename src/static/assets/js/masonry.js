/* Tiny masonry for the Sugerencias cards: puts each card (in order) in the currently shortest column. */
(function () {
  var host = document.querySelector('[data-masonry]');
  if (!host) return;
  var items = Array.prototype.slice.call(host.children);
  var last = 0;
  function cols() {
    var w = window.innerWidth;
    return w <= 783 ? 1 : w <= 1000 ? 3 : w <= 1400 ? 4 : 5;
  }
  function layout() {
    var n = cols();
    if (n === last) return;
    last = n;
    host.classList.add('is-masonry');
    host.innerHTML = '';
    var cs = [];
    for (var i = 0; i < n; i++) { var c = document.createElement('div'); c.className = 'hv-col'; host.appendChild(c); cs.push(c); }
    items.forEach(function (it) {
      var s = cs[0];
      cs.forEach(function (c) { if (c.offsetHeight < s.offsetHeight) s = c; });
      s.appendChild(it);
    });
  }
  layout();
  window.addEventListener('load', function () { last = 0; layout(); });
  window.addEventListener('resize', layout);
})();
