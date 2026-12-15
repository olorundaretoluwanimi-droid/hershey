// ── Short "He Had a Ticket for the Titanic" (after Mill Town S2 E1, Hershey) ──
// A drawn check (an illustration, not the archive's check) on the dark ground; the hook over it; DISPUTED stamped when the doubt is said;
// Milton Hershey; an April 1912 calendar over the Titanic, circling the 7th (home), the 10th (sails) and the 15th (sinks); the Kiss
// streetlights; the end card with the episode's thumbnail.
function sCheck(t, s) {
  const l = t - s.t0; ground(); blurBg(IM.c_titanic, .78);
  const g0 = x.createRadialGradient(W / 2, 640, 60, W / 2, 640, 900); g0.addColorStop(0, 'rgba(80,64,48,.45)'); g0.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g0; x.fillRect(0, 0, W, H);
  const k = seg(l, .1, .7), z = lerp(1.0, 1.06, LK(t, s)), CW = 1000, CH2 = 450, X = (W - CW) / 2, Y = 600;
  x.save(); x.globalAlpha = k; x.translate(W / 2, Y + CH2 / 2); x.rotate(-2.2 * Math.PI / 180); x.scale(z, z); x.translate(-W / 2, -(Y + CH2 / 2));
  x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 40; x.fillStyle = '#e6dcc3'; x.fillRect(X, Y, CW, CH2); x.shadowBlur = 0;
  x.strokeStyle = 'rgba(70,90,80,.55)'; x.lineWidth = 2; x.strokeRect(X + 18, Y + 18, CW - 36, CH2 - 36);
  for (let i = 0; i < 60; i++) { x.strokeStyle = 'rgba(70,90,80,.05)'; x.beginPath(); x.moveTo(X + 18, Y + 18 + i * 7); x.lineTo(X + CW - 18, Y + 18 + i * 7); x.stroke(); }
  const ink = '#2c2620', grn = '#3f5a4c';
  txt('HERSHEY TRUST COMPANY', X + 50, Y + 74, { s: 30, f: 'Mono', w: 600, ls: 2, c: grn });
  txt('HERSHEY, PA.', X + 50, Y + 106, { s: 20, f: 'Mono', w: 600, ls: 2, c: grn });
  const kd = TT(s.dateAt); if (kd != null && t >= kd) typed('Dec. 18, 1911', X + CW - 320, Y + 92, t, kd, .7, { s: 32, c: ink, id: 'cdate' });
  txt('PAY TO THE', X + 50, Y + 190, { s: 18, f: 'Mono', w: 600, c: grn }); txt('ORDER OF', X + 50, Y + 212, { s: 18, f: 'Mono', w: 600, c: grn });
  hair(X + 170, Y + 214, X + CW - 300, Y + 214, 'rgba(63,90,76,.7)', 2);
  const kp = TT(s.payAt); if (kp != null && t >= kp) { const kk = seg(t, kp, kp + .8); x.save(); x.beginPath(); x.rect(X + 180, Y + 150, 520 * kk, 80); x.clip(); txt('White Star Line', X + 190, Y + 204, { s: 54, it: 1, c: ink, id: 'cpay' }); x.restore(); }
  x.strokeStyle = 'rgba(63,90,76,.8)'; x.lineWidth = 2; x.strokeRect(X + CW - 270, Y + 160, 220, 64); txt('$', X + CW - 258, Y + 206, { s: 34, f: 'Mono', w: 600, c: grn });
  if (kd != null && t >= kd + .5) txt('300.00', X + CW - 70, Y + 206, { s: 38, f: 'Mono', w: 600, c: ink, al: 'right', a: seg(t, kd + .5, kd + .9), id: 'camt' });
  hair(X + 50, Y + 290, X + CW - 140, Y + 290, 'rgba(63,90,76,.7)', 2); txt('DOLLARS', X + CW - 130, Y + 290, { s: 18, f: 'Mono', w: 600, c: grn });
  if (kd != null && t >= kd + .5) txt('Three hundred and 00/100', X + 70, Y + 280, { s: 38, it: 1, c: ink, a: seg(t, kd + .6, kd + 1.1), id: 'cwords' });
  hair(X + CW - 400, Y + 380, X + CW - 60, Y + 380, 'rgba(63,90,76,.7)', 2);
  x.save(); x.strokeStyle = ink; x.lineWidth = 3; x.globalAlpha = seg(l, .8, 1.4); x.beginPath();   // a scribble, not a signature
  for (let i = 0; i <= 40; i++) { const u = i / 40; x.lineTo(X + CW - 390 + u * 300, Y + 360 + Math.sin(u * 19) * 12 * (1 - u * .5)); } x.stroke(); x.restore();
  x.restore();
  const kc = TT(s.cancelAt); if (kc != null) stamp('PAID', X + 240, Y + 360, t, kc, { s: 60, rot: 8, seed: 2, c: '#6b4a8a', id: 'cpaid' });
  const kx = TT(s.doubtAt); if (kx != null) stamp('DISPUTED', W / 2, 1480, t, kx, { s: 96, rot: -5, seed: 4, id: 'cdisp' });
  if (s.big) { const a = 1 - seg(t, s.bigOut - .3, s.bigOut); if (a > 0) { band(t, .15, 250, 300, .6); String(s.big).split('\n').forEach((ln, i) => bigWord(ln, W / 2, 380 + i * 120, 118, i ? C.red : C.paper2, t, .15 + i * .25, 'center', a)); } }
  tag('ILLUSTRATION · A DRAWING OF THE CHECK,\nNOT THE ARCHIVE\'S ORIGINAL', .8 * seg(l, .6, 1.2));
}
const TT = v => v && typeof v === 'object' ? v.T : v;
function sCal(t, s) {   // April 1912 over the Titanic leaving Southampton
  pic(s, t, s.t0, s.t1); flash(t, s.t0); shade(0, 0, W, H, .45);
  const X0 = 90, Y0 = 300, cw = 128, chh = 118, k = seg(t, s.t0 + .1, s.t0 + .6);
  x.save(); x.globalAlpha = k; x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 40; x.fillStyle = '#e9dfc7'; x.fillRect(X0 - 20, Y0 - 140, 7 * cw + 40, 6 * chh + 170); x.shadowBlur = 0;
  txt('APRIL 1912', W / 2, Y0 - 62, { s: 62, w: 700, c: C.ink, al: 'center', id: 'calh' });
  'SMTWTFS'.split('').forEach((d, i) => txt(d, X0 + i * cw + cw / 2, Y0 - 8, { s: 26, f: 'Mono', w: 600, c: '#6b5a48', al: 'center' }));
  for (let d = 1; d <= 30; d++) { const p = d - 1 + 1, col = p % 7, row = Math.floor(p / 7), cx = X0 + col * cw + cw / 2, cy = Y0 + 20 + row * chh + 60;   // 1 April 1912 was a Monday
    txt(String(d), cx, cy, { s: 44, f: 'Mono', w: 600, c: C.ink, al: 'center', a: 1 }); }
  x.restore();
  (s.marks || []).forEach((m, i) => { const a0 = TT(m.at); if (a0 == null || t < a0) return; const p = m.d, col = p % 7, row = Math.floor(p / 7), cx = X0 + col * cw + cw / 2, cy = Y0 + 20 + row * chh + 46;
    const kk = seg(t, a0, a0 + .5); x.save(); x.strokeStyle = m.red ? C.red : '#2f6b4f'; x.lineWidth = 7; x.beginPath(); x.ellipse(cx, cy, 52, 46, 0, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * eo(kk)); x.stroke(); x.restore();
    txt(m.label, cx, cy + 72, { s: 22, f: 'Mono', w: 600, c: m.red ? C.red : '#2f6b4f', al: 'center', a: seg(t, a0 + .3, a0 + .6), id: 'mk' + i }); });
  tag(s.tag, .85 * seg(t, s.t0 + .1, s.t0 + .4));
}
function sPhotoS(t, s) {   // a photo (or two, with a cut), a stamp and a place box
  const sp = s.split, two = sp && t >= TT(sp.at), p = two ? sp : s; pic(p, t, two ? TT(sp.at) : s.t0, two ? s.t1 : (sp ? TT(sp.at) : s.t1)); flash(t, s.t0); if (two) flash(t, TT(sp.at));
  if (p.place) capBox(p.place, 48, 1520, seg(t, (two ? TT(sp.at) : s.t0) + .4, (two ? TT(sp.at) : s.t0) + .8));
  if (s.stampText && !two) { const a0 = TT(s.stampAt); if (a0 != null) { band(t, a0, 250, 260, .5); bigWord(s.stampText, W / 2, 430, 120, C.red, t, a0); } }
  tag(p.tag, .85 * seg(t, (two ? TT(sp.at) : s.t0) + .1, (two ? TT(sp.at) : s.t0) + .4));
}
