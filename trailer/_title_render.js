function render(t) {
  x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; x.fillStyle = INK; x.fillRect(0, 0, W, H);
  const out = 1 - ease(seg(t, 8.8, 10)), z = 1 + .035 * seg(t, 0, 10);
  x.save(); x.translate(W / 2, H / 2); x.scale(z, z); x.translate(-W / 2, -H / 2);
  // the year: stamps in at 0.8 s (from 1.5×, 0.14 s, a small shake), then rises and dims behind the logo
  const ks = seg(t, .8, .94);
  if (ks > 0) { const up = ease(seg(t, 2.2, 3.0)), sc = (1.5 - .5 * eo(ks)) * (1 - .12 * up), sh = t > .94 && t < 1.25 ? (1 - (t - .94) / .31) * 6 : 0;
    x.save(); x.globalAlpha = ks * (1 - up) * out; x.translate(W / 2 + sh * Math.sin(t * 90), 540 - 60 * up + sh * Math.cos(t * 77)); x.rotate(-3 * Math.PI / 180); x.scale(sc, sc);
    x.drawImage(STAMP, -STAMP.width / 2, -STAMP.height / 2); x.restore(); }
  // the stacked logo
  const LH = 400, lw = LH * LOGO.width / LOGO.height, ly = 150, kl = ease(seg(t, 2.8, 3.6)) * out;
  if (kl > 0) { x.globalAlpha = kl; x.imageSmoothingQuality = 'high'; x.drawImage(LOGO, (W - lw) / 2, ly + (1 - kl) * 14, lw, LH); }
  // SEASON 2 · EPISODE n, a red rule, the season's name
  const k1 = ease(seg(t, 4.8, 5.4)) * out, k2 = ease(seg(t, 5.9, 6.6)) * out, kr = ease(seg(t, 5.2, 6.0)) * out;
  x.textAlign = 'center'; x.textBaseline = 'alphabetic';
  if (k1 > 0) { x.globalAlpha = k1; x.fillStyle = PAPER; x.font = '600 40px Mono'; if ('letterSpacing' in x) x.letterSpacing = '12px'; x.fillText(EP ? `SEASON 2 · EPISODE ${EP}` : 'SEASON 2', W / 2 + 6, 668); if ('letterSpacing' in x) x.letterSpacing = '0px'; }
  if (kr > 0) { x.globalAlpha = kr; x.fillStyle = RED; const rw = 220 * kr; x.fillRect(W / 2 - rw / 2, 708, rw, 5); }
  if (k2 > 0) { x.globalAlpha = k2; x.fillStyle = PAPER; x.font = 'italic 400 64px LoraI'; x.fillText('The Towns That Fought Back', W / 2, 800 + (1 - k2) * 10); }
  x.restore(); x.globalAlpha = 1;
  x.globalCompositeOperation = 'overlay'; x.globalAlpha = .07; x.fillStyle = GRAIN[Math.floor(t * 30) % 6]; x.fillRect(0, 0, W, H);
  x.globalCompositeOperation = 'source-over'; x.globalAlpha = 1 - out; x.fillStyle = '#000'; x.fillRect(0, 0, W, H); x.globalAlpha = 1;
}
