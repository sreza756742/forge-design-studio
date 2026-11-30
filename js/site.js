import { initBuilder } from './builder.js';

/* Shared behaviour for every page: nav drawer, active links, toast,
   package builder, contact form, login stub, case-study lightbox and filters. */

/* ---------- toast ---------- */
const toastEl = document.getElementById('toast');
let toastTimer = 0;
export function showToast(message) {
  if (!toastEl) return;
  toastEl.textContent = message;
  toastEl.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { toastEl.hidden = true; }, 3400);
}

/* ---------- nav ---------- */
const nav = document.querySelector('.nav');
const toggle = document.querySelector('.nav-toggle');
if (nav && toggle) {
  const close = () => {
    nav.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
  };
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
  });
  nav.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', close));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { close(); closeSubs(); } });
  document.addEventListener('click', e => { if (!nav.contains(e.target)) { close(); closeSubs(); } });
}

/* services dropdown: chevron toggle on any width, hover on desktop */
const subItems = document.querySelectorAll('.nav-item.has-sub');
function closeSubs(except) {
  subItems.forEach(item => {
    if (item === except) return;
    item.classList.remove('open');
    item.querySelector('.sub-toggle')?.setAttribute('aria-expanded', 'false');
  });
}
subItems.forEach(item => {
  const btn = item.querySelector('.sub-toggle');
  btn?.addEventListener('click', e => {
    e.preventDefault();
    e.stopPropagation();
    const open = !item.classList.contains('open');
    closeSubs(item);
    item.classList.toggle('open', open);
    btn.setAttribute('aria-expanded', String(open));
  });
  item.querySelectorAll('.nav-sub a').forEach(a => a.addEventListener('click', () => closeSubs()));
});

/* active page in the nav */
const here = location.pathname.replace(/\/index\.html$/, '/').replace(/\/$/, '/index.html');
document.querySelectorAll('.nav-links a').forEach(a => {
  const href = a.getAttribute('href') || '';
  if (href.includes('#')) return;                    // in-page anchors are not pages
  const target = new URL(href, location.href).pathname.replace(/\/$/, '/index.html');
  if (target === here) a.classList.add('on');
});
document.querySelectorAll('.nav-item.has-sub').forEach(item => {
  if (item.querySelector('.nav-sub a.on')) item.querySelector('.has-sub-link')?.classList.add('on');
});

/* ---------- package builder ---------- */
const builder = document.getElementById('builder') ? initBuilder(showToast) : null;
if (builder) {
  document.querySelectorAll('[data-open-builder]').forEach(el => {
    el.addEventListener('click', e => { e.preventDefault(); builder.open(); });
  });
  document.querySelectorAll('[data-builder]').forEach(el => {
    el.addEventListener('click', e => { e.preventDefault(); builder.open(el.dataset.builder); });
  });
}
document.querySelectorAll('[data-toast]').forEach(el => {
  el.addEventListener('click', e => { e.preventDefault(); showToast(el.dataset.toast); });
});

/* ---------- case study filters + lightbox ---------- */
const filters = document.querySelectorAll('.filter[data-filter]');
if (filters.length) {
  filters.forEach(btn => btn.addEventListener('click', () => {
    filters.forEach(b => b.classList.toggle('on', b === btn));
    const want = btn.dataset.filter;
    document.querySelectorAll('.case-card').forEach(card => {
      const tags = (card.dataset.tags || '').split(' ');
      card.hidden = want !== 'all' && !tags.includes(want);
    });
  }));
}

const lightbox = document.getElementById('lightbox');
if (lightbox) {
  const title = lightbox.querySelector('.lb-title');
  const shots = lightbox.querySelector('.lb-shots');
  let lastTrigger = null;
  const openLb = (card) => {
    lastTrigger = card;
    title.textContent = card.dataset.title;
    shots.innerHTML = '';
    (card.dataset.images || '').split(',').filter(Boolean).forEach(src => {
      const img = document.createElement('img');
      img.src = src;
      img.alt = `${card.dataset.title} — case image`;
      img.loading = 'lazy';
      shots.appendChild(img);
    });
    lightbox.hidden = false;
    document.body.classList.add('no-scroll');
    lightbox.querySelector('.lb-close').focus();
  };
  const closeLb = () => {
    lightbox.hidden = true;
    document.body.classList.remove('no-scroll');
    if (lastTrigger) lastTrigger.focus();
  };
  document.querySelectorAll('.case-card').forEach(card => {
    card.addEventListener('click', () => openLb(card));
  });
  lightbox.querySelector('.lb-close').addEventListener('click', closeLb);
  lightbox.querySelector('.lb-scrim').addEventListener('click', closeLb);
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !lightbox.hidden) closeLb(); });
}

/* ---------- contact form ---------- */
const form = document.getElementById('contact-form');
if (form) {
  const success = document.getElementById('form-success');
  const fields = {
    name: form.querySelector('#c-name'),
    email: form.querySelector('#c-email'),
    message: form.querySelector('#c-message')
  };
  const emailOk = v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);

  const setError = (input, text) => {
    const field = input.closest('.field');
    const err = field.querySelector('.err');
    field.classList.toggle('invalid', !!text);
    if (err) err.textContent = text || '';
    input.setAttribute('aria-invalid', text ? 'true' : 'false');
  };

  Object.values(fields).forEach(input => {
    input.addEventListener('input', () => setError(input, ''));
  });

  form.addEventListener('submit', e => {
    e.preventDefault();
    let firstBad = null;
    if (!fields.name.value.trim()) { setError(fields.name, 'Please tell us your name.'); firstBad ||= fields.name; }
    if (!fields.email.value.trim()) { setError(fields.email, 'We need an email to reply to.'); firstBad ||= fields.email; }
    else if (!emailOk(fields.email.value.trim())) { setError(fields.email, 'That email does not look right.'); firstBad ||= fields.email; }
    if (!fields.message.value.trim()) { setError(fields.message, 'Add a sentence about the project.'); firstBad ||= fields.message; }
    if (firstBad) { firstBad.focus(); return; }

    const entry = {
      ref: 'ENQ-' + String(Date.now()).slice(-6),
      at: new Date().toISOString(),
      name: fields.name.value.trim(),
      email: fields.email.value.trim(),
      phone: form.querySelector('#c-phone').value.trim(),
      service: form.querySelector('#c-service').value,
      budget: form.querySelector('#c-budget').value,
      message: fields.message.value.trim()
    };
    try {
      const all = JSON.parse(localStorage.getItem('fd-enquiries') || '[]');
      all.push(entry);
      localStorage.setItem('fd-enquiries', JSON.stringify(all));
    } catch {}

    const note = success.querySelector('.success-body');
    note.innerHTML = `Thanks ${entry.name.split(' ')[0]} — we have your message.<br>
      <b>${entry.ref}</b> · this demo copy is saved on your machine only. Nothing was emailed.`;
    form.hidden = true;
    success.hidden = false;
    success.querySelector('button')?.focus();
  });

  success?.querySelector('[data-reset]')?.addEventListener('click', () => {
    form.reset();
    form.hidden = false;
    success.hidden = true;
    fields.name.focus();
  });
}

/* ---------- login (demo) ---------- */
const loginForm = document.getElementById('login-form');
if (loginForm) {
  const note = document.getElementById('login-note');
  loginForm.addEventListener('submit', e => {
    e.preventDefault();
    const email = loginForm.querySelector('#l-email');
    const pass = loginForm.querySelector('#l-pass');
    const emailField = email.closest('.field');
    const passField = pass.closest('.field');
    let ok = true;
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value.trim())) {
      emailField.classList.add('invalid'); emailField.querySelector('.err').textContent = 'Enter the email on your account.'; ok = false;
    } else { emailField.classList.remove('invalid'); emailField.querySelector('.err').textContent = ''; }
    if (pass.value.length < 6) {
      passField.classList.add('invalid'); passField.querySelector('.err').textContent = 'Passwords are at least 6 characters.'; ok = false;
    } else { passField.classList.remove('invalid'); passField.querySelector('.err').textContent = ''; }
    if (!ok) return;

    note.hidden = false;
    note.innerHTML = `There is no account system in this rebuild, so nothing was checked or sent.
      In the real studio, client logins live at <b>forgedesign.studio/login</b> — or email
      <a href="mailto:Hello@forgedesign.studio">Hello@forgedesign.studio</a> and Steve will sort access.`;
    note.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  });
}

/* ---------- footer year ---------- */
document.querySelectorAll('[data-year]').forEach(el => { el.textContent = String(new Date().getFullYear()); });
