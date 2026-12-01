import * as THREE from 'three';
import { loadLogoTexture } from './logo-texture.js';

/* Scene 7 — closing CTA: the mark drifting in depth behind the headline,
   two thin rings orbiting on different planes. */

export function initCta(canvas) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(42, 1, 0.1, 100);
  camera.position.set(0, 0, 6);

  const root = new THREE.Group();
  scene.add(root);

  const mark = new THREE.Mesh(
    new THREE.PlaneGeometry(8, 2),
    new THREE.MeshBasicMaterial({ transparent: true, opacity: 0.1, color: 0xffffff })
  );
  mark.position.set(0, 0, -3.2);
  root.add(mark);

  loadLogoTexture('assets/img/forge-logo-option-2-white.svg', [255, 255, 255]).then(res => {
    if (!res) return;
    mark.material.map = res.texture;
    mark.material.opacity = 0.12;
    mark.material.needsUpdate = true;
    mark.geometry.dispose();
    mark.geometry = new THREE.PlaneGeometry(6.4, 6.4 / res.aspect);
  });

  const ringGeo = new THREE.TorusGeometry(1.75, 0.01, 8, 160);
  const ringA = new THREE.Mesh(ringGeo, new THREE.MeshBasicMaterial({ color: 0x586476, transparent: true, opacity: 0.34 }));
  ringA.rotation.set(1.35, 0.55, 0.4);
  scene.add(ringA);

  const ringB = new THREE.Mesh(
    new THREE.TorusGeometry(2.45, 0.007, 8, 160),
    new THREE.MeshBasicMaterial({ color: 0x1c64f5, transparent: true, opacity: 0.28 })
  );
  ringB.rotation.set(1.62, -0.6, -0.25);
  scene.add(ringB);

  const pointer = { x: 0, y: 0 };
  canvas.parentElement.addEventListener('pointermove', e => {
    pointer.x = (e.clientX / window.innerWidth) * 2 - 1;
    pointer.y = (e.clientY / window.innerHeight) * 2 - 1;
  });

  function resize() {
    const r = canvas.getBoundingClientRect();
    renderer.setSize(Math.max(1, r.width), Math.max(1, r.height), false);
    camera.aspect = Math.max(1, r.width) / Math.max(1, r.height);
    camera.updateProjectionMatrix();
  }
  resize();
  new ResizeObserver(resize).observe(canvas);

  const clock = new THREE.Clock();
  renderer.setAnimationLoop(() => {
    const t = clock.getElapsedTime();
    mark.rotation.y = Math.sin(t * 0.25) * 0.35;
    mark.rotation.x = Math.sin(t * 0.2) * 0.08;
    mark.position.x = pointer.x * 0.25;
    mark.position.y = -pointer.y * 0.12;

    ringA.rotation.z = t * 0.12;
    ringB.rotation.z = -t * 0.08;
    ringA.rotation.x = 1.2 + Math.sin(t * 0.3) * 0.05;
    ringB.rotation.x = 1.5 + Math.cos(t * 0.25) * 0.05;

    renderer.render(scene, camera);
  });
}
