/* Hacienda Villejé - shared behavior: sticky header, menus, uncover footer, back to top. */
(function () {
  'use strict';
  var doc = document, root = doc.documentElement, body = doc.body;
  var header = doc.getElementById('page-header');
  var footer = doc.querySelector('.site_footer');
  var content = doc.querySelector('.content');
  var toBottom = doc.getElementById('back_to_top');
  var mobileBtn = doc.querySelector('.mobile_menu_button');
  var mobileNav = doc.getElementById('mobile-menu');
  var sideBtn = doc.querySelector('.side_menu_button_link');
  var closeBtn = doc.querySelector('.close_side_menu');

  function onScroll() {
    var y = window.pageYOffset || root.scrollTop;
    if (header) header.classList.toggle('scrolled', y > 10 && window.innerWidth > 1000);
    if (toBottom) toBottom.classList.toggle('on', y > 300);
  }

  /* footer stays fixed behind the content and is uncovered at the end of the page (desktop) */
  function layoutFooter() {
    if (!footer || !content) return;
    var on = window.innerWidth > 1000;
    root.classList.toggle('js-uncover', on);
    body.classList.toggle('js-uncover', on);
    content.style.marginBottom = on ? footer.offsetHeight + 'px' : '';
  }

  function setSide(open) {
    body.classList.toggle('side-open', open);
    if (sideBtn) sideBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  }

  if (mobileBtn && mobileNav) {
    mobileBtn.addEventListener('click', function () {
      var open = !mobileNav.classList.contains('open');
      mobileNav.classList.toggle('open', open);
      mobileBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  if (sideBtn) sideBtn.addEventListener('click', function () { setSide(!body.classList.contains('side-open')); });
  if (closeBtn) closeBtn.addEventListener('click', function () { setSide(false); });
  doc.addEventListener('keydown', function (e) { if (e.key === 'Escape') setSide(false); });
  doc.querySelector('.wrapper').addEventListener('click', function (e) {
    if (body.classList.contains('side-open') && !e.target.closest('.side_menu_button_link')) setSide(false);
  });
  if (toBottom) toBottom.addEventListener('click', function (e) {
    e.preventDefault();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', function () { layoutFooter(); onScroll(); });
  window.addEventListener('load', layoutFooter);
  layoutFooter();
  onScroll();
})();
