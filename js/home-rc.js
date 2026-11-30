/* Home page interactions for the Raycast-style build.
   Same behaviour as js/main.js but without the three.js scenes. */

/* scroll reveals */
const io = new IntersectionObserver(entries => {
  for (const e of entries) if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}, { rootMargin: '0px 0px -12% 0px', threshold: 0.12 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

/* marquee drift */
const track = document.querySelector('.mq-track');
let mqX = 0, mqVel = 0, lastY = scrollY, lastT = performance.now();
function marqueeLoop(now) {
  const dt = Math.min(40, now - lastT); lastT = now;
  const y = scrollY;
  const v = (y - lastY) / Math.max(1, dt);
  lastY = y;
  mqVel += (v - mqVel) * 0.08;
  const speed = 0.03 + Math.min(Math.abs(mqVel) * 0.3, 0.4);
  mqX -= speed * dt;
  if (mqX <= -50) mqX += 50;
  if (track) track.style.transform = `translate3d(${mqX}%,0,0)`;
  requestAnimationFrame(marqueeLoop);
}
requestAnimationFrame(marqueeLoop);

/* reviews carousel */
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
    const gap = 16;
    const w = revCards[0].getBoundingClientRect().width + gap;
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

/* magnetic buttons */
for (const el of document.querySelectorAll('.magnet')) {
  el.addEventListener('pointermove', e => {
    const r = el.getBoundingClientRect();
    const x = (e.clientX - r.left - r.width / 2) * 0.12;
    const y = (e.clientY - r.top - r.height / 2) * 0.2;
    el.style.transform = `translate(${x}px, ${y}px)`;
  });
  el.addEventListener('pointerleave', () => { el.style.transform = ''; });
}

/* year */
for (const el of document.querySelectorAll('[data-year]')) el.textContent = new Date().getFullYear();
