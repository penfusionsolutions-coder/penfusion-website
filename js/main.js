/* PenFusion Solutions site scripts: mobile menu, industry tabs, scroll reveal,
   contact form validation and submission. No dependencies. */

// Paste your Calendly / Google Calendar booking link here to show a booking button.
var BOOKING_URL = '';

(function () {
  'use strict';

  // ---- Footer year
  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  // ---- Mobile menu
  var toggle = document.getElementById('menu-toggle');
  var menu = document.getElementById('mobile-menu');
  function setMenu(open) {
    menu.classList.toggle('hidden', !open);
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    toggle.querySelector('.icon-open').classList.toggle('hidden', open);
    toggle.querySelector('.icon-close').classList.toggle('hidden', !open);
  }
  if (toggle && menu) {
    toggle.addEventListener('click', function () { setMenu(menu.classList.contains('hidden')); });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !menu.classList.contains('hidden')) { setMenu(false); toggle.focus(); }
    });
    window.matchMedia('(min-width: 1024px)').addEventListener('change', function (m) { if (m.matches) setMenu(false); });
  }

  // ---- Industry tabs (WAI-ARIA tabs pattern with arrow-key support)
  var tablist = document.getElementById('industry-tabs');
  if (tablist) {
    var tabs = Array.prototype.slice.call(tablist.querySelectorAll('[role="tab"]'));
    var select = function (i, focus) {
      tabs.forEach(function (t, j) {
        var on = i === j;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tabs[i].focus();
    };
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(i); });
      t.addEventListener('keydown', function (e) {
        var n = tabs.length, k = e.key;
        if (k === 'ArrowRight' || k === 'ArrowDown') { e.preventDefault(); select((i + 1) % n, true); }
        else if (k === 'ArrowLeft' || k === 'ArrowUp') { e.preventDefault(); select((i - 1 + n) % n, true); }
        else if (k === 'Home') { e.preventDefault(); select(0, true); }
        else if (k === 'End') { e.preventDefault(); select(n - 1, true); }
      });
    });
  }

  // ---- Scroll reveal (content stays visible without JS or IntersectionObserver)
  var reveals = document.querySelectorAll('.reveal');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!('IntersectionObserver' in window) || reduce) {
    reveals.forEach(function (el) { el.classList.add('is-visible'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-visible'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  }

  // ---- Booking link
  if (BOOKING_URL) {
    var link = document.getElementById('booking-link');
    link.href = BOOKING_URL;
    link.hidden = false;
    document.getElementById('booking-text').textContent = 'Choose a 30-minute slot that suits you.';
    var card = document.getElementById('booking-card');
    card.classList.remove('border-dashed');
  }

  // ---- "Hire Talent" / "Find a Job" buttons preselect the form's challenge
  var challenge = document.getElementById('f-challenge');
  document.querySelectorAll('[data-challenge]').forEach(function (a) {
    a.addEventListener('click', function () {
      challenge.value = a.getAttribute('data-challenge') === 'hire' ? 'Hiring talent (employer)' : 'Finding a job (candidate)';
      validate(challenge);
    });
  });

  // ---- Contact form
  var form = document.getElementById('contact-form');
  if (!form) return;
  var success = document.getElementById('form-success');
  var status = document.getElementById('form-status');
  var submit = form.querySelector('button[type="submit"]');
  var submitText = submit.textContent;
  var fields = Array.prototype.slice.call(form.querySelectorAll('.field'));
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  function message(el) {
    var v = el.value.trim();
    if (el.required && !v) {
      return { 'f-name': 'Please enter your name.', 'f-email': 'Please enter your work email.', 'f-company': 'Please enter your company name.',
        'f-challenge': 'Please choose the option that fits best.', 'f-message': 'Please tell us a little about what you need.' }[el.id];
    }
    if (el.type === 'email' && !EMAIL_RE.test(v)) return 'Please enter a valid email address, like name@company.com.';
    if (el.minLength > 0 && v.length < el.minLength) {
      return el.tagName === 'TEXTAREA' ? 'A little more detail helps us prepare (at least ' + el.minLength + ' characters).' : 'Please enter at least ' + el.minLength + ' characters.';
    }
    return '';
  }

  function validate(el) {
    var msg = message(el);
    var err = document.getElementById(el.id + '-err');
    el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    err.textContent = msg;
    err.hidden = !msg;
    el.dataset.touched = '1';
    return !msg;
  }

  fields.forEach(function (el) {
    el.addEventListener('blur', function () { if (el.value.trim() || el.dataset.touched) validate(el); });
    el.addEventListener('input', function () { if (el.dataset.touched) validate(el); });
    el.addEventListener('change', function () { if (el.tagName === 'SELECT') validate(el); });
  });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    status.hidden = true;
    var firstBad = null;
    fields.forEach(function (el) { if (!validate(el) && !firstBad) firstBad = el; });
    if (firstBad) { firstBad.focus(); return; }

    submit.disabled = true;
    submit.textContent = 'Sending…';
    fetch(form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), {
      method: 'POST',
      headers: { Accept: 'application/json' },
      body: new FormData(form)
    })
      .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
      .then(function (res) {
        if (!res.ok || String(res.d.success) !== 'true') throw new Error(res.d.message || 'send failed');
        form.hidden = true;
        success.hidden = false;
        success.focus();
      })
      .catch(function () {
        status.textContent = 'Sorry, your message could not be sent. Please try again, or email info@penfusionsolutions.com directly.';
        status.hidden = false;
      })
      .then(function () { submit.disabled = false; submit.textContent = submitText; });
  });

  document.getElementById('form-reset').addEventListener('click', function () {
    form.reset();
    fields.forEach(function (el) {
      delete el.dataset.touched;
      el.removeAttribute('aria-invalid');
      document.getElementById(el.id + '-err').hidden = true;
    });
    success.hidden = true;
    form.hidden = false;
    fields[0].focus();
  });
})();
