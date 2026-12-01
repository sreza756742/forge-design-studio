import * as THREE from 'three';
import { loadLogoTexture } from './logo-texture.js';

/* Scene 1 — hero: a lit white card carrying the mark, three floating modules,
   pointer parallax and scroll lift. Everything is generated here. */

function roundedRectShape(w, h, r) {
  const s = new THREE.Shape();
  const x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y);
  s.lineTo(x + w - r, y);
  s.quadraticCurveTo(x + w, y, x + w, y + r);
  s.lineTo(x + w, y + h - r);
  s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h);
  s.quadraticCurveTo(x, y + h, x, y + h - r);
  s.lineTo(x, y + r);
  s.quadraticCurveTo(x, y, x + r, y);
  return s;
}

function iconTexture(kind, bg, fg) {
  const c = document.createElement('canvas');
  c.width = c.height = 256;
  const g = c.getContext('2d');
  g.fillStyle = bg;
  g.beginPath();
  g.arc(128, 128, 128, 0, Math.PI * 2);
  g.fill();
  g.strokeStyle = fg;
  g.fillStyle = fg;
  g.lineWidth = 14;
  g.lineCap = 'round';
  g.lineJoin = 'round';
  if (kind === 'arrow') {
    g.beginPath(); g.moveTo(92, 164); g.lineTo(164, 92); g.stroke();
    g.beginPath(); g.moveTo(110, 92); g.lineTo(164, 92); g.lineTo(164, 146); g.stroke();
  } else if (kind === 'cards') {
    g.beginPath(); g.roundRect(74, 104, 96, 68, 8); g.stroke();
    g.beginPath(); g.roundRect(92, 84, 96, 68, 8); g.stroke();
  } else {
    g.beginPath(); g.roundRect(70, 76, 116, 104, 10); g.stroke();
    g.beginPath(); g.moveTo(70, 108); g.lineTo(186, 108); g.stroke();
    g.beginPath(); g.arc(90, 92, 5, 0, 7); g.fill();
    g.beginPath(); g.arc(108, 92, 5, 0, 7); g.fill();
  }
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}

function shadowTexture() {
  const c = document.createElement('canvas');
  c.width = c.height = 256;
  const g = c.getContext('2d');
  const grad = g.createRadialGradient(128, 128, 10, 128, 128, 120);
  grad.addColorStop(0, 'rgba(0,0,0,.55)');
  grad.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = grad;
  g.fillRect(0, 0, 256, 256);
  return new THREE.CanvasTexture(c);
}

export function initHero(canvas) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(34, 1, 0.1, 100);
  camera.position.set(0, 0, 9);

  const root = new THREE.Group();
  root.rotation.set(-0.08, -0.22, 0.02);
  scene.add(root);

  // card body
  const shape = roundedRectShape(2.7, 3.4, 0.2);
  const geo = new THREE.ExtrudeGeometry(shape, {
    depth: 0.16, bevelEnabled: true, bevelThickness: 0.035, bevelSize: 0.03, bevelSegments: 4, curveSegments: 24
  });
  geo.translate(0, 0, -0.08);
  const bodyMat = new THREE.MeshStandardMaterial({ color: 0xf5f5f2, roughness: 0.42, metalness: 0.06 });
  const body = new THREE.Mesh(geo, bodyMat);
  root.add(body);

  // logo on the front, as black ink on the white card
  const logo = new THREE.Mesh(
    new THREE.PlaneGeometry(2.15, 0.44),
    new THREE.MeshBasicMaterial({ transparent: true, opacity: 0 })
  );
  logo.position.set(0, 0.12, 0.13);
  root.add(logo);
  loadLogoTexture('assets/img/forge-logo-option-2-white.svg').then(res => {
    if (!res) return;
    logo.material.map = res.texture;
    logo.material.opacity = 1;
    logo.material.needsUpdate = true;
    logo.geometry.dispose();
    logo.geometry = new THREE.PlaneGeometry(2.15, 2.15 / res.aspect);
  });

  // soft contact shadow
  const sh = new THREE.Mesh(
    new THREE.PlaneGeometry(5.6, 4.6),
    new THREE.MeshBasicMaterial({ map: shadowTexture(), transparent: true, opacity: 0.5, depthWrite: false })
  );
  sh.position.set(0.1, -0.15, -0.35);
  root.add(sh);

  // floating modules
  const discs = [];
  const defs = [
    { kind: 'arrow', bg: '#1C64F5', fg: '#FFFFFF', pos: [-1.85, 1.45, 0.6], r: 0.38 },
    { kind: 'cards', bg: '#586476', fg: '#111113', pos: [1.62, -0.55, 0.55], r: 0.42 },
    { kind: 'browser', bg: '#F5F5F2', fg: '#111113', pos: [-1.35, -1.75, 0.7], r: 0.34 }
  ];
  for (const d of defs) {
    const disc = new THREE.Mesh(
      new THREE.CylinderGeometry(d.r, d.r, 0.09, 48),
      [
        new THREE.MeshStandardMaterial({ color: d.bg, roughness: 0.5 }),
        new THREE.MeshBasicMaterial({ map: iconTexture(d.kind, d.bg, d.fg), transparent: true }),
        new THREE.MeshStandardMaterial({ color: d.bg, roughness: 0.5 })
      ]
    );
    disc.rotation.x = Math.PI / 2;
    disc.position.set(...d.pos);
    disc.userData = { base: new THREE.Vector3(...d.pos), phase: Math.random() * Math.PI * 2, speed: 0.6 + Math.random() * 0.5 };
    root.add(disc);
    discs.push(disc);
  }

  // lights
  scene.add(new THREE.AmbientLight(0xffffff, 0.9));
  const key = new THREE.DirectionalLight(0xffffff, 2.4);
  key.position.set(4, 5, 6);
  scene.add(key);
  const rim = new THREE.PointLight(0x586476, 40, 20);
  rim.position.set(-5, -2, 3);
  scene.add(rim);
  const blue = new THREE.PointLight(0x1c64f5, 55, 22);
  blue.position.set(5, -3, 2);
  scene.add(blue);

  const pointer = { x: 0, y: 0 };
  const target = { x: 0, y: 0 };
  canvas.addEventListener('pointermove', e => {
    const r = canvas.getBoundingClientRect();
    pointer.x = ((e.clientX - r.left) / r.width) * 2 - 1;
    pointer.y = ((e.clientY - r.top) / r.height) * 2 - 1;
  });
  canvas.addEventListener('pointerleave', () => { pointer.x = 0; pointer.y = 0; });

  function resize() {
    const r = canvas.getBoundingClientRect();
    const w = Math.max(1, r.width), h = Math.max(1, r.height);
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
  }
  resize();
  new ResizeObserver(resize).observe(canvas);

  const clock = new THREE.Clock();
  renderer.setAnimationLoop(() => {
    const t = clock.getElapsedTime();
    target.x += (pointer.x - target.x) * 0.06;
    target.y += (pointer.y - target.y) * 0.06;

    const scroll = Math.min(1, Math.max(0, -canvas.getBoundingClientRect().top / window.innerHeight));
    root.position.y = scroll * 1.4;
    root.rotation.y = -0.22 + target.x * 0.28 + Math.sin(t * 0.4) * 0.05;
    root.rotation.x = -0.08 + target.y * 0.16;

    for (const d of discs) {
      const b = d.userData.base;
      d.position.y = b.y + Math.sin(t * d.userData.speed + d.userData.phase) * 0.16;
      d.position.x = b.x + Math.sin(t * 0.3 + d.userData.phase) * 0.05;
      d.position.z = b.z + target.x * 0.25 * Math.sign(b.x);
    }
    sh.material.opacity = 0.42;
    renderer.render(scene, camera);
  });
}
