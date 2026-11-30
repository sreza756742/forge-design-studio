import * as THREE from 'three';

/* The captured logo file is a solid black sticker with the mark cut out of its
   alpha channel. Turn that into black ink on transparency, once, for any scene. */
export function loadLogoTexture(url, ink = [10, 10, 12]) {
  return new Promise(resolve => {
    const img = new Image();
    img.onload = () => {
      const c = document.createElement('canvas');
      c.width = img.width;
      c.height = img.height;
      const g = c.getContext('2d');
      g.drawImage(img, 0, 0);
      const data = g.getImageData(0, 0, c.width, c.height);
      const d = data.data;
      // Captured stickers are opaque with the glyph punched out of the alpha
      // channel; real logo files (SVG) carry the glyph in their alpha instead.
      const cornerAlpha = d[3];
      const inverted = cornerAlpha > 200;
      for (let i = 0; i < d.length; i += 4) {
        const glyph = inverted ? d[i + 3] < 128 : d[i + 3] > 24;
        d[i] = ink[0]; d[i + 1] = ink[1]; d[i + 2] = ink[2];
        d[i + 3] = glyph ? 255 : 0;
      }
      g.putImageData(data, 0, 0);
      const tex = new THREE.CanvasTexture(c);
      tex.colorSpace = THREE.SRGBColorSpace;
      tex.anisotropy = 8;
      tex.generateMipmaps = false;
      tex.minFilter = THREE.LinearFilter;
      resolve({ texture: tex, aspect: c.width / c.height });
    };
    img.onerror = () => resolve(null);
    img.src = url;
  });
}
