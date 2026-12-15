// ── Season 2 trailer additions: the Season 2 title card drawn in place (same design as klaude/title-s2, "SEASON 2", year 1877),
// a plain year stamp on black, and the closing date card. ──
let LOGO2 = null; const LOGOP = load('brand/MillTown_logo_stacked_for_dark.png').then(i => { LOGO2 = i; });
const S2C = {};
function s2stamp(year) { if (S2C[year]) return S2C[year]; const fs = 230, c = mk(10, 10); let g = c.getContext('2d'); g.font = `600 ${fs}px Mono`; const w = g.measureText(year).width;
  c.width = Math.ceil(w + 140); c.height = Math.ceil(fs * 1.45); g = c.getContext('2d'); g.font = `600 ${fs}px Mono`; g.fillStyle = '#D63C34'; g.textBaseline = 'middle'; g.textAlign = 'center';
  g.fillText(year, c.width / 2, c.height / 2 + fs * .04); g.strokeStyle = '#D63C34'; g.lineWidth = 12; g.strokeRect(14, 12, c.width - 28, c.height - 24);
  g.globalCompositeOperation = 'destination-out'; const R = rnd(7); for (let i = 0; i < 2600; i++) { g.globalAlpha = R() * .8; g.beginPath(); g.arc(R() * c.width, R() * c.height, R() * 2.6, 0, 7); g.fill(); }
  return (S2C[year] = c); }
function sS2T(t, s) {   // the Season 2 title card, 10 s
  const l = t - s.t0, INK = '#161514', PAPER = '#F2EDE3', RED = '#D63C34', ease = k => k * k * (3 - 2 * k);
  x.fillStyle = INK; x.fillRect(0, 0, W, H);
  const out = 1 - ease(seg(l, 8.8, 10)), z = 1 + .035 * seg(l, 0, 10), ST = s2stamp(String(s.year || 1877));
  x.save(); x.translate(W / 2, H / 2); x.scale(z, z); x.translate(-W / 2, -H / 2);
  const ks = seg(l, .8, .94);
  if (ks > 0) { const up = ease(seg(l, 2.2, 3.0)), sc = (1.5 - .5 * eo(ks)) * (1 - .12 * up), sh = l > .94 && l < 1.25 ? (1 - (l - .94) / .31) * 6 : 0;
    x.save(); x.globalAlpha = ks * (1 - up) * out; x.translate(W / 2 + sh * Math.sin(l * 90), 540 - 60 * up + sh * Math.cos(l * 77)); x.rotate(-3 * Math.PI / 180); x.scale(sc, sc); x.drawImage(ST, -ST.width / 2, -ST.height / 2); x.restore(); }
  if (LOGO2) { const LH = 400, lw = LH * LOGO2.width / LOGO2.height, kl = ease(seg(l, 2.8, 3.6)) * out; if (kl > 0) { x.globalAlpha = kl; x.drawImage(LOGO2, (W - lw) / 2, 150 + (1 - kl) * 14, lw, LH); } }
  const k1 = ease(seg(l, 4.8, 5.4)) * out, k2 = ease(seg(l, 5.9, 6.6)) * out, kr = ease(seg(l, 5.2, 6.0)) * out;
  x.textAlign = 'center'; x.textBaseline = 'alphabetic';
  if (k1 > 0) { x.globalAlpha = k1; x.fillStyle = PAPER; x.font = '600 40px Mono'; x.letterSpacing = '12px'; x.fillText('SEASON 2', W / 2 + 6, 668); x.letterSpacing = '0px'; }
  if (kr > 0) { x.globalAlpha = kr; x.fillStyle = RED; const rw = 220 * kr; x.fillRect(W / 2 - rw / 2, 708, rw, 5); }
  if (k2 > 0) { x.globalAlpha = k2; x.fillStyle = PAPER; x.font = 'italic 400 64px LoraI'; x.fillText('The Towns That Fought Back', W / 2, 800 + (1 - k2) * 10); }
  x.restore(); x.globalAlpha = 1;
  x.globalCompositeOperation = 'overlay'; x.globalAlpha = .07; x.fillStyle = GRAIN[Math.floor(t * 30) % 6]; x.fillRect(0, 0, W, H); x.globalCompositeOperation = 'source-over'; x.globalAlpha = 1;
  if (out < 1) { x.globalAlpha = 1 - out; x.fillStyle = '#000'; x.fillRect(0, 0, W, H); x.globalAlpha = 1; }
}
function sStampYear(t, s) {   // a year stamped on a picture (or on black), quick, for the montage
  const l = t - s.t0; if (s.img && IM[s.img]) { cover(IM[s.img], -10, -10, W + 20, H + 20, { z: lerp(1.02, 1.1, LK(t, s)), grade: s.grade || 'b', fx: s.fx, fy: s.fy }); shade(0, 0, W, H, s.dim ?? .42); } else ground();
  stamp(String(s.y), 960, s.sub ? 500 : 540, t, s.t0 + (s.at ?? .15), { s: s.size || 220, rot: -4, seed: s.y % 9, id: 'ty' });
  if (s.sub) txt(s.sub, 960, 700, { s: 36, f: 'Mono', w: 600, ls: 8, c: C.cream, al: 'center', a: seg(l, .6, 1.1), sh: 'rgba(0,0,0,.9)', id: 'tys' });
  if (s.place) txt(s.place, 960, 250, { s: 34, f: 'Mono', w: 600, ls: 8, c: C.cream, al: 'center', a: seg(l, .2, .6), sh: 'rgba(0,0,0,.9)', id: 'typ' });
  srcTag(s.tag, 60, 60, .8, 'tg');
  const f = 1 - seg(l, 0, .1); if (f > 0 && s.flash) { x.save(); x.globalAlpha = f * .6; x.fillStyle = '#fff'; x.fillRect(0, 0, W, H); x.restore(); }
}
function sDate(t, s) {   // SUNDAY 31 JANUARY · NEW EPISODES SUNDAYS AND WEDNESDAYS
  const l = t - s.t0; x.fillStyle = '#161514'; x.fillRect(0, 0, W, H);
  if (LOGO2) { const LH = 230, lw = LH * LOGO2.width / LOGO2.height; x.globalAlpha = seg(l, 0, .5); x.drawImage(LOGO2, (W - lw) / 2, 150, lw, LH); x.globalAlpha = 1; }
  drop('SUNDAY 31 JANUARY', 960, 560, t, s.t0 + .4, { s: 110, al: 'center', c: '#F2EDE3', id: 'd1' });
  stamp('SEASON 2', 960, 690, t, s.t0 + 1.0, { s: 60, rot: -3, seed: 2, id: 'd2' });
  txt('NEW EPISODES SUNDAYS AND WEDNESDAYS', 960, 800, { s: 34, f: 'Mono', w: 600, ls: 6, c: C.dim, al: 'center', a: seg(l, 1.5, 2.0), id: 'd3' });
  const f = seg(t, FILM.dur - 1.0, FILM.dur); if (f > 0) shade(0, 0, W, H, f);
}
