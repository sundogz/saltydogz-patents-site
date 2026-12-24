// Salty Dogz Patent Co. finished-product preview. Used by the website (product window) and the
// print robot (customer email). Keep the two copies the same: src/mock.js in the site repo and
// MOCK in salty-patents-checkout/worker.js.
// Looks are based on Printful's products: thin 0.75in frames with no mat (black, white, red oak),
// wood magnetic hangers top and bottom with a cord, glossy metal that floats off the wall.
function sdMock(art, sx, sy, sw, sh, o) {
  const W = o.W || 720, H = o.H || W, d = document.createElement('canvas'); d.width = W; d.height = H;
  const x = d.getContext('2d');
  const [a, b] = o.size.split('x').map(Number); let pw = Math.min(a, b), ph = Math.max(a, b); if (o.wide) [pw, ph] = [ph, pw];
  const fin = o.fin || '', framed = /^(black|white|oak)$/.test(fin), hang = /^h/.test(fin), metal = fin === 'metal';
  const fr = framed ? 0.75 : 0, hb = hang ? 0.7 : 0, hx = hang ? 0.35 : 0;
  const tw = pw + 2 * fr + 2 * hx, th = ph + 2 * fr + 2 * hb + (hang ? 1.6 : 0);
  const k = Math.min(W * 0.74 / tw, H * 0.80 / th), cx = W / 2, cy = H / 2 + (hang ? 0.8 * k : 0);
  // wall
  const g = x.createRadialGradient(cx, cy * 0.8, W * 0.1, cx, cy, W * 0.8); g.addColorStop(0, '#f1ede6'); g.addColorStop(1, '#ddd6cb');
  x.fillStyle = g; x.fillRect(0, 0, W, H);
  const PW = pw * k, PH = ph * k, px = cx - PW / 2, py = cy - PH / 2, F = fr * k;
  const shadow = (blur, dy, al) => { x.shadowColor = 'rgba(40,30,20,' + al + ')'; x.shadowBlur = blur; x.shadowOffsetY = dy; x.shadowOffsetX = 0; };
  const noShadow = () => { x.shadowColor = 'transparent'; x.shadowBlur = 0; x.shadowOffsetY = 0; };
  // paper, with the drawing fitted on it (the print maker adds the same paper margin on other sizes)
  const paper = () => {
    const t = document.createElement('canvas'); t.width = 2; t.height = 2; const tx = t.getContext('2d'); tx.drawImage(art, sx + 2, sy + 2, 2, 2, 0, 0, 2, 2);
    const p = tx.getImageData(0, 0, 1, 1).data; x.fillStyle = 'rgb(' + p[0] + ',' + p[1] + ',' + p[2] + ')'; x.fillRect(px, py, PW, PH);
    const s = Math.min(PW / sw, PH / sh), dw = sw * s, dh = sh * s; x.imageSmoothingQuality = 'high';
    x.drawImage(art, sx, sy, sw, sh, px + (PW - dw) / 2, py + (PH - dh) / 2, dw, dh);
  };
  if (framed) {
    const c = { black: ['#2a2826', '#141312', '#3a3835'], white: ['#f7f6f3', '#e4e1dc', '#ffffff'], oak: ['#b07a4a', '#8e5c33', '#c99464'] }[fin];
    shadow(k * 1.2, k * 0.45, 0.35); x.fillStyle = c[0]; x.fillRect(px - F, py - F, PW + 2 * F, PH + 2 * F); noShadow();
    if (fin === 'oak') { // wood grain
      x.save(); x.beginPath(); x.rect(px - F, py - F, PW + 2 * F, PH + 2 * F); x.rect(px, py, PW, PH); x.clip('evenodd');
      let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
      for (let i = 0; i < 70; i++) { x.strokeStyle = 'rgba(90,50,20,' + (0.08 + rnd() * 0.14) + ')'; x.lineWidth = 0.6 + rnd() * 1.4; const yy = py - F + rnd() * (PH + 2 * F), xx = px - F + rnd() * (PW + 2 * F);
        x.beginPath(); x.moveTo(px - F, yy); x.bezierCurveTo(px + PW * 0.3, yy + rnd() * 6 - 3, px + PW * 0.7, yy + rnd() * 6 - 3, px + PW + F, yy + rnd() * 4 - 2); x.stroke();
        x.beginPath(); x.moveTo(xx, py - F); x.bezierCurveTo(xx + rnd() * 4 - 2, py + PH * 0.4, xx + rnd() * 4 - 2, py + PH * 0.6, xx + rnd() * 3 - 1.5, py + PH + F); x.stroke(); }
      x.restore();
    }
    // bevels: light top and left, dark bottom and right, plus the inner lip
    const bev = (pts, col) => { x.fillStyle = col; x.beginPath(); x.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 2) x.lineTo(pts[i], pts[i + 1]); x.closePath(); x.fill(); };
    const L = px - F, T = py - F, R = px + PW + F, B = py + PH + F;
    bev([L, T, R, T, px + PW, py, px, py], 'rgba(255,255,255,' + (fin === 'white' ? 0.5 : 0.12) + ')');
    bev([L, T, px, py, px, py + PH, L, B], 'rgba(255,255,255,' + (fin === 'white' ? 0.3 : 0.06) + ')');
    bev([R, T, R, B, px + PW, py + PH, px + PW, py], 'rgba(0,0,0,' + (fin === 'white' ? 0.06 : 0.18) + ')');
    bev([L, B, R, B, px + PW, py + PH, px, py + PH], 'rgba(0,0,0,' + (fin === 'white' ? 0.09 : 0.25) + ')');
    paper();
    const ig = x.createLinearGradient(0, py, 0, py + k * 0.25); ig.addColorStop(0, 'rgba(0,0,0,.22)'); ig.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = ig; x.fillRect(px, py, PW, k * 0.25);
    const il = x.createLinearGradient(px, 0, px + k * 0.18, 0); il.addColorStop(0, 'rgba(0,0,0,.14)'); il.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = il; x.fillRect(px, py, k * 0.18, PH);
    const gl = x.createLinearGradient(px, py, px + PW, py + PH); gl.addColorStop(0, 'rgba(255,255,255,.10)'); gl.addColorStop(0.45, 'rgba(255,255,255,0)'); gl.addColorStop(1, 'rgba(255,255,255,.04)'); x.fillStyle = gl; x.fillRect(px, py, PW, PH); // clear front
  } else if (hang) {
    shadow(k * 0.5, k * 0.18, 0.22); paper(); noShadow();
    const wood = fin === 'hoak' ? ['#d9b48a', '#b98d5e'] : ['#f6f4f0', '#dedad3'], HB = hb * k, HX = hx * k;
    x.strokeStyle = fin === 'hoak' ? '#7a6a58' : '#9c9488'; x.lineWidth = Math.max(1, k * 0.06); // cord
    x.beginPath(); x.moveTo(px + PW * 0.12, py - HB / 2); x.quadraticCurveTo(cx, py - HB - 1.9 * k, px + PW * 0.88, py - HB / 2); x.stroke();
    for (const yy of [py - HB * 0.55, py + PH - HB * 0.45]) {
      shadow(k * 0.35, k * 0.12, 0.3); const wg = x.createLinearGradient(0, yy, 0, yy + HB); wg.addColorStop(0, wood[0]); wg.addColorStop(1, wood[1]); x.fillStyle = wg;
      x.fillRect(px - HX, yy, PW + 2 * HX, HB); noShadow(); x.strokeStyle = 'rgba(80,60,40,.22)'; x.lineWidth = 1; x.strokeRect(px - HX + 0.5, yy + 0.5, PW + 2 * HX - 1, HB - 1);
      x.fillStyle = 'rgba(0,0,0,.12)'; x.fillRect(px - HX, yy + HB / 2 - 0.5, PW + 2 * HX, 1); // seam between the two halves
    }
  } else if (metal) {
    shadow(k * 1.4, k * 0.6, 0.38); x.fillStyle = '#fff'; x.beginPath(); x.roundRect ? x.roundRect(px, py, PW, PH, k * 0.12) : x.rect(px, py, PW, PH); x.fill(); noShadow();
    x.save(); x.beginPath(); x.roundRect ? x.roundRect(px, py, PW, PH, k * 0.12) : x.rect(px, py, PW, PH); x.clip(); paper();
    const sh2 = x.createLinearGradient(px, py, px + PW, py + PH); sh2.addColorStop(0, 'rgba(255,255,255,.28)'); sh2.addColorStop(0.35, 'rgba(255,255,255,.04)'); sh2.addColorStop(0.6, 'rgba(255,255,255,0)'); sh2.addColorStop(1, 'rgba(255,255,255,.10)');
    x.fillStyle = sh2; x.fillRect(px, py, PW, PH); x.restore(); // gloss
  } else {
    shadow(k * 0.45, k * 0.15, 0.22); paper(); noShadow();
  }
  return d;
}
