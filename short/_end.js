function sEndB(t, s) {   // badge on black, the thumbnail under it, the caption below that, the episode title last
  const l = t - s.t0; x.fillStyle = C.ink; x.fillRect(0, 0, W, H);
  const g = x.createRadialGradient(W / 2, 330, 40, W / 2, 330, 650); g.addColorStop(0, 'rgba(70,58,46,.5)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, W, 760);
  const kb = seg(l, 0, .5); if (BADGE && kb > 0) { const w = 280 * lerp(.85, 1, eback(kb)), h = w * BADGE.height / BADGE.width; x.save(); x.globalAlpha = kb; x.drawImage(BADGE, W / 2 - w / 2, 330 - h / 2, w, h); x.restore(); }
  const k2 = seg(l, .6, 1.0); if (k2 > 0) { txt('FULL STORY ON MILL TOWN', W / 2, 580, { s: 44, f: 'Mono', w: 600, ls: 5, al: 'center', c: C.red, a: k2, id: 'full' }); x.save(); x.globalAlpha = k2; hair(W / 2 - 300, 616, W / 2 + 300, 616, C.red, 2); x.restore(); }
  const th = IM[s.thumb]; if (th) { const k = seg(l, .3, 1.0), w = 900 * lerp(1.04, 1, eo(k)), h = w * 9 / 16, X = (W - w) / 2, Y = 680;
    x.save(); x.globalAlpha = k * .95; x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 40; x.drawImage(th, X, Y, w, h); x.shadowBlur = 0; x.strokeStyle = C.paper2; x.lineWidth = 3; x.strokeRect(X, Y, w, h); x.restore();
    if (REC && k > .5) REC.push({ id: 'thumb', text: 'thumb', x0: X, y0: Y, x1: X + w, y1: Y + h }); }
  bigWord(s.ep, W / 2, 1520, 58, C.paper2, t, s.t0 + 1.2);
  const f = seg(t, FILM.dur - 1.0, FILM.dur); if (f > 0) shade(0, 0, W, H, f);
}
