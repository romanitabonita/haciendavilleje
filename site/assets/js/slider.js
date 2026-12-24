/* Hacienda Villejé - image slider: crossfade, arrows, dots, autoplay (data-interval ms), swipe. */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function init(root) {
    var slides = Array.prototype.slice.call(root.querySelectorAll('.hv-slide'));
    if (slides.length < 2) return;
    var dotsBox = root.querySelector('.hv-slider__dots');
    var prev = root.querySelector('.hv-slider__nav--prev');
    var next = root.querySelector('.hv-slider__nav--next');
    var interval = parseInt(root.getAttribute('data-interval'), 10) || 0;
    var index = Math.max(0, slides.findIndex(function (s) { return s.classList.contains('is-active'); }));
    var timer = null;
    var dots = [];

    slides.forEach(function (slide, i) {
      slide.setAttribute('role', 'group');
      slide.setAttribute('aria-roledescription', 'diapositiva');
      slide.setAttribute('aria-label', (i + 1) + ' de ' + slides.length);
      if (dotsBox) {
        var b = document.createElement('button');
        b.type = 'button';
        b.setAttribute('aria-label', 'Ir a la imagen ' + (i + 1));
        b.addEventListener('click', function () { go(i); restart(); });
        dotsBox.appendChild(b);
        dots.push(b);
      }
    });

    function go(i) {
      index = (i + slides.length) % slides.length;
      slides.forEach(function (s, k) {
        var on = k === index;
        s.classList.toggle('is-active', on);
        s.setAttribute('aria-hidden', on ? 'false' : 'true');
        var img = s.querySelector('img[loading="lazy"]');
        if (on && img) img.loading = 'eager';
        Array.prototype.forEach.call(s.querySelectorAll('a,button'), function (el) { el.tabIndex = on ? 0 : -1; });
      });
      dots.forEach(function (d, k) {
        d.classList.toggle('is-active', k === index);
        d.setAttribute('aria-current', k === index ? 'true' : 'false');
      });
    }
    function stop() { if (timer) { clearInterval(timer); timer = null; } }
    function start() { if (interval && !reduce) timer = setInterval(function () { go(index + 1); }, interval); }
    function restart() { stop(); start(); }

    if (prev) prev.addEventListener('click', function () { go(index - 1); restart(); });
    if (next) next.addEventListener('click', function () { go(index + 1); restart(); });
    root.addEventListener('mouseenter', stop);
    root.addEventListener('mouseleave', restart);
    root.addEventListener('focusin', stop);
    root.addEventListener('focusout', restart);
    document.addEventListener('visibilitychange', function () { if (document.hidden) stop(); else restart(); });

    var x0 = null;
    root.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    root.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 40) { go(index + (dx < 0 ? 1 : -1)); restart(); }
      x0 = null;
    });

    go(index);
    start();
  }

  Array.prototype.forEach.call(document.querySelectorAll('.hv-slider'), init);
})();
