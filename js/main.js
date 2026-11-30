import { initHero } from './three-hero.js';
import { initWork } from './three-work.js';
import { initCta } from './three-cta.js';

/* ---------- scroll reveals ---------- */
const io = new IntersectionObserver(entries => {
  for (const e of entries) if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}, { rootMargin: '0px 0px -12% 0px', threshold: 0.12 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

/* ---------- marquee: base drift + scroll velocity ---------- */
const track = document.querySelector('.mq-track');
let mqX = 0, mqVel = 0, lastY = scrollY, lastT = performance.now();
function marqueeLoop(now) {
  const dt = Math.min(40, now - lastT); lastT = now;
  const y = scrollY;
  const v = (y - lastY) / Math.max(1, dt); // px per ms
  lastY = y;
  mqVel += (v - mqVel) * 0.08;
  const speed = 0.035 + Math.min(Math.abs(mqVel) * 0.35, 0.5);
  mqX -= speed * dt * Math.sign(1);
  if (mqX <= -50) mqX += 50;
  if (track) track.style.transform = `translate3d(${mqX}%,0,0)`;
  requestAnimationFrame(marqueeLoop);
}
requestAnimationFrame(marqueeLoop);

/* ---------- reviews carousel ---------- */
const revTrack = document.getElementById('rev-track');
const dots = document.getElementById('rev-dots');
let revIndex = 0;
const revCards = revTrack ? [...revTrack.children] : [];
if (revTrack && dots) {
  revCards.forEach((_, i) => {
    const dot = document.createElement('i');
    if (i === 0) dot.className = 'on';
    dots.appendChild(dot);
  });
  const maxIndex = () => {
    const perView = Math.max(1, Math.round(revTrack.parentElement.clientWidth / revCards[0].getBoundingClientRect().width));
    return Math.max(0, revCards.length - perView);
  };
  const render = () => {
    revIndex = Math.min(revIndex, maxIndex());
    const card = revCards[0];
    const gap = 16;
    const w = card.getBoundingClientRect().width + gap;
    revTrack.style.transform = `translate3d(${-revIndex * w}px,0,0)`;
    [...dots.children].forEach((d, i) => d.classList.toggle('on', i === revIndex));
  };
  document.querySelectorAll('.rev-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      revIndex = Math.max(0, Math.min(maxIndex(), revIndex + Number(btn.dataset.dir)));
      render();
    });
  });
  addEventListener('resize', render);
  render();
}

/* ---------- magnetic buttons ---------- */
for (const el of document.querySelectorAll('.magnet')) {
  el.addEventListener('pointermove', e => {
    const r = el.getBoundingClientRect();
    const x = (e.clientX - r.left - r.width / 2) * 0.18;
    const y = (e.clientY - r.top - r.height / 2) * 0.3;
    el.style.transform = `translate(${x}px, ${y}px)`;
  });
  el.addEventListener('pointerleave', () => { el.style.transform = ''; });
}

/* ---------- scene 1 ---------- */
const heroCanvas = document.getElementById('hero-canvas');
if (heroCanvas) initHero(heroCanvas);

const workCanvas = document.getElementById('work-canvas');
if (workCanvas) initWork(workCanvas);

const ctaCanvas = document.getElementById('cta-canvas');
if (ctaCanvas) initCta(ctaCanvas);

/* ---------- nav background on scroll ---------- */
const nav = document.querySelector('.nav');
addEventListener('scroll', () => {
  nav.style.background = scrollY > 40
    ? 'linear-gradient(to bottom, rgba(14,14,16,.96), rgba(14,14,16,.86))'
    : '';
}, { passive: true });
