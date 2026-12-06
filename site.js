/* MOVANA — navigation, scroll reveal, contact channels and form handling. No dependencies. */
(function () {
  'use strict';
  var doc = document, cfg = window.MOVANA_CONFIG || {};
  var whatsapp = String(cfg.WHATSAPP_NUMBER || '').replace(/\D/g, '');
  if (whatsapp.length < 10 || whatsapp.length > 15) whatsapp = '';
  var email = String(cfg.CONTACT_EMAIL || '').trim();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) email = '';
  var endpoint = String(cfg.FORM_ENDPOINT || '').trim();
  if (!/^https:\/\//i.test(endpoint)) endpoint = '';

  /* ---- Mobile menu ---- */
  var toggle = doc.querySelector('.nav-toggle'), panel = doc.getElementById('nav-panel');
  function setMenu(open) {
    if (!toggle || !panel) return;
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    panel.classList.toggle('open', open);
  }
  if (toggle && panel) {
    toggle.addEventListener('click', function () { setMenu(toggle.getAttribute('aria-expanded') !== 'true'); });
    doc.addEventListener('keydown', function (e) { if (e.key === 'Escape' && panel.classList.contains('open')) { setMenu(false); toggle.focus(); } });
    panel.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('a')) setMenu(false); });
    doc.addEventListener('click', function (e) {
      if (panel.classList.contains('open') && !panel.contains(e.target) && !toggle.contains(e.target)) setMenu(false);
    });
    var mq = window.matchMedia('(min-width: 62rem)');
    var onMq = function () { if (mq.matches) setMenu(false); };
    if (mq.addEventListener) mq.addEventListener('change', onMq);
  }

  /* ---- Scroll reveal (skipped for reduced motion) ---- */
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var items = doc.querySelectorAll('.reveal');
  if (!reduce && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---- Contact channels: show real links when configured, "coming soon" otherwise ---- */
  function waLink(text) { return 'https://wa.me/' + whatsapp + (text ? '?text=' + encodeURIComponent(text) : ''); }
  doc.querySelectorAll('[data-contact="whatsapp"]').forEach(function (el) {
    var soon = el.querySelector('.soon');
    if (whatsapp) {
      el.href = waLink(el.getAttribute('data-text') || 'Hello MOVANA, I would like to know more.');
      el.target = '_blank'; el.rel = 'noopener'; el.removeAttribute('aria-disabled');
      if (soon) soon.remove();
    }
  });
  doc.querySelectorAll('[data-contact="email"]').forEach(function (el) {
    var soon = el.querySelector('.soon');
    if (email) {
      el.href = 'mailto:' + email; el.removeAttribute('aria-disabled');
      if (soon) soon.remove();
    }
  });
  var anyChannel = !!(endpoint || whatsapp || email);
  doc.querySelectorAll('[data-soon-only]').forEach(function (el) { el.hidden = anyChannel; });

  /* ---- Forms ---- */
  doc.querySelectorAll('form[data-form]').forEach(function (form) {
    var kind = form.getAttribute('data-form');
    var status = form.querySelector('.form-status');
    var submit = form.querySelector('button[type="submit"]');
    function show(cls, title, body) {
      status.className = 'form-status show ' + cls;
      status.innerHTML = '';
      var h = doc.createElement('h3'); h.textContent = title;
      var p = doc.createElement('p'); p.textContent = body;
      status.appendChild(h); status.appendChild(p);
      status.setAttribute('tabindex', '-1'); status.focus({ preventScroll: false });
    }
    function validate() {
      var ok = true, first = null;
      form.querySelectorAll('.field').forEach(function (f) {
        var inp = f.querySelector('input,select,textarea'); if (!inp) return;
        var v = inp.value.trim(), bad = false;
        if (inp.required && !v) bad = true;
        if (!bad && inp.type === 'tel' && v && !/^[+()\-\s\d]{7,18}$/.test(v)) bad = true;
        if (!bad && inp.type === 'email' && v && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) bad = true;
        f.classList.toggle('invalid', bad);
        inp.setAttribute('aria-invalid', bad ? 'true' : 'false');
        if (bad) { ok = false; if (!first) first = inp; }
      });
      if (first) first.focus();
      return ok;
    }
    function summary() {
      var lines = [kind === 'society' ? 'Hello MOVANA, we would like to request a presentation.' : 'Hello MOVANA, I would like to join.'];
      form.querySelectorAll('.field').forEach(function (f) {
        var inp = f.querySelector('input,select,textarea'), lab = f.querySelector('label');
        if (inp && lab && inp.value.trim()) lines.push(lab.firstChild.textContent.trim() + ': ' + inp.value.trim());
      });
      return lines.join('\n');
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.querySelector('.hp input') && form.querySelector('.hp input').value) { show('ok', 'Thank you!', 'We have received your details.'); return; }
      if (!validate()) return;
      var text = summary();
      if (endpoint) {
        submit.disabled = true; submit.dataset.label = submit.textContent; submit.textContent = 'Sending…';
        var data = new FormData(form); data.append('_subject', 'MOVANA ' + (kind === 'society' ? 'presentation request' : 'resident interest'));
        fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
          .then(function (r) { if (!r.ok) throw new Error('bad status'); form.reset(); show('ok', 'Thank you — we have your details.', 'We will contact you once the program is approved.'); })
          .catch(function () { show('err', 'That did not go through.', 'Please try again in a moment' + (whatsapp ? ', or message us on WhatsApp.' : '.')); })
          .then(function () { submit.disabled = false; submit.textContent = submit.dataset.label; });
      } else if (whatsapp) {
        window.open(waLink(text), '_blank', 'noopener');
        show('ok', 'Almost done — WhatsApp is opening.', 'Your details are pre-filled. Tap send in WhatsApp to share them with us.');
      } else if (email) {
        window.location.href = 'mailto:' + email + '?subject=' + encodeURIComponent('MOVANA ' + (kind === 'society' ? 'presentation request' : 'resident interest')) + '&body=' + encodeURIComponent(text);
        show('ok', 'Almost done — your email app is opening.', 'Your details are pre-filled. Press send to share them with us.');
      } else {
        show('soon', 'Enquiries open very soon.', 'Thank you for your interest in MOVANA. Our enquiry line is not switched on yet, so your details have not been sent anywhere. Please check back shortly — we will be live as soon as the first program is approved.');
      }
    });
    form.addEventListener('input', function (e) {
      var f = e.target.closest && e.target.closest('.field'); if (f && f.classList.contains('invalid')) { f.classList.remove('invalid'); e.target.setAttribute('aria-invalid', 'false'); }
    });
  });
})();
