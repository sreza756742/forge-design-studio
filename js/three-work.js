import * as THREE from 'three';

/* Scene 4 — case study cards as real 3D panels: six textured planes, pointer
   tilt, hover lift, scroll drift. Textures are the captured case images. */

const CARDS = [
  { file: '3c7b5499c7.jpg', label: 'Enviro Electrical' },
  { file: 'bd68b5acd2.jpg', label: 'Stones Sharp' },
  { file: 'f5843320cc.jpg', label: 'Tactical Tradie' },
  { file: 'f05f036ede.jpg', label: 'Launchpad' },
  { file: 'd0969b36cb.jpg', label: 'Finance With Me' },
  { file: '95d7945efd.jpg', label: 'Custom Build' }
];

export function initWork(canvas) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.0;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(32, 1, 0.1, 100);
  camera.position.set(0, 0, 8.4);

  const root = new THREE.Group();
  scene.add(root);

  const loader = new THREE.TextureLoader();
  const meshes = [];
  const groups = [];
  const W = 2.55, H = 1.62, GAP = 0.18;
  const cols = 3;

  CARDS.forEach((c, i) => {
    const col = i % cols;
    const row = Math.floor(i / cols);
    const x = (col - 1) * (W + GAP);
    const y = (row === 0 ? 1 : -1) * (H + GAP) / 2;

    const group = new THREE.Group();
    group.position.set(x, y, 0);

    const back = new THREE.Mesh(
      new THREE.PlaneGeometry(W + 0.06, H + 0.06),
      new THREE.MeshStandardMaterial({ color: 0x0b0b0d, roughness: 0.9 })
    );
    back.position.z = -0.02;
    group.add(back);

    const tex = loader.load(`assets/img/${c.file}`, t => {
      t.colorSpace = THREE.SRGBColorSpace;
      t.anisotropy = 8;
    });
    const face = new THREE.Mesh(
      new THREE.PlaneGeometry(W, H),
      new THREE.MeshBasicMaterial({ map: tex })
    );
    face.userData = { base: y, index: i };
    group.add(face);
    meshes.push(face);

    root.add(group);
    groups.push(group);
  });

  scene.add(new THREE.AmbientLight(0xffffff, 1.4));
  const key = new THREE.DirectionalLight(0xffffff, 1.6);
  key.position.set(2, 4, 6);
  scene.add(key);

  const pointer = new THREE.Vector2(-10, -10);
  const target = { x: 0, y: 0 };
  const ray = new THREE.Raycaster();
  let hovered = null;

  canvas.addEventListener('pointermove', e => {
    const r = canvas.getBoundingClientRect();
    pointer.x = ((e.clientX - r.left) / r.width) * 2 - 1;
    pointer.y = -((e.clientY - r.top) / r.height) * 2 + 1;
    target.x = pointer.x;
    target.y = pointer.y;
  });
  canvas.addEventListener('pointerleave', () => { pointer.set(-10, -10); target.x = 0; target.y = 0; });

  let laidOutCols = 0;

  function layout(nCols) {
    laidOutCols = nCols;
    groups.forEach((g, i) => {
      const col = i % nCols;
      const row = Math.floor(i / nCols);
      const x = (col - (nCols - 1) / 2) * (W + GAP);
      const y = ((nCols === 3 ? 1 : (nCols - 1) / 2) - row) * (H + GAP);
      g.position.set(x, y, 0);
    });
    camera.fov = nCols === 3 ? 32 : 46;
    const neededHalf = (nCols * W + (nCols - 1) * GAP) / 2 + 0.1;
    const halfVisible = Math.tan((camera.fov * Math.PI) / 360) * camera.position.z * camera.aspect;
    root.scale.setScalar(Math.min(1, halfVisible / neededHalf));
    camera.updateProjectionMatrix();
  }

  function resize() {
    const r = canvas.getBoundingClientRect();
    const w = Math.max(1, r.width), h = Math.max(1, r.height);
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    layout(w < 700 ? 2 : 3);
  }
  resize();
  new ResizeObserver(resize).observe(canvas);

  const clock = new THREE.Clock();
  renderer.setAnimationLoop(() => {
    const t = clock.getElapsedTime();
    const r = canvas.getBoundingClientRect();
    const progress = Math.min(1, Math.max(0, (window.innerHeight - r.top) / (window.innerHeight + r.height)));
    root.position.y = (0.5 - progress) * 0.7;
    root.rotation.y += ((target.x * 0.08) - root.rotation.y) * 0.05;
    root.rotation.x += ((-0.05 + target.y * 0.04) - root.rotation.x) * 0.05;

    ray.setFromCamera(pointer, camera);
    const hit = ray.intersectObjects(meshes, false)[0];
    const current = hit ? hit.object : null;
    if (current !== hovered) {
      hovered = current;
      canvas.style.cursor = hovered ? 'pointer' : 'default';
    }
    for (const m of meshes) {
      const active = m === hovered;
      const want = active ? 0.22 : 0;
      m.position.z += (want - m.position.z) * 0.12;
      const s = active ? 1.03 : 1;
      m.scale.x += (s - m.scale.x) * 0.12;
      m.scale.y = m.scale.x;
    }
    renderer.render(scene, camera);
  });
}
