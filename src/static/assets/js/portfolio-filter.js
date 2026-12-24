/* Hacienda Villejé - home portfolio filter (replaces the theme's isotope/mixitup filter). */
(function () {
  'use strict';
  Array.prototype.forEach.call(document.querySelectorAll('[data-portfolio]'), function (box) {
    var buttons = Array.prototype.slice.call(box.querySelectorAll('[data-filter]'));
    var items = Array.prototype.slice.call(box.querySelectorAll('[data-category]'));
    var empty = box.querySelector('.hv-projects__empty');
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var f = btn.getAttribute('data-filter');
        var shown = 0;
        buttons.forEach(function (b) {
          var on = b === btn;
          b.classList.toggle('is-current', on);
          b.setAttribute('aria-pressed', on ? 'true' : 'false');
        });
        items.forEach(function (it) {
          var show = f === 'all' || it.getAttribute('data-category') === f;
          it.hidden = !show;
          if (show) shown++;
        });
        if (empty) empty.hidden = shown > 0;
      });
    });
  });
})();
