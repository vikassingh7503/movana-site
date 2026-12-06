/* MOVANA — navigation, scroll reveal, contact channels and enquiry forms. No dependencies.
   Enquiry forms (resident interest, society presentation) validate, then open WhatsApp prefilled
   (or a prefilled email if only an email is configured). Nothing is posted to any server. */
(function () {
  'use strict';
  var doc = document, cfg = window.MOVANA_CONFIG || {};
  var whatsapp = String(cfg.whatsappNumber || '').replace(/\D/g, '');
  if (!/^\d{10,15}$/.test(whatsapp) || /X/i.test(String(cfg.whatsappNumber || ''))) whatsapp = '';
  var email = String(cfg.contactEmail || '').trim();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) email = '';
  var brand = cfg.brandName || 'MOVANA';

  /* ---- Config-driven text ---- */
  ['societyName', 'societyLocation', 'brandName'].forEach(function (k) {
    if (!cfg[k]) return;
    doc.querySelectorAll('[data-cfg="' + k + '"]').forEach(function (el) { el.textContent = cfg[k]; });
  });
  doc.querySelectorAll('input[data-cfg-society]').forEach(function (el) {
    if (cfg.societyName) el.value = cfg.societyName + (cfg.societyLocation ? ', ' + cfg.societyLocation : '');
  });
  var yr = doc.getElementById('year'); if (yr) yr.textContent = new Date().getFullYear();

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
    doc.addEventListener('click', function (e) { if (panel.classList.contains('open') && !panel.contains(e.target) && !toggle.contains(e.target)) setMenu(false); });
    var mq = window.matchMedia('(min-width: 62rem)');
    if (mq.addEventListener) mq.addEventListener('change', function () { if (mq.matches) setMenu(false); });
  }

  /* ---- Scroll reveal (skipped for reduced motion) ---- */
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var items = doc.querySelectorAll('.reveal');
  if (!reduce && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else { items.forEach(function (el) { el.classList.add('in'); }); }

  /* ---- Contact channels ---- */
  function waLink(text) { return 'https://wa.me/' + whatsapp + (text ? '?text=' + encodeURIComponent(text) : ''); }
  doc.querySelectorAll('[data-contact="whatsapp"]').forEach(function (el) {
    var soon = el.querySelector('.soon');
    if (whatsapp) {
      el.href = waLink(el.getAttribute('data-text') || 'Hello ' + brand + ', I would like to know more about your community wellness sessions.');
      el.target = '_blank'; el.rel = 'noopener noreferrer'; el.removeAttribute('aria-disabled'); if (soon) soon.remove();
    }
  });
  doc.querySelectorAll('[data-contact="email"]').forEach(function (el) {
    var soon = el.querySelector('.soon');
    if (email) { el.href = 'mailto:' + email; el.removeAttribute('aria-disabled'); if (soon) soon.remove(); }
  });
  var wfloat = doc.getElementById('whatsappFloat');
  if (wfloat && whatsapp) {
    wfloat.href = waLink('Hello ' + brand + ', I would like to know more about your community wellness sessions.');
    wfloat.target = '_blank'; wfloat.rel = 'noopener noreferrer'; wfloat.hidden = false;
  }
  var anyChannel = !!(whatsapp || email);
  doc.querySelectorAll('[data-soon-only]').forEach(function (el) { el.hidden = anyChannel; });

  /* ---- Enquiry forms ---- */
  doc.querySelectorAll('form[data-form]').forEach(function (form) {
    var kind = form.getAttribute('data-form');
    var heading = kind === 'society' ? brand + ' — Society Presentation Enquiry' : brand + ' — Resident Interest';
    var status = form.querySelector('.form-status');
    function show(cls, title, body) {
      status.className = 'form-status show ' + cls; status.innerHTML = '';
      var h = doc.createElement('h3'); h.textContent = title; var p = doc.createElement('p'); p.textContent = body;
      status.appendChild(h); status.appendChild(p); status.setAttribute('tabindex', '-1'); status.focus();
    }
    function validate() {
      var ok = true, first = null;
      form.querySelectorAll('.field').forEach(function (f) {
        var inp = f.querySelector('input,select,textarea'); if (!inp) return;
        var v = inp.type === 'checkbox' ? (inp.checked ? '1' : '') : inp.value.trim(), bad = false;
        if (inp.required && !v) bad = true;
        if (!bad && inp.type === 'tel' && v && !/^[0-9+() \-]{8,18}$/.test(v)) bad = true;
        if (!bad && inp.type === 'email' && v && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) bad = true;
        f.classList.toggle('invalid', bad); inp.setAttribute('aria-invalid', bad ? 'true' : 'false');
        if (bad) { ok = false; if (!first) first = inp; }
      });
      if (first) first.focus();
      return ok;
    }
    function message() {
      var lines = [heading];
      form.querySelectorAll('.field').forEach(function (f) {
        var inp = f.querySelector('input,select,textarea'), lab = f.querySelector('label');
        if (!inp || inp.type === 'checkbox' || !lab || !inp.value.trim()) return;
        lines.push(lab.firstChild.textContent.trim() + ': ' + inp.value.trim());
      });
      return lines.join('\n');
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.querySelector('.hp input') && form.querySelector('.hp input').value) return;
      if (!validate()) return;
      var text = message();
      if (whatsapp) {
        show('ok', 'Opening WhatsApp with your enquiry.', 'Please review the message and press Send there.');
        window.open(waLink(text), '_blank', 'noopener,noreferrer');
      } else if (email) {
        show('ok', 'Opening your email app with your enquiry.', 'Please review the message and press Send there.');
        window.location.href = 'mailto:' + email + '?subject=' + encodeURIComponent(heading) + '&body=' + encodeURIComponent(text);
      } else {
        show('soon', 'Our enquiry line is opening very soon.', 'Thank you for your interest in ' + brand + '. WhatsApp enquiries are not connected yet, so nothing has been sent. Please check back shortly.');
      }
    });
    form.addEventListener('input', function (e) {
      var f = e.target.closest && e.target.closest('.field'); if (f && f.classList.contains('invalid')) { f.classList.remove('invalid'); e.target.setAttribute('aria-invalid', 'false'); }
    });
    form.addEventListener('change', function (e) {
      var f = e.target.closest && e.target.closest('.field'); if (f && f.classList.contains('invalid')) { f.classList.remove('invalid'); e.target.setAttribute('aria-invalid', 'false'); }
    });
  });
})();
