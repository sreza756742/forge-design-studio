/* Package builder — a working local implementation of the "Build your package"
   flow. Everything happens in the browser: totals, discount, receipt, download.
   No payment provider, no network, nothing stored beyond localStorage. */

const AUD = new Intl.NumberFormat('en-AU', { style: 'currency', currency: 'AUD', maximumFractionDigits: 0 });

const BASES = [
  { id: 'one-shot', name: 'One Shot', blurb: 'One professional logo concept, one round of changes.', price: 450, monthly: 0 },
  { id: 'logo-pack', name: 'Logo Pack', blurb: 'Three varied concepts, three rounds of changes.', price: 900, monthly: 0 },
  { id: 'business-bundle', name: 'Business Bundle', blurb: 'Logo Pack plus cards, letterhead and email signature.', price: 1800, monthly: 0 },
  { id: 'super-single', name: 'Super Single', blurb: 'Custom one-page website, owned outright.', price: 2500, monthly: 0 },
  { id: 'mega-multi', name: 'Mega Multi', blurb: 'Custom website up to ten pages, owned outright.', price: 4500, monthly: 0 },
  { id: 'ecomm-monsta', name: 'eComm Monsta', blurb: 'Custom eCommerce site up to fifteen pages.', price: 6000, monthly: 0 },
  { id: 'essentials', name: 'Website plan — Essentials', blurb: '$900 setup, then a single-page site kept fresh.', price: 900, monthly: 149 },
  { id: 'growth', name: 'Website plan — Growth', blurb: '$900 setup, then a five-page site kept growing.', price: 900, monthly: 249 },
  { id: 'pro', name: 'Website plan — Pro', blurb: '$900 setup, then a ten-page site with priority support.', price: 900, monthly: 599 }
];

const ADDONS = [
  { id: 'cards', name: 'Business cards', blurb: 'Design, print 500 and deliver', price: 400 },
  { id: 'signage', name: 'Vehicle signage design', blurb: 'Wraps, decals and signwriting artwork', price: 800 },
  { id: 'apparel', name: 'Apparel design', blurb: 'Shirts, hi-vis, caps and uniforms', price: 400 },
  { id: 'hosting', name: 'cPanel web hosting', blurb: 'Per year', price: 300 },
  { id: 'domain', name: 'Domain name', blurb: 'Per year', price: 50 },
  { id: 'email', name: 'Email accounts', blurb: 'Per year', price: 150 }
];

const state = { base: null, addons: {}, payNow: false };

const money = n => AUD.format(n).replace('A$', '$');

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
    'FORGE DESIGN STUDIO — package quote',
    new Date().toLocaleDateString('en-AU'),
    '',
    ...rows,
    '',
    `  One-off subtotal`.padEnd(37) + money(t.oneOff),
    ...(t.monthly ? [`  Monthly`.padEnd(37) + `${money(t.monthly)}/mo`] : []),
    ...(t.discount ? [`  Pay-now discount (3%)`.padEnd(37) + `-${money(t.discount)}`] : []),
    `  Due today`.padEnd(37) + money(t.today),
    '',
    'Demo quote from a local rebuild — no payment is taken.'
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
      li.textContent = 'Nothing selected yet — pick a package to start.';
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
    saveEl.textContent = t.discount ? `You save ${money(t.discount)} by paying now.` : '';

    const canOrder = !!state.base;
    reviewBtn.disabled = !canOrder;
    quoteBtn.disabled = !canOrder;
    reviewBtn.textContent = canOrder ? 'Review order' : 'Pick a package first';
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
      openToast && openToast('Quote copied to the clipboard.');
    } catch {
      const ta = document.createElement('textarea');
      ta.value = text; document.body.appendChild(ta); ta.select();
      document.execCommand('copy'); ta.remove();
      openToast && openToast('Quote copied.');
    }
  });

  document.getElementById('place-order').addEventListener('click', () => {
    const t = totals();
    const name = document.getElementById('cust-name').value.trim();
    const email = document.getElementById('cust-email').value.trim();
    const notes = document.getElementById('cust-notes').value.trim();
    const id = 'FD-' + String(Date.now()).slice(-6);
    const body = [
      'FORGE DESIGN STUDIO — demo order',
      `Order ${id}`,
      new Date().toLocaleString('en-AU'),
      '',
      name ? `Name:  ${name}` : null,
      email ? `Email: ${email}` : null,
      notes ? `Notes: ${notes}` : null,
      name || email || notes ? '' : null,
      ...t.lines.map(l => `${l.label} — ${money(l.amount)}${l.monthly ? ` + ${money(l.monthly)}/mo` : ''}`),
      '',
      `Due today: ${money(t.today)}${t.monthly ? `, then ${money(t.monthly)}/mo` : ''}`,
      t.discount ? `Includes 3% pay-now discount (${money(t.discount)})` : null,
      '',
      'Demo receipt — no payment was taken.'
    ].filter(x => x !== null).join('\n');

    try { localStorage.setItem('fd-last-order', body); } catch {}
    receipt.textContent = body;
    doneSub.textContent = `${t.lines.length} item${t.lines.length === 1 ? '' : 's'} · due today ${money(t.today)}${t.monthly ? ` · then ${money(t.monthly)}/mo` : ''}`;
    show('done');
  });

  document.getElementById('download-btn').addEventListener('click', () => {
    const blob = new Blob([receipt.textContent], { type: 'text/plain' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = `forge design studio-order-${Date.now()}.txt`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  });

  render();
  return { open, close };
}
