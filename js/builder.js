/* Package builder — a working local implementation of the "Estimate your project
   cost" flow. Everything happens in the browser: totals, discount, estimate
   export, download. No payment provider, no network, nothing stored beyond
   localStorage. */

const NZD = new Intl.NumberFormat('en-NZ', { style: 'currency', currency: 'NZD', maximumFractionDigits: 0 });

const BASES = [
  { id: 'one-shot', name: 'Logo Essentials', blurb: 'One custom logo concept, one feedback round, final artwork for print and digital.', price: 450, monthly: 0 },
  { id: 'logo-pack', name: 'Logo Concepts', blurb: 'Three initial concepts, three feedback rounds, final artwork for print and digital.', price: 900, monthly: 0 },
  { id: 'business-bundle', name: 'Business Branding Bundle', blurb: 'Logo Concepts plus card design, 500 printed cards, letterhead and email signature.', price: 1800, monthly: 0 },
  { id: 'super-single', name: 'One-Page Website', blurb: 'Custom single-page site, mobile-friendly, with content and imagery.', price: 2500, monthly: 0 },
  { id: 'mega-multi', name: 'Business Website', blurb: 'Custom site up to 10 pages with content, imagery and SEO foundations.', price: 4500, monthly: 0 },
  { id: 'ecomm-monsta', name: 'Online Store', blurb: 'Custom ecommerce site up to 15 pages with catalogue and checkout.', price: 6000, monthly: 0 },
  { id: 'essentials', name: 'Website plan — Essentials', blurb: 'NZ$900 setup, then a one-page site with hosting, updates and email support.', price: 900, monthly: 149 },
  { id: 'growth', name: 'Website plan — Growth', blurb: 'NZ$900 setup, then a five-page site with hosting, updates, email support and 5% off design.', price: 900, monthly: 249 },
  { id: 'pro', name: 'Website plan — Pro', blurb: 'NZ$900 setup, then a ten-page site with priority support and 10% off design.', price: 900, monthly: 599 }
];

const ADDONS = [
  { id: 'cards', name: 'Business cards', blurb: 'Design, printing and delivery of 500 cards.', price: 400 },
  { id: 'signage', name: 'Vehicle signage artwork', blurb: 'Artwork for decals, wraps or signwriting.', price: 800 },
  { id: 'apparel', name: 'Workwear artwork', blurb: 'Design for uniforms, hi-vis, shirts or caps.', price: 400 },
  { id: 'hosting', name: 'Website hosting', blurb: 'Annual website hosting.', price: 300 },
  { id: 'domain', name: 'Domain name', blurb: 'Annual domain registration.', price: 50 },
  { id: 'email', name: 'Business email', blurb: 'Email on your own domain.', price: 150 }
];

const state = { base: null, addons: {}, payNow: false };

const money = n => NZD.format(n).replace('NZ$', '$');

function baseById(id) { return BASES.find(b => b.id === id) || null; }

function items() {
  const out = [];
  const base = baseById(state.base);
  if (base) out.push({ label: base.name, amount: base.price, monthly: base.monthly });
  for (const a of ADDONS) {
    const qty = state.addons[a.id] || 0;
    if (!qty) continue;
    out.push({ label: a.name + (qty > 1 ? ` × ${qty}` : ''), amount: a.price * qty, monthly: 0 });
  }
  return out;
}

function totals() {
  const lines = items();
  const oneOff = lines.reduce((s, l) => s + l.amount, 0);
  const monthly = lines.reduce((s, l) => s + (l.monthly || 0), 0);
  const discount = state.payNow ? Math.round(oneOff * 0.03) : 0;
  return { lines, oneOff, monthly, discount, today: oneOff - discount };
}

function quoteText() {
  const t = totals();
  const rows = t.lines.map(l => `  ${l.label.padEnd(34, '.')} ${money(l.amount)}${l.monthly ? ` + ${money(l.monthly)}/mo` : ''}`);
  return [
    'FORGE DESIGN STUDIO — project estimate',
    new Date().toLocaleDateString('en-NZ'),
    '',
    ...rows,
    '',
    `  One-off or setup estimate`.padEnd(37) + money(t.oneOff),
    ...(t.monthly ? [`  Monthly estimate`.padEnd(37) + `${money(t.monthly)}/mo`] : []),
    ...(t.discount ? [`  Pay-now discount (3%)`.padEnd(37) + `-${money(t.discount)}`] : []),
    `  Estimate total`.padEnd(37) + money(t.today),
    '',
    'Amounts are shown in NZD. Final pricing depends on the agreed project scope.'
  ].join('\n');
}

export function initBuilder(openToast) {
  const root = document.getElementById('builder');
  if (!root) return { open() {} };

  const basesEl = document.getElementById('bases');
  const addonsEl = document.getElementById('addons');
  const sumLines = document.getElementById('sum-lines');
  const todayEl = document.getElementById('total-today');
  const monthRow = document.getElementById('monthly-row');
  const monthEl = document.getElementById('total-monthly');
  const saveEl = document.getElementById('sum-save');
  const paynow = document.getElementById('paynow');
  const reviewBtn = document.getElementById('review-btn');
  const quoteBtn = document.getElementById('quote-btn');

  const buildScreen = document.getElementById('build-screen');
  const reviewScreen = document.getElementById('review-screen');
  const doneScreen = document.getElementById('done-screen');
  const reviewLines = document.getElementById('review-lines');
  const reviewToday = document.getElementById('review-today');
  const reviewMonthly = document.getElementById('review-monthly');
  const reviewMonthlyRow = document.getElementById('review-monthly-row');
  const receipt = document.getElementById('receipt');
  const doneSub = document.getElementById('done-sub');

  let lastFocus = null;

  /* ---------- option rendering ---------- */
  for (const b of BASES) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'base';
    btn.dataset.base = b.id;
    btn.innerHTML = `<span class="base-name">${b.name}</span>
      <span class="base-blurb">${b.blurb}</span>
      <span class="base-price">${money(b.price)}${b.monthly ? `<em> + ${money(b.monthly)}/mo</em>` : ''}</span>`;
    btn.addEventListener('click', () => { state.base = b.id; render(); });
    basesEl.appendChild(btn);
  }

  for (const a of ADDONS) {
    const row = document.createElement('div');
    row.className = 'addon';
    row.innerHTML = `
      <label class="addon-main">
        <input type="checkbox" data-addon="${a.id}">
        <span class="addon-text"><b>${a.name}</b><small>${a.blurb}</small></span>
        <span class="addon-price">${money(a.price)}${a.qty ? '<em> each</em>' : ''}</span>
      </label>
      ${a.qty ? `<div class="qty" hidden><button type="button" data-step="-1" aria-label="Fewer ${a.name}">−</button><output>1</output><button type="button" data-step="1" aria-label="More ${a.name}">+</button></div>` : ''}`;
    const cb = row.querySelector('input');
    const qtyBox = row.querySelector('.qty');
    const out = row.querySelector('output');
    cb.addEventListener('change', () => {
      state.addons[a.id] = cb.checked ? 1 : 0;
      if (qtyBox) {
        qtyBox.hidden = !cb.checked;
        if (!cb.checked) out.value = 1;
      }
      render();
    });
    if (qtyBox) {
      qtyBox.addEventListener('click', e => {
        const step = e.target.closest('[data-step]');
        if (!step) return;
        const next = Math.max(1, Math.min(20, (state.addons[a.id] || 1) + Number(step.dataset.step)));
        state.addons[a.id] = next;
        out.value = next;
        render();
      });
    }
    addonsEl.appendChild(row);
  }

  /* ---------- summary ---------- */
  function render() {
    for (const el of basesEl.children) el.classList.toggle('on', el.dataset.base === state.base);
    for (const cb of addonsEl.querySelectorAll('input[data-addon]')) {
      cb.checked = !!state.addons[cb.dataset.addon];
      const qty = cb.closest('.addon').querySelector('.qty');
      if (qty) {
        qty.hidden = !cb.checked;
        qty.querySelector('output').value = state.addons[cb.dataset.addon] || 1;
      }
    }

    const t = totals();
    sumLines.innerHTML = '';
    if (!t.lines.length) {
      const li = document.createElement('li');
      li.className = 'sum-empty';
      li.textContent = 'Choose a package to see your estimated costs.';
      sumLines.appendChild(li);
    } else {
      for (const l of t.lines) {
        const li = document.createElement('li');
        li.innerHTML = `<span>${l.label}</span><b>${money(l.amount)}${l.monthly ? `<em> + ${money(l.monthly)}/mo</em>` : ''}</b>`;
        sumLines.appendChild(li);
      }
    }
    todayEl.textContent = money(t.today);
    monthRow.hidden = !t.monthly;
    monthEl.textContent = `${money(t.monthly)}/mo`;
    saveEl.hidden = !t.discount;
    saveEl.textContent = t.discount ? `Estimated upfront saving ${money(t.discount)}.` : '';

    const canOrder = !!state.base;
    reviewBtn.disabled = !canOrder;
    quoteBtn.disabled = !canOrder;
    reviewBtn.textContent = canOrder ? 'Review estimate' : 'Choose a package first';
  }

  /* ---------- screens ---------- */
  function show(screen) {
    buildScreen.hidden = screen !== 'build';
    reviewScreen.hidden = screen !== 'review';
    doneScreen.hidden = screen !== 'done';
  }

  function fillReview() {
    const t = totals();
    reviewLines.innerHTML = '';
    for (const l of t.lines) {
      const li = document.createElement('li');
      li.innerHTML = `<span>${l.label}</span><b>${money(l.amount)}${l.monthly ? `<em> + ${money(l.monthly)}/mo</em>` : ''}</b>`;
      reviewLines.appendChild(li);
    }
    if (t.discount) {
      const li = document.createElement('li');
      li.className = 'discount';
      li.innerHTML = `<span>Pay-now discount (3%)</span><b>-${money(t.discount)}</b>`;
      reviewLines.appendChild(li);
    }
    reviewToday.textContent = money(t.today);
    reviewMonthlyRow.hidden = !t.monthly;
    reviewMonthly.textContent = `${money(t.monthly)}/mo`;
  }

  function open(preset) {
    lastFocus = document.activeElement;
    if (preset && baseById(preset)) state.base = preset;
    render();
    show('build');
    root.hidden = false;
    document.body.classList.add('no-scroll');
    requestAnimationFrame(() => {
      const target = basesEl.querySelector('.base.on') || basesEl.querySelector('.base');
      if (target) target.focus({ preventScroll: true });
    });
  }

  function close() {
    root.hidden = true;
    document.body.classList.remove('no-scroll');
    if (lastFocus) lastFocus.focus({ preventScroll: true });
  }

  root.addEventListener('click', e => {
    if (e.target.closest('[data-close-builder]')) { close(); }
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && !root.hidden) close();
    if (e.key === 'Tab' && !root.hidden) {
      const f = [...root.querySelectorAll('button:not([disabled]), input, textarea, [href]')].filter(el => el.offsetParent !== null);
      if (!f.length) return;
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  /* ---------- actions ---------- */
  reviewBtn.addEventListener('click', () => { fillReview(); show('review'); reviewScreen.querySelector('h3').focus?.(); });
  document.getElementById('back-btn').addEventListener('click', () => show('build'));

  paynow.addEventListener('change', () => { state.payNow = paynow.checked; render(); });

  quoteBtn.addEventListener('click', async () => {
    const text = quoteText();
    try {
      await navigator.clipboard.writeText(text);
      openToast && openToast('Estimate copied.');
    } catch {
      const ta = document.createElement('textarea');
      ta.value = text; document.body.appendChild(ta); ta.select();
      document.execCommand('copy'); ta.remove();
      openToast && openToast('Estimate copied.');
    }
  });

  document.getElementById('place-order').addEventListener('click', () => {
    const t = totals();
    const name = document.getElementById('cust-name').value.trim();
    const email = document.getElementById('cust-email').value.trim();
    const notes = document.getElementById('cust-notes').value.trim();
    const id = 'FD-' + String(Date.now()).slice(-6);
    const body = [
      'FORGE DESIGN STUDIO — project estimate',
      `Reference ${id}`,
      new Date().toLocaleString('en-NZ'),
      '',
      name ? `Name:  ${name}` : null,
      email ? `Email: ${email}` : null,
      notes ? `Notes: ${notes}` : null,
      name || email || notes ? '' : null,
      ...t.lines.map(l => `${l.label} — ${money(l.amount)}${l.monthly ? ` + ${money(l.monthly)}/mo` : ''}`),
      '',
      `One-off or setup estimate: ${money(t.today)}${t.monthly ? `, then ${money(t.monthly)}/mo` : ''}`,
      t.discount ? `Includes 3% upfront-payment discount (${money(t.discount)})` : null,
      '',
      'Estimate saved in this browser.'
    ].filter(x => x !== null).join('\n');

    try { localStorage.setItem('fd-last-order', body); } catch {}
    receipt.textContent = body;
    doneSub.textContent = `Estimate total ${money(t.today)}${t.monthly ? ` · then ${money(t.monthly)}/mo` : ''} · ${t.lines.length} line${t.lines.length === 1 ? '' : 's'}`;
    show('done');
  });

  document.getElementById('download-btn').addEventListener('click', () => {
    const blob = new Blob([receipt.textContent], { type: 'text/plain' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = `forge-design-studio-estimate-${Date.now()}.txt`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  });

  render();
  return { open, close };
}
