/* Hacienda Villejé - contact form: send without leaving the page; plain POST still works without JavaScript. */
(function () {
  var form = document.getElementById('contact-form');
  var status = document.getElementById('contact-status');
  if (!form || !status) return;
  var MSG = {
    ok: 'Gracias. Hemos recibido tu mensaje y te responderemos pronto.',
    campos: 'Revisa tu nombre, apellidos y correo electrónico.',
    envio: 'No hemos podido enviar tu mensaje. Escríbenos a informacion@haciendavilleje.com.'
  };
  function show(code) {
    status.textContent = MSG[code] || MSG.envio;
    status.className = 'hv-form__status' + (code === 'ok' ? '' : ' is-error');
    status.hidden = false;
  }
  var q = new URLSearchParams(location.search);
  if (q.get('enviado')) show('ok'); else if (q.get('error')) show(q.get('error'));
  form.addEventListener('submit', function (e) {
    if (!window.fetch || !window.FormData) return;
    e.preventDefault();
    var btn = form.querySelector('[type=submit]');
    btn.disabled = true;
    fetch(form.action, { method: 'POST', body: new URLSearchParams(new FormData(form)), headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json().catch(function () { return { ok: false, code: 'envio' }; }); })
      .then(function (d) { show(d.ok ? 'ok' : d.code); if (d.ok) form.reset(); })
      .catch(function () { show('envio'); })
      .then(function () { btn.disabled = false; });
  });
})();
