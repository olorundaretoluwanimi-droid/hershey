// ── Episode 11 (Season 2, Episode 1) · "Milton Hershey Built His Workers a Perfect Town. Then They Went on Strike" ─────────────
// Series look kept (dark warm ground, Plex, Source Serif italic quotes, red only for dates and numbers, 47 px captions, mono tags).
// This episode's motion graphics: every chapter opens with its year pressed into a tablet of milk chocolate that lands on the place;
// Chocolate Avenue drawn at dusk with its Kiss-shaped streetlights coming on one by one; Milton Hershey's journey across a map, with
// the failures crossed out; the dairy farms sending milk to the factory until the flow stops and the milk pools; 5,000 share
// certificates stacking and sliding into the school's trust; the factory roofline filling with sit-down strikers and the flag
// changing; a red handkerchief; the crowd of 7 April as dots, four to one; a newspaper headline card; the Depression buildings on a
// timeline; the trustees' 10–7 vote; the season map to South Bend.

// captions carry an id so the overlap check sees them
function subs(t) { const s = FILM.subs.find(q => t >= q.t0 && t < q.t1); if (!s) return;
  x.save(); x.shadowColor = 'rgba(0,0,0,1)'; x.shadowBlur = 14; txt(s.text, W / 2, 1022, { s: 47, w: 500, al: 'center' }); txt(s.text, W / 2, 1022, { s: 47, w: 500, al: 'center', id: 'sub' }); x.restore(); }
const TT = v => v && typeof v === 'object' ? v.T : v;   // build_film resolves {L: line, f: fraction} → {T: seconds}
const CH = { a: '#4b2a17', b: '#2e190e', c: '#6a3d22', hi: '#8a5634', lo: '#1b0e07' };   // milk chocolate

// ── the map (contiguous U.S., schematic) ──
__MAP__
Object.assign(PL, { hershey: [-76.65, 40.29, 'HERSHEY'], lancaster: [-76.31, 40.04, 'LANCASTER'], philadelphia: [-75.16, 39.95, 'PHILADELPHIA'],
  denver: [-104.99, 39.74, 'DENVER'], neworleans: [-90.07, 29.95, 'NEW ORLEANS'], southbend: [-86.25, 41.68, 'SOUTH BEND'], martinsburg: [-77.96, 39.46, 'MARTINSBURG'],
  derry: [-76.65, 40.29, 'DERRY CHURCH'], palmyra: [-76.59, 40.31, 'PALMYRA'] });
const VEAST = { lon0: -108, lon1: -69, lat0: 28, lat1: 46.5, X: 80, Y: 110, w: 1760, h: 800 };

// ── the chapter card: the year pressed into a chocolate tablet that lands on the place ──
const TAB = {};
function tablet(year) {   // 4 × 2 raised squares, the year pressed across them
  if (TAB[year]) return TAB[year];
  const w = 820, h = 330, c = mk(w + 80, h + 80), g = c.getContext('2d'), o = 40, r = 22;
  const path = (X, Y, ww, hh, rr) => { g.beginPath(); g.moveTo(X + rr, Y); g.arcTo(X + ww, Y, X + ww, Y + hh, rr); g.arcTo(X + ww, Y + hh, X, Y + hh, rr); g.arcTo(X, Y + hh, X, Y, rr); g.arcTo(X, Y, X + ww, Y, rr); g.closePath(); };
  g.shadowColor = 'rgba(0,0,0,.8)'; g.shadowBlur = 34; g.shadowOffsetY = 14; path(o, o, w, h, r); g.fillStyle = CH.b; g.fill(); g.shadowColor = 'transparent';
  const gr = g.createLinearGradient(0, o, 0, o + h); gr.addColorStop(0, CH.c); gr.addColorStop(.5, CH.a); gr.addColorStop(1, CH.b); path(o, o, w, h, r); g.fillStyle = gr; g.fill();
  const cols = 4, rows = 2, pad = 26, gap = 16, cw = (w - pad * 2 - gap * (cols - 1)) / cols, chh = (h - pad * 2 - gap * (rows - 1)) / rows;
  for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) {
    const X = o + pad + i * (cw + gap), Y = o + pad + j * (chh + gap), b = 9;
    path(X, Y, cw, chh, 8); g.fillStyle = CH.a; g.fill();
    g.save(); path(X, Y, cw, chh, 8); g.clip();
    g.fillStyle = 'rgba(255,214,170,.20)'; g.fillRect(X, Y, cw, b); g.fillRect(X, Y, b, chh);                    // lit bevel, top and left
    g.fillStyle = 'rgba(0,0,0,.38)'; g.fillRect(X, Y + chh - b, cw, b); g.fillRect(X + cw - b, Y, b, chh);         // shaded bevel
    const sh = g.createLinearGradient(X, Y, X + cw, Y + chh); sh.addColorStop(0, 'rgba(255,230,200,.10)'); sh.addColorStop(.45, 'rgba(255,230,200,0)'); g.fillStyle = sh; g.fillRect(X, Y, cw, chh);
    g.restore();
  }
  const fs = 200, ty = o + h / 2 + fs * .36; g.font = `700 ${fs}px Sans`; g.textAlign = 'center'; g.letterSpacing = '10px';
  g.fillStyle = 'rgba(0,0,0,.85)'; g.fillText(String(year), o + w / 2 - 5, ty - 5);                // the pressed letters: a dark upper-left wall,
  g.fillStyle = 'rgba(255,222,185,.62)'; g.fillText(String(year), o + w / 2 + 4, ty + 4);           // a lit lower-right wall,
  g.fillStyle = '#1e0f07'; g.fillText(String(year), o + w / 2, ty);                                  // and the floor of the cut
  g.strokeStyle = 'rgba(255,226,190,.35)'; g.lineWidth = 2; g.strokeText(String(year), o + w / 2 + 1, ty + 1);
  g.globalCompositeOperation = 'source-atop'; g.globalAlpha = .18; g.drawImage(SPECK, 0, 0, c.width, c.height);
  c._w = w; c._h = h; c._o = o; return (TAB[year] = c);
}
function crumbs(X, Y, w, l, seed = 3) {   // a few chocolate flakes thrown sideways when the tablet lands
  if (l < 0 || l > 1.1) return; const R = rnd(seed); x.save();
  for (let i = 0; i < 46; i++) { const side = R() < .5 ? -1 : 1, sx = X + side * (w / 2 - 20 * R()), vx = side * (40 + R() * 220), vy = -(30 + R() * 140), px = sx + vx * l, py = Y + vy * l + 300 * l * l;
    x.globalAlpha = (1 - l / 1.1) * .8; x.fillStyle = R() < .5 ? CH.c : CH.b; x.fillRect(px, py, 2 + R() * 4, 2 + R() * 3); }
  x.restore();
}
function insetMap(X, Y, w, h, to, k) {
  const v = { lon0: -108, lon1: -69, lat0: 28, lat1: 46.5, X, Y, w, h }, P = proj(v);
  x.save(); x.globalAlpha = k; shade(X - 14, Y - 14, w + 28, h + 28, .72); usShape(P, { lw: 1.2, fill: '#2c241c' });
  const p = PL[to] || PL.hershey, [px, py] = P(p[0], p[1]); dot(px, py, 1, C.red, 5); x.restore();
}
function sTablet(t, s) {
  const l = t - s.t0, land = .6, kL = seg(l, land - .42, land), after = l - land;
  const sh = after > 0 && after < .3 ? (1 - after / .3) * 5 : 0, jx = sh * Math.sin(l * 90), jy = sh * Math.cos(l * 77);
  x.save(); x.translate(jx, jy);
  if (s.img) cover(IM[s.img], -10, -10, W + 20, H + 20, { z: lerp(1.04, 1.12, LK(t, s)), fx: s.fx, fy: s.fy, grade: s.grade });
  x.restore();
  shade(0, 0, W, H, s.dim ?? .52); const gb = x.createLinearGradient(0, 260, 0, 880); gb.addColorStop(0, 'rgba(21,17,13,0)'); gb.addColorStop(.5, 'rgba(21,17,13,.6)'); gb.addColorStop(1, 'rgba(21,17,13,0)'); x.fillStyle = gb; x.fillRect(0, 260, W, 620);
  if (s.place) txt(s.place.toUpperCase(), 960, 290, { s: 34, f: 'Mono', w: 600, ls: 8, c: C.cream, al: 'center', a: seg(l, .1, .5), sh: 'rgba(0,0,0,.95)', id: 'cplace' });
  if (kL > 0) { const c = tablet(s.year), sc = .8, y = lerp(-260, 545, ei(kL)) + (after > 0 ? Math.sin(after * 22) * Math.exp(-after * 9) * -10 : 0);
    x.save(); x.translate(960, y); x.rotate(lerp(-5, -1.2, kL) * Math.PI / 180); x.scale(sc, sc); x.drawImage(c, -c.width / 2, -c.height / 2); x.restore();
    if (REC && kL >= 1) REC.push({ id: 'ctab', text: String(s.year), x0: 960 - c._w * sc / 2, y0: 545 - c._h * sc / 2, x1: 960 + c._w * sc / 2, y1: 545 + c._h * sc / 2 }); }
  crumbs(960, 660, 640, after, (parseInt(s.year) || 7) % 11);
  if (s.title) { const kt = seg(l, 1.1, 1.6); hair(960 - 60 * kt, 760, 960 + 60 * kt, 760, C.red, 3); txt(s.title, 960, 830, { s: 44, w: 500, al: 'center', a: kt, sh: 'rgba(0,0,0,.9)', id: 'ctitle' }); }
  if (s.to) insetMap(1580, 880, 280, 130, s.to, seg(l, 1.0, 1.5));
  srcTag(s.tag, 60, 1040, seg(l, 1.2, 1.8) * .85, 'tg');
}

// ── Chocolate Avenue at dusk: the Kiss streetlights come on, one by one ──
function kissHead(X, Y, s, lit, wrapped) {   // a Kiss-shaped lamp head: flat base, curved sides, a point (and on wrapped ones a paper plume)
  x.save(); x.translate(X, Y); x.scale(s, s);
  if (lit > 0) { const g = x.createRadialGradient(0, 40, 4, 0, 40, 150); g.addColorStop(0, `rgba(255,214,150,${.55 * lit})`); g.addColorStop(1, 'rgba(255,190,110,0)'); x.fillStyle = g; x.fillRect(-150, -110, 300, 300); }
  x.beginPath(); x.moveTo(-34, 30); x.bezierCurveTo(-34, 4, -16, -10, -3, -34); x.lineTo(3, -34); x.bezierCurveTo(16, -10, 34, 4, 34, 30); x.closePath();
  const gr = x.createLinearGradient(-34, 0, 34, 0);
  if (wrapped) { gr.addColorStop(0, '#6d7177'); gr.addColorStop(.35, '#d6d9dd'); gr.addColorStop(.6, '#8b9096'); gr.addColorStop(1, '#4b4f55'); }
  else { gr.addColorStop(0, '#2a170c'); gr.addColorStop(.35, '#6b4128'); gr.addColorStop(1, '#1f1209'); }
  x.fillStyle = gr; x.fill();
  if (wrapped) { x.strokeStyle = 'rgba(40,40,44,.5)'; x.lineWidth = 1.2; for (let i = -2; i <= 2; i++) { x.beginPath(); x.moveTo(i * 9, 28); x.quadraticCurveTo(i * 5, 0, 0, -30); x.stroke(); }
    x.fillStyle = '#e9e4d6'; x.beginPath(); x.moveTo(0, -34); x.quadraticCurveTo(10, -52, 22, -58); x.lineTo(25, -52); x.quadraticCurveTo(12, -46, 3, -32); x.fill(); }
  x.fillStyle = lit > 0 ? `rgba(255,226,170,${.35 + .65 * lit})` : '#3a3128'; x.beginPath(); x.ellipse(0, 30, 33, 7, 0, 0, 7); x.fill();
  x.restore();
}
function sAvenue(t, s) {
  const l = t - s.t0, z = lerp(1, 1.07, LK(t, s));
  const sky = x.createLinearGradient(0, 0, 0, 640); sky.addColorStop(0, '#141a2b'); sky.addColorStop(.6, '#3b2b2a'); sky.addColorStop(1, '#6a4330'); x.fillStyle = sky; x.fillRect(0, 0, W, H);
  x.save(); x.translate(W / 2, 560); x.scale(z, z); x.translate(-W / 2, -560);
  const VX = 960, VY = 560;
  // the two smokestacks far down the avenue
  [[1010, 230], [1052, 250]].forEach(([sx, top], i) => { x.fillStyle = '#2a1e18'; x.fillRect(sx, top, 26, VY - top); x.fillStyle = 'rgba(233,223,198,.32)';
    x.font = '600 15px Mono'; x.textAlign = 'center'; const word = i ? 'COCOA' : 'HERSHEY'; for (let k = 0; k < word.length; k++) x.fillText(word[k], sx + 13, top + 26 + k * 19); });
  // buildings both sides (seeded), in perspective
  const R = rnd(11);
  for (const side of [-1, 1]) for (let i = 0; i < 9; i++) { const d0 = 1 + i * .9, d1 = d0 + .9, xa = VX + side * 1200 / d0, xb = VX + side * 1200 / d1, hh = (180 + R() * 260);
    x.fillStyle = i % 2 ? '#1d1612' : '#231a14'; x.beginPath(); x.moveTo(xa, VY + 520 / d0); x.lineTo(xa, VY - hh / d0); x.lineTo(xb, VY - hh / d1); x.lineTo(xb, VY + 520 / d1); x.closePath(); x.fill();
    if (R() < .7) { x.fillStyle = `rgba(255,200,130,${.15 + .2 * seg(l, .5, 2)})`; for (let w = 0; w < 3; w++) { const xx = lerp(xa, xb, .2 + w * .25), d = lerp(d0, d1, .2 + w * .25); x.fillRect(xx - 6 / d, VY - hh * .55 / d, 12 / d, 18 / d); } } }
  // the road
  x.fillStyle = '#17120e'; x.beginPath(); x.moveTo(VX - 700, H + 60); x.lineTo(VX - 10, VY); x.lineTo(VX + 10, VY); x.lineTo(VX + 700, H + 60); x.closePath(); x.fill();
  x.strokeStyle = 'rgba(233,223,198,.25)'; x.setLineDash([30, 40]); x.lineWidth = 3; x.beginPath(); x.moveTo(VX, H + 60); x.lineTo(VX, VY); x.stroke(); x.setLineDash([]);
  // the lamps, near to far, lighting one after another
  const la = TT(s.lightAt) ?? s.t0 + .8, N = 9;
  for (let i = N - 1; i >= 0; i--) for (const side of [-1, 1]) { const d = 1.15 + i * .85, px = VX + side * 520 / d, base = VY + 470 / d, top = VY - 330 / d, sc = 1.25 / d;
    const k = seg(t, la + i * .32 + (side > 0 ? .12 : 0), la + i * .32 + (side > 0 ? .12 : 0) + .35);
    x.strokeStyle = '#0f0b08'; x.lineWidth = Math.max(1.5, 9 / d); x.beginPath(); x.moveTo(px, base); x.lineTo(px, top); x.quadraticCurveTo(px, top - 30 / d, px - side * 60 / d, top - 30 / d); x.stroke();
    if (k > 0) { x.save(); x.globalAlpha = k * .5; const g = x.createRadialGradient(px - side * 60 / d, base, 2, px - side * 60 / d, base, 260 / d); g.addColorStop(0, 'rgba(255,200,130,.5)'); g.addColorStop(1, 'rgba(255,200,130,0)'); x.fillStyle = g; x.beginPath(); x.ellipse(px - side * 60 / d, base, 260 / d, 60 / d, 0, 0, 7); x.fill(); x.restore(); }
    kissHead(px - side * 60 / d, top - 30 / d + 40 * sc, sc, k, (i + (side > 0 ? 1 : 0)) % 2 === 0); }
  x.restore();
  if (s.label) txt(s.label, 960, 120, { s: 30, f: 'Mono', w: 600, ls: 8, c: C.cream, al: 'center', a: seg(l, .6, 1.2) * (s.labelOut ? 1 - seg(t, TT(s.labelOut), TT(s.labelOut) + .6) : 1), sh: 'rgba(0,0,0,.9)', id: 'avl' });
  srcTag(s.tag || 'DRAWING · CHOCOLATE AVENUE AND ITS KISS-SHAPED STREETLIGHTS (1963)', 60, 60, .8, 'tg'); items(t, s, s.items);
}

// ── the journey: Lancaster → Philadelphia → Denver → Chicago → New Orleans → New York → Lancaster ──
function xMark(X, Y, k) { if (k <= 0) return; x.save(); x.strokeStyle = C.red; x.lineWidth = 7; x.lineCap = 'round'; const r = 20 * lerp(1.6, 1, eo(k)); x.globalAlpha = k;
  x.beginPath(); x.moveTo(X - r, Y - r); x.lineTo(X + r, Y + r); x.moveTo(X + r, Y - r); x.lineTo(X - r, Y + r); x.stroke(); x.restore(); }
function sJourney(t, s) {
  const l = t - s.t0, P = proj(VEAST); usShape(P, { a: seg(l, 0, .5) });
  let prev = null;
  (s.stops || []).forEach((st, i) => { const p = PL[st.to], [px, py] = P(p[0], p[1]), a0 = TT(st.at) ?? s.t0 + .6 + i, k = eio(seg(t, a0, a0 + 1.1));
    if (prev && k > 0) { const Q = arcPath(prev, [px, py], st.bend ?? -.15); x.save(); x.strokeStyle = 'rgba(233,223,198,.75)'; x.lineWidth = 3; x.setLineDash([10, 9]); x.beginPath();
      for (let u = 0; u <= k + 1e-6; u += .02) { const [a, b] = Q(Math.min(u, k)); u ? x.lineTo(a, b) : x.moveTo(a, b); } x.stroke(); x.restore(); }
    if (!prev || k >= 1) { const ka = prev ? seg(t, a0 + 1.1, a0 + 1.5) : seg(t, a0, a0 + .4); dot(px, py, ka, st.ok ? C.red : '#F1E7D3', st.ok ? 11 : 8, ka);
      if (!st.nolabel) txt(p[2], px + (st.lx ?? 18), py + (st.ly ?? -16), { s: 26, f: 'Mono', w: 600, ls: 2, c: C.cream, al: st.al || 'left', a: ka, sh: 'rgba(0,0,0,.95)', id: 'jl' + i });
      if (st.year) txt(st.year, px + (st.lx ?? 18), py + (st.ly ?? -16) + 34, { s: 24, f: 'Mono', w: 600, c: C.red, al: st.al || 'left', a: ka, sh: 'rgba(0,0,0,.95)', id: 'jy' + i });
      if (st.fail) xMark(px, py, seg(t, TT(st.fail), TT(st.fail) + .18)); }
    prev = [px, py]; });
  srcTag(s.tag, 110, 1040 - 80, 0); items(t, s, s.items);
}

// ── the milk: farms send it to the factory, every day; then the flow stops, and it pools ──
const FARMS = (() => { const R = rnd(37), out = []; for (let i = 0; i < 84; i++) { const a = R() * Math.PI * 2, r = 170 + Math.sqrt(R()) * 300;
  out.push({ x: 960 + Math.cos(a) * r * 1.85, y: 500 + Math.sin(a) * r * .95, bend: (R() - .5) * .4, ph: R() }); } return out.filter(f => f.y > 120 && f.y < 880 && f.x > 90 && f.x < 1830); })();
function barn(X, Y, s, a = 1) { x.save(); x.globalAlpha *= a; x.translate(X, Y); x.scale(s, s); x.fillStyle = '#7a3324'; x.beginPath(); x.moveTo(-10, 8); x.lineTo(-10, -2); x.lineTo(0, -10); x.lineTo(10, -2); x.lineTo(10, 8); x.closePath(); x.fill();
  x.fillStyle = '#d8ccb2'; x.fillRect(-2.5, 1, 5, 7); x.restore(); }
function factoryIcon(X, Y, s = 1, smoke = 1, t = 0) { x.save(); x.translate(X, Y); x.scale(s, s);
  if (smoke > 0) for (let i = 0; i < 8; i++) { const u = ((t * .25 + i / 8) % 1); x.fillStyle = `rgba(200,190,175,${.25 * (1 - u) * smoke})`; x.beginPath(); x.arc(-6 + u * 30, -92 - u * 90, 8 + u * 22, 0, 7); x.fill(); }
  x.fillStyle = '#c9a77f'; x.fillRect(-70, -30, 140, 50); x.fillRect(-40, -52, 60, 22); x.fillStyle = '#5c3a24'; x.fillRect(-12, -96, 12, 66); x.fillRect(8, -88, 12, 58);
  x.fillStyle = '#3b271a'; for (let i = 0; i < 6; i++) x.fillRect(-60 + i * 22, -18, 12, 14); x.restore(); }
function sMilk(t, s) {
  const l = t - s.t0; ground();
  x.save(); x.globalAlpha = seg(l, 0, .6); const R = rnd(5);
  for (let i = 0; i < 160; i++) { x.fillStyle = ['#211a12', '#1f1c12', '#251d14', '#1b1710'][i % 4]; const fx = R() * W, fy = 100 + R() * 820; x.save(); x.translate(fx, fy); x.rotate((R() - .5) * .4); x.fillRect(-60, -30, 120 + R() * 80, 60 + R() * 40); x.restore(); }
  x.restore();
  const stop = TT(s.stopAt) ?? 1e9, flowA = TT(s.flowAt) ?? s.t0 + 1, poolK = seg(t, stop + .4, stop + 4);
  FARMS.forEach((f, i) => { const kf = seg(t, s.t0 + .3 + i * .012, s.t0 + .8 + i * .012); if (kf <= 0) return;
    const Q = arcPath([f.x, f.y], [960, 500], f.bend), kd = seg(t, flowA + i * .01, flowA + .9 + i * .01);
    x.save(); x.lineWidth = 2; x.strokeStyle = t < stop ? `rgba(242,237,227,${.55 * kd})` : `rgba(120,110,98,${.4 * kd})`; x.setLineDash([7, 13]);
    x.lineDashOffset = -(Math.min(t, stop) - flowA) * 60 - f.ph * 20; x.beginPath(); for (let u = 0; u <= kd + 1e-6; u += .05) { const [a, b] = Q(Math.min(u, kd)); u ? x.lineTo(a, b) : x.moveTo(a, b); } x.stroke(); x.restore();
    if (poolK > 0) { x.save(); x.globalAlpha = .85 * poolK; x.fillStyle = '#F2EDE3'; x.beginPath(); x.ellipse(f.x + 6, f.y + 10, 4 + 13 * eo(poolK) * (.6 + f.ph * .6), 2 + 5 * eo(poolK), 0, 0, 7); x.fill(); x.restore(); }
    barn(f.x, f.y, 1.1, kf); });
  factoryIcon(960, 520, 1, 1 - seg(t, stop, stop + 2), t);
  txt('HERSHEY', 960, 580, { s: 26, f: 'Mono', w: 600, ls: 4, c: C.cream, al: 'center', sh: 'rgba(0,0,0,.95)', id: 'mfac' });
  if (s.head) txt(s.head, 960, 96, { s: 28, f: 'Mono', w: 600, ls: 6, c: C.dim, al: 'center', a: seg(l, .3, .9), id: 'mhead' });
  srcTag(s.tag || 'DRAWING · DAIRY FARMS AROUND THE FACTORY (ILLUSTRATIVE, NOT TO SCALE)', 60, 60, .8, 'tg'); items(t, s, s.items);
}

// ── 1918: 5,000 shares, stacking, then into the trust ──
function cert(X, Y, r, a = 1) { x.save(); x.globalAlpha *= a; x.translate(X, Y); x.rotate(r); x.shadowColor = 'rgba(0,0,0,.45)'; x.shadowBlur = 8; x.fillStyle = '#e7dcc1'; x.fillRect(-150, -46, 300, 92); x.shadowBlur = 0;
  x.strokeStyle = '#4f6a4a'; x.lineWidth = 3; x.strokeRect(-140, -36, 280, 72); x.strokeStyle = 'rgba(79,106,74,.5)'; x.lineWidth = 1; x.strokeRect(-132, -28, 264, 56);
  x.fillStyle = '#4f6a4a'; x.font = '600 13px Mono'; x.textAlign = 'center'; x.fillText('HERSHEY CHOCOLATE COMPANY', 0, -8); x.font = '600 11px Mono'; x.fillText('ONE HUNDRED SHARES', 0, 12);
  x.restore(); }
function sShares(t, s) {
  const l = t - s.t0, give = TT(s.giveAt) ?? 1e9, n = 50, k = seg(t, s.t0 + .4, s.t0 + 4.2), mv = eio(seg(t, give, give + 1.6));
  ground(); const gx = lerp(760, 520, mv);
  for (let i = 0; i < Math.floor(k * n); i++) { const R = rnd(i + 3), r = (R() - .5) * .14, y = 820 - i * 9; cert(gx + (R() - .5) * 30, y, r); }
  if (k > 0 && k < 1) { const i = Math.floor(k * n), u = (k * n) % 1, R = rnd(i + 3); cert(gx + (R() - .5) * 30, lerp(-80, 820 - i * 9, eo(u)), (R() - .5) * .14 + (1 - u) * .6); }
  txt(num(Math.round(k * 5000)) + ' SHARES', gx, 280 - 0, { s: 72, f: 'Mono', w: 600, c: C.red, al: 'center', a: seg(l, .4, .8), sh: 'rgba(0,0,0,.9)', id: 'shn' });
  const kb = seg(t, give + .6, give + 1.4);
  if (kb > 0) { const bx = 1420, by = 560; x.save(); x.globalAlpha = kb; paperCard(bx - 260, by - 260, 520, 520, t);
    txt('THE TRUST', bx, by - 150, { s: 22, f: 'Mono', w: 600, ls: 4, c: C.ink2, al: 'center', id: 'tr0' });
    txt('HERSHEY', bx, by - 70, { s: 64, w: 700, c: C.ink, al: 'center', id: 'tr1' }); txt('INDUSTRIAL', bx, by, { s: 64, w: 700, c: C.ink, al: 'center', id: 'tr2' }); txt('SCHOOL', bx, by + 70, { s: 64, w: 700, c: C.ink, al: 'center', id: 'tr3' });
    txt('FOR ORPHAN BOYS · 1909', bx, by + 150, { s: 22, f: 'Mono', w: 600, ls: 2, c: C.ink2, al: 'center', id: 'tr4' }); x.restore();
    if (kb >= 1) { x.save(); x.strokeStyle = C.red; x.lineWidth = 5; x.setLineDash([14, 10]); const ka = seg(t, give + 1.4, give + 2.2); hair(gx + 170, 600, lerp(gx + 170, 1140, eo(ka)), 600, C.red, 5); x.restore(); } }
  srcTag(s.tag || 'ILLUSTRATION · 13 NOVEMBER 1918: 5,000 SHARES, ABOUT $60 MILLION, TO THE SCHOOL\'S TRUST', 60, 60, .8, 'tg'); items(t, s, s.items);
}

// ── the factory roofline, April 1937: strikers climb onto the roofs, the flag changes ──
function figure(X, Y, s, a = 1, col = '#1a120c') { x.save(); x.globalAlpha *= a; x.fillStyle = col; x.beginPath(); x.arc(X, Y - 15 * s, 4.5 * s, 0, 7); x.fill(); x.fillRect(X - 4 * s, Y - 10 * s, 8 * s, 12 * s); x.fillRect(X - 3.5 * s, Y + 2 * s, 3 * s, 9 * s); x.fillRect(X + .5 * s, Y + 2 * s, 3 * s, 9 * s); x.restore(); }
const ROOF = [[80, 560, 360], [440, 520, 300], [740, 480, 420], [1160, 540, 340], [1500, 580, 340]];
function sRoof(t, s) {
  const l = t - s.t0; const sky = x.createLinearGradient(0, 0, 0, 700); sky.addColorStop(0, '#3e4b5a'); sky.addColorStop(1, '#a89a86'); x.fillStyle = sky; x.fillRect(0, 0, W, H);
  const stop = TT(s.stopAt) ?? -1;
  for (const [sx, top] of [[880, 150], [960, 170]]) { const sm = t < stop || stop < 0 ? 1 : 1 - seg(t, stop, stop + 2.5);
    for (let i = 0; i < 10; i++) { const u = ((t * .2 + i / 10) % 1); x.fillStyle = `rgba(235,230,222,${.3 * (1 - u) * sm})`; x.beginPath(); x.arc(sx + 18 + u * 80, top - u * 120, 10 + u * 34, 0, 7); x.fill(); }
    x.fillStyle = '#4a2f20'; x.fillRect(sx, top, 36, 520 - top); }
  ROOF.forEach(([X, Y, w]) => { x.fillStyle = '#7a5a40'; x.fillRect(X, Y, w, 900 - Y); x.fillStyle = '#5c4230'; x.fillRect(X, Y, w, 12);
    x.fillStyle = '#2b1d14'; for (let i = 0; i < Math.floor(w / 46); i++) for (let j = 0; j < 4; j++) x.fillRect(X + 18 + i * 46, Y + 40 + j * 80, 24, 44); });
  x.fillStyle = '#1d1712'; x.fillRect(0, 900, W, 180);
  txt('CHOCOLATE AVENUE', 960, 960, { s: 24, f: 'Mono', w: 600, ls: 8, c: C.dim, al: 'center', id: 'rav' });
  // the flag on the tallest roof
  const fx = 950, fy = 480, fa = TT(s.flagAt) ?? 1e9, fk = seg(t, fa, fa + 1.6);
  hair(fx, fy, fx, fy - 170, '#1a120c', 4);
  const flagY = fk < .5 ? lerp(fy - 168, fy - 60, fk * 2) : lerp(fy - 60, fy - 168, (fk - .5) * 2), us = fk < .5;
  x.save(); x.translate(fx + 2, flagY); for (let i = 0; i < 7; i++) { x.fillStyle = us ? (i % 2 ? '#e9e2d4' : '#b2221f') : '#e9e2d4'; x.fillRect(0, i * 8, 90 + Math.sin(t * 6 + i) * 3, 8); }
  if (us) { x.fillStyle = '#2b3a64'; x.fillRect(0, 0, 38, 32); } else { x.fillStyle = '#b2221f'; x.font = '700 22px Sans'; x.fillText('C I O', 14, 36); } x.restore();
  // people on the roofs
  const fa0 = TT(s.figAt) ?? 1e9, R = rnd(9);
  for (let i = 0; i < 90; i++) { const r = ROOF[i % 5], fx2 = r[0] + 14 + R() * (r[2] - 28), k = seg(t, fa0 + i * .045, fa0 + i * .045 + .4); if (k > 0) figure(fx2, r[1] - 11 + (1 - eo(k)) * 12, 1.3, k); }
  srcTag(s.tag || 'DRAWING · THE FACTORY ROOFS, 2 APRIL 1937 (ILLUSTRATIVE)', 60, 60, .8, 'tg'); items(t, s, s.items);
}

// ── the red handkerchief ──
function sHanky(t, s) {
  const l = t - s.t0; ground(); const wa = TT(s.waveAt) ?? s.t0 + 1;
  const k0 = seg(t, s.t0 + .5, s.t0 + 1.2), k = .12 + .88 * seg(t, wa, wa + .6), wv = t - s.t0;
  if (k0 > 0) { x.globalAlpha = k0; const hx = 900 + Math.sin(wv * 3.4) * 70 * k, hy = 300 + Math.cos(wv * 6.8) * 14 * k; x.save();
    x.strokeStyle = '#3a2e24'; x.lineWidth = 46; x.lineCap = 'round'; x.beginPath(); x.moveTo(760, 980); x.quadraticCurveTo(800, 560, hx - 10, hy + 30); x.stroke();   // a sleeve
    x.fillStyle = '#c9a98a'; x.beginPath(); x.arc(hx - 6, hy + 18, 30, 0, 7); x.fill();   // the hand
    x.translate(hx, hy); x.rotate(.6 + Math.sin(wv * 3.4 + 1.2) * .35 * k);
    const N = 14, cw = 260, chh = 260; x.beginPath();
    const P = (u, v) => { const r = Math.hypot(u, v) / 1.4; return [u * cw * .95 + Math.sin(v * 5 - wv * 8) * 20 * r * k, v * chh + Math.sin(u * 4 - wv * 7) * 22 * r * k + 40 * r * r]; };
    for (let i = 0; i <= N; i++) { const [a, b] = P(i / N, 0); i ? x.lineTo(a, b) : x.moveTo(a, b); }
    for (let i = 0; i <= N; i++) { const [a, b] = P(1, i / N); x.lineTo(a, b); }
    for (let i = N; i >= 0; i--) { const [a, b] = P(i / N, 1); x.lineTo(a, b); }
    for (let i = N; i >= 0; i--) { const [a, b] = P(0, i / N); x.lineTo(a, b); } x.closePath();
    const g = x.createLinearGradient(0, 0, cw, chh); g.addColorStop(0, '#d63c34'); g.addColorStop(.5, '#9e221c'); g.addColorStop(1, '#c8332c'); x.fillStyle = g; x.globalAlpha = k; x.fill();
    x.strokeStyle = 'rgba(255,220,200,.25)'; x.lineWidth = 2; x.stroke(); x.restore(); }
  if (s.clock) typed(s.clock, 960, 860, t, s.t0 + .4, 1.0, { s: 44, al: 'center', id: 'hclk' });
  srcTag('DRAWING · 11 AM, 2 APRIL 1937: THE SIGNAL TO STOP THE MACHINES', 60, 60, .8, 'tg'); items(t, s, s.items);
}

// ── 7 April: the crowd as dots, four to one ──
const FAC = { x0: 980, y0: 250, x1: 1640, y1: 700, door: [1120, 700] };
function sCrowd(t, s) {
  const l = t - s.t0; ground();
  x.fillStyle = '#211a14'; x.fillRect(0, 760, W, 110); txt('CHOCOLATE AVENUE', 300, 826, { s: 24, f: 'Mono', w: 600, ls: 8, c: C.dim, id: 'cav' });
  x.strokeStyle = '#8a7a66'; x.lineWidth = 3; x.strokeRect(FAC.x0, FAC.y0, FAC.x1 - FAC.x0, FAC.y1 - FAC.y0); x.fillStyle = '#1b1510'; x.fillRect(FAC.x0 + 2, FAC.y0 + 2, FAC.x1 - FAC.x0 - 4, FAC.y1 - FAC.y0 - 4);
  txt('THE FACTORY', FAC.x0 + 20, FAC.y0 - 18, { s: 24, f: 'Mono', w: 600, ls: 4, c: C.cream, id: 'cfac' });
  const ga = TT(s.gatherAt) ?? s.t0 + 1, st = TT(s.stormAt) ?? 1e9, out = seg(t, st, st + 5), R = rnd(21);
  for (let i = 0; i < 60; i++) { const hx = FAC.x0 + 40 + R() * (FAC.x1 - FAC.x0 - 80), hy = FAC.y0 + 40 + R() * (FAC.y1 - FAC.y0 - 80), d = R();
    const u = eio(seg(out, d * .3, d * .3 + .55)), ex = lerp(hx, FAC.door[0] + (R() - .5) * 40, u), ey = lerp(hy, FAC.door[1] + 20, u), u2 = eio(seg(out, d * .3 + .55, 1)), px = lerp(ex, 40 + R() * 300, u2), py = lerp(ey, 790 + R() * 60, u2);
    dot(px, py, 1 - seg(out, .9, 1) * .6, C.red, 7); }
  for (let i = 0; i < 240; i++) { const sx = R() < .5 ? -40 : 40 + R() * 860, sy = R() < .5 ? 120 + R() * 580 : 980, tx = 80 + R() * 840, ty = 140 + R() * 600, d = R();
    const u = eio(seg(t, ga + d * 2.5, ga + d * 2.5 + 1.8)); let px = lerp(sx, tx, u), py = lerp(sy, ty, u);
    const v = eio(seg(out, d * .4, d * .4 + .5)); px = lerp(px, FAC.x0 + 40 + R() * (FAC.x1 - FAC.x0 - 80), v); py = lerp(py, FAC.y0 + 40 + R() * (FAC.y1 - FAC.y0 - 80), v);
    if (u > 0) dot(px, py, u, '#E9DFC6', 5.5); }
  const kl = seg(t, ga + 1.5, ga + 2.2) * (1 - seg(out, 0, .2));
  txt('FARMERS AND LOYAL WORKERS', 480, 110, { s: 26, f: 'Mono', w: 600, ls: 2, c: C.cream, al: 'center', a: kl, id: 'cl1' });
  txt('STRIKERS', FAC.x0 + (FAC.x1 - FAC.x0) / 2, FAC.y1 + 44, { s: 26, f: 'Mono', w: 600, ls: 2, c: C.red, al: 'center', a: seg(l, .5, 1) * (1 - seg(out, 0, .2)), id: 'cl2' });
  srcTag(s.tag || 'DIAGRAM · 7 APRIL 1937, THE STRIKERS OUTNUMBERED ABOUT FOUR TO ONE (ONE DOT ≈ 12 PEOPLE, ILLUSTRATIVE)', 60, 60, .8, 'tg'); items(t, s, s.items);
}

// ── a newspaper headline, typed on a card ──
function sHead(t, s) {
  const l = t - s.t0; if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.06, 1.12, LK(t, s)), grade: s.grade || 'b' }); shade(0, 0, W, H, .76); } else ground();
  const k = seg(l, .2, .8), w = 1380, h = 420, X = (W - w) / 2, Y = 270;
  x.save(); x.globalAlpha = clamp(k * 1.5); x.translate(0, (1 - eo(k)) * 24); x.shadowColor = 'rgba(0,0,0,.6)'; x.shadowBlur = 30; paperCard(X, Y, w, h, t); x.shadowBlur = 0;
  txt(s.paper.toUpperCase(), X + 60, Y + 70, { s: 22, f: 'Mono', w: 600, ls: 3, c: C.ink2, id: 'hp' }); hair(X + 60, Y + 96, X + w - 60, Y + 96, '#b9aa8a', 2);
  s.lines.forEach((ln, i) => drop(ln, X + 60, Y + 200 + i * 96, t, s.t0 + .8 + i * .4, { s: s.s || 76, c: C.ink, id: 'hl' + i }));
  x.restore();
  srcTag('HEADLINE ONLY, RESET IN TYPE · ' + s.paper.toUpperCase(), 60, 60, .8, 'tg'); items(t, s, s.items);
}

// ── 1930–1939: the buildings that kept men working, on a timeline ──
function sBuild(t, s) {
  const l = t - s.t0; ground(); const X0 = 150, X1 = 1770, Y = 840, y0 = 1928, y1 = 1940, xy = y => lerp(X0, X1, (y - y0) / (y1 - y0));
  const kl = seg(l, .2, 1.2); hair(X0, Y, lerp(X0, X1, eo(kl)), Y, '#8a7a66', 3);
  for (let y = y0; y <= y1; y++) { const k = seg(l, .2 + (y - y0) * .06, .5 + (y - y0) * .06); if (k <= 0) continue; hair(xy(y), Y - 8, xy(y), Y + 8, '#8a7a66', 2);
    if (y % 2 === 0) txt(String(y), xy(y), Y + 46, { s: 24, f: 'Mono', w: 600, c: C.dim, al: 'center', a: k, id: 'by' + y }); }
  const nb = (s.b || []).length;
  (s.b || []).forEach((b, i) => { const a0 = TT(b.at) ?? s.t0 + 1 + i, k = seg(t, a0, a0 + .45); if (k <= 0) return; const cx = lerp(300, 1620, nb > 1 ? i / (nb - 1) : .5), w = 280, h = 196, top = 330;
    x.save(); x.strokeStyle = C.red; x.lineWidth = 2; x.globalAlpha = k; x.beginPath(); x.moveTo(cx, top + h + 48); x.lineTo(xy(b.y), Y - 10); x.stroke(); x.restore();
    x.save(); x.globalAlpha = k; x.translate(0, (1 - eo(k)) * -40); x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 20; x.fillStyle = '#efe6d2'; x.fillRect(cx - w / 2 - 8, top - 8, w + 16, h + 48); x.shadowBlur = 0;
    if (b.img && IM[b.img]) cover(IM[b.img], cx - w / 2, top, w, h, { grade: b.grade || 'm', still: 1, fx: b.fx, fy: b.fy }); else { x.fillStyle = '#2a2119'; x.fillRect(cx - w / 2, top, w, h); }
    txt(b.name, cx, top + h + 30, { s: 17, f: 'Mono', w: 600, ls: 1, c: C.ink, al: 'center', id: 'bn' + i }); x.restore();
    stamp(String(b.lbl || b.y), cx, top - 34, t, a0 + .3, { s: 34, rot: -3, seed: i, id: 'bs' + i }); });
  srcTag(s.tag, 60, 60, .8, 'tg'); items(t, s, s.items);
}

// ── 17 September 2002: seventeen trustees, ten to seven ──
function sVote(t, s) {
  const l = t - s.t0; ground(); const va = TT(s.voteAt) ?? s.t0 + 1, order = [1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1], cx = 960, cy = 900, R = 560;
  let stop = 0, sell = 0;
  order.forEach((v, i) => { const a = Math.PI * (1.05 + i * .9 / 16), px = cx + Math.cos(a) * R, py = cy + Math.sin(a) * R * .62, k = seg(t, va + i * .32, va + i * .32 + .3);
    x.fillStyle = '#2a2119'; x.beginPath(); x.arc(px, py, 30, 0, 7); x.fill(); x.strokeStyle = '#5b4c3c'; x.lineWidth = 2; x.stroke();
    if (k > 0) { dot(px, py, k, v ? '#E9DFC6' : C.red, 30 * eo(k)); if (k >= 1) v ? stop++ : sell++; } });
  txt('17 TRUSTEES', cx, 300, { s: 30, f: 'Mono', w: 600, ls: 6, c: C.dim, al: 'center', a: seg(l, .2, .8), id: 'vh' });
  const kc = seg(t, va + .2, va + .6);
  txt(String(stop), cx - 200, 780, { s: 170, f: 'Mono', w: 600, c: C.cream, al: 'center', a: kc, id: 'vn1' }); txt('STOP THE SALE', cx - 200, 830, { s: 26, f: 'Mono', w: 600, ls: 2, c: C.cream, al: 'center', a: kc, id: 'vl1' });
  txt(String(sell), cx + 200, 780, { s: 170, f: 'Mono', w: 600, c: C.red, al: 'center', a: kc, id: 'vn2' }); txt('SELL', cx + 200, 830, { s: 26, f: 'Mono', w: 600, ls: 2, c: C.red, al: 'center', a: kc, id: 'vl2' });
  srcTag(s.tag || 'DIAGRAM · THE HERSHEY TRUST BOARD, 17 SEPTEMBER 2002 (ORDER OF VOTES ILLUSTRATIVE)', 60, 60, .8, 'tg'); items(t, s, s.items);
}
function sBid(t, s) {   // $12.5 BILLION, crossed out; NOT FOR SALE
  const l = t - s.t0; if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.04, 1.1, LK(t, s)), grade: s.grade }); shade(0, 0, W, H, .72); } else ground();
  txt('$12.5 BILLION', 960, 520, { s: 170, f: 'Mono', w: 600, c: C.cream, al: 'center', a: seg(l, .2, .6), sh: 'rgba(0,0,0,.9)', id: 'bid' });
  txt('WRIGLEY\'S OFFER', 960, 590, { s: 28, f: 'Mono', w: 600, ls: 4, c: C.dim, al: 'center', a: seg(l, .5, 1), id: 'bidl' });
  const xa = TT(s.crossAt) ?? 1e9, k = seg(t, xa, xa + .35); if (k > 0) { x.save(); x.strokeStyle = C.red; x.lineWidth = 12; x.lineCap = 'round'; x.beginPath(); x.moveTo(330, 490); x.lineTo(lerp(330, 1590, eo(k)), 470); x.stroke(); x.restore(); }
  if (s.stampAt) stamp('NOT FOR SALE', 960, 760, t, TT(s.stampAt), { s: 100, rot: -5, seed: 3, id: 'nfs' });
  srcTag(s.tag, 60, 60, .8, 'tg'); items(t, s, s.items);
}

// ── the season: Hershey → South Bend, and 1877 ──
function sNextS2(t, s) {
  const l = t - s.t0, P = proj(VEAST); usShape(P, { a: 1 });
  const [hx, hy] = P(PL.hershey[0], PL.hershey[1]), [bx, by] = P(PL.southbend[0], PL.southbend[1]);
  dot(hx, hy, 1, '#F1E7D3', 9); txt('HERSHEY', hx + 18, hy + 34, { s: 24, f: 'Mono', w: 600, ls: 2, c: C.cream, id: 'nh' });
  const a0 = TT(s.routeAt) ?? s.t0 + 1, k = eio(seg(t, a0, a0 + 1.6));
  if (k > 0) { const Q = arcPath([hx, hy], [bx, by], -.2); x.save(); x.strokeStyle = C.red; x.lineWidth = 4; x.beginPath(); for (let u = 0; u <= k + 1e-6; u += .02) { const [a, b] = Q(Math.min(u, k)); u ? x.lineTo(a, b) : x.moveTo(a, b); } x.stroke(); x.restore(); }
  if (k >= 1) { const kk = seg(t, a0 + 1.6, a0 + 2.2); dot(bx, by, kk, C.red, 11, kk); txt('SOUTH BEND, INDIANA', bx - 20, by - 70, { s: 30, f: 'Mono', w: 600, ls: 2, c: C.cream, al: 'right', a: kk, sh: 'rgba(0,0,0,.95)', id: 'nb1' });
    txt('STUDEBAKER · NEXT SUNDAY', bx - 20, by - 30, { s: 24, f: 'Mono', w: 600, ls: 2, c: C.red, al: 'right', a: kk, sh: 'rgba(0,0,0,.95)', id: 'nb2' }); }
  items(t, s, s.items);
}
function sYear(t, s) { const l = t - s.t0; if (s.img) { cover(IM[s.img], -10, -10, W + 20, H + 20, { z: lerp(1.04, 1.12, LK(t, s)), grade: s.grade }); shade(0, 0, W, H, s.dim ?? .45); }
  srcTag(s.tag, 60, 58, .85, 'tg'); if (s.y) stamp(String(s.y), 960, 520, t, s.t0 + .5, { s: 200, rot: -4, seed: s.y % 9, id: 'tyear' });
  if (s.sub) txt(s.sub, 960, 720, { s: 34, f: 'Mono', w: 600, ls: 6, c: C.cream, al: 'center', a: seg(l, 1.2, 1.8), sh: 'rgba(0,0,0,.9)', id: 'ysub' }); }
function sEnd(t, s) {
  const l = t - s.t0; cover(IM[s.img], 0, 0, W, H, { z: lerp(1, 1.05, LK(t, s)), grade: 'm', fx: s.fx, fy: s.fy });
  const kc = seg(l, 1, 2) * (1 - seg(l, 7.4, 8)); shade(0, 0, W, H, lerp(.35, .9, seg(l, 1, 3)) * (1 - .3 * seg(l, 7.4, 8)));
  const L = FILM.credits || []; if (kc > 0) L.forEach((c, i) => txt(c, W / 2, 220 + i * 50, { s: i === 0 ? 40 : 22, f: i === 0 ? 'Sans' : 'Mono', w: i === 0 ? 700 : 600, c: i === 0 ? C.cream : C.dim, al: 'center', a: kc * seg(l, 1.5 + i * .15, 2.2 + i * .15), id: 'cr' + i }));
  txt('MILL TOWN · SEASON 2 · THE TOWNS THAT FOUGHT BACK', W / 2, 110, { s: 28, f: 'Mono', w: 600, ls: 6, c: C.cream, al: 'center', a: seg(l, 8.2, 8.8), id: 'endh' });
}

// ── shared bits ──
__DIM__
const _items0 = items;
items = function (t, s, list) { _items0(t, s, (list || []).filter(it => it.k !== 'dim' && it.k !== 'tag'));
  for (const it of list || []) { if (it.k === 'dim') { const a0 = AT(s, it.at); if (t >= a0) dimLine(it.x0, it.y0, it.x1, it.y1, seg(t, a0, a0 + .9), it.text, it); }
    if (it.k === 'tag') { const a0 = AT(s, it.at); if (t >= a0) srcTag(it.text, it.x, it.y, seg(t, a0, a0 + .5), it.id || 'tg2'); } } };
function counter(s, t) {   // the chapter chip (top right): place and year
  if (!s.chip || ['tablet', 'title', 'end', 'card', 'avenue', 'next', 'yearcard', 'journey', 'head', 'vote', 'hanky', 'build', 'milk', 'shares', 'roof', 'crowd', 'bid', 'send', 's2title'].includes(s.type)) return;
  const w = Math.max(250, measure(s.chip[0], { s: 26, f: 'Mono', w: 600, ls: 2 }) + 120);
  x.save(); x.globalAlpha = .92; shade(W - w - 24, 24, w, 62, .82); x.fillStyle = C.red; x.fillRect(W - w - 24, 24, 4, 62);
  txt(s.chip[0], W - w - 4, 64, { s: 26, f: 'Mono', w: 600, ls: 2, c: C.cream, id: 'chip' }); txt(String(s.chip[1]), W - 40, 64, { s: 26, f: 'Mono', w: 600, c: C.red, al: 'right', id: 'chipy' }); x.restore();
}
const _srcTag0 = srcTag;
srcTag = function (str, X, Y, a = 1, id) { if (!str) return; if (Y < 30) { Y = 58; X = Math.max(X, 48); } const w = measure(str, { s: 17, f: 'Mono', w: 600, ls: 1 }) + 14; if (X + w > 1890) X = Math.max(20, 1890 - w); _srcTag0(str, X, Y, a, id); };

// ── Season 2 end sequence (user, 2026-12-15: not like Season 1): the season's towns light up on the map one by one toward 1877;
// credits run down the left; then the credits clear and the map stays for the 20-s end screen. ──
const S2TOWNS = [[-76.65, 40.29], [-86.25, 41.68], [-87.61, 41.69], [-74.17, 40.92], [-71.32, 42.64], [-87.35, 41.59], [-81.52, 41.08], [-81.40, 40.88],
  [-76.05, 42.10], [-112.53, 46.0], [-80.24, 40.62], [-104.62, 37.35], [-87.78, 43.74], [-83.0, 42.37], [-75.66, 41.41], [-82.17, 37.62], [-83.18, 42.32],
  [-87.55, 41.73], [-82.53, 42.62], [-75.96, 40.99], [-109.93, 31.45], [-92.97, 43.67], [-72.59, 42.10], [-79.91, 40.41], [-77.96, 39.46]];
function sSeasonEnd(t, s) {
  const l = t - s.t0; ground();
  const v = { lon0: -125, lon1: -66.5, lat0: 24.5, lat1: 49.5, X: 640, Y: 170, w: 1220, h: 700 }, P = proj(v);
  usShape(P, { a: seg(l, 0, .8), fill: '#211a14', stroke: '#5b4c3c', lw: 1.6 });
  const n = S2TOWNS.length;
  for (let i = n - 1; i >= 0; i--) { const [px, py] = P(S2TOWNS[i][0], S2TOWNS[i][1]), a0 = .8 + i * .26, k = seg(l, a0, a0 + .3), last = i === n - 1, first = i === 0;
    if (k <= 0) continue; dot(px, py, k, first || last ? C.red : '#E9DFC6', first || last ? 9 : 6, seg(l, a0, a0 + .9)); }
  const [hx, hy] = P(-76.65, 40.29), [bx, by] = P(-86.25, 41.68), [mx, my] = P(-77.96, 39.46);
  txt('HERSHEY · EPISODE 1', hx, hy - 60, { s: 20, f: 'Mono', w: 600, ls: 1, c: C.cream, al: 'center', a: seg(l, 1.0, 1.5), sh: 'rgba(0,0,0,.95)', id: 'eh' });
  txt('NEXT: SOUTH BEND', bx - 14, by - 22, { s: 20, f: 'Mono', w: 600, ls: 1, c: C.cream, al: 'right', a: seg(l, 1.3, 1.8), sh: 'rgba(0,0,0,.95)', id: 'eb' });
  const kf = seg(l, .8 + (n - 1) * .26, 1.4 + (n - 1) * .26);
  if (kf > 0) { txt('1877', mx - 22, my + 46, { s: 34, f: 'Mono', w: 600, c: C.red, al: 'right', a: kf, sh: 'rgba(0,0,0,.95)', id: 'e77' }); txt('THE FINALE · 18 JULY', mx - 22, my + 76, { s: 18, f: 'Mono', w: 600, ls: 1, c: C.cream, al: 'right', a: kf, sh: 'rgba(0,0,0,.95)', id: 'e77b' }); }
  txt('MILL TOWN · SEASON 2 · THE TOWNS THAT FOUGHT BACK', 1250, 120, { s: 24, f: 'Mono', w: 600, ls: 5, c: C.dim, al: 'center', a: seg(l, .4, 1.0), id: 'ehead' });
  // credits, down the left, then cleared for the end-screen elements
  const kc = seg(l, 1.2, 2.0) * (1 - seg(l, 8.2, 8.8)), L = FILM.credits || [];
  if (kc > 0) { x.save(); x.globalAlpha = kc; x.fillStyle = 'rgba(14,11,8,.7)'; x.fillRect(0, 0, 600, H); hair(600, 140, 600, 940, C.red, 2); x.restore();
    let y = 200; L.forEach((c, i) => { const ka = kc * seg(l, 1.4 + i * .2, 2.0 + i * .2);
      if (i === 0) { const ws = c.split(' '), lines = []; let cur = ''; ws.forEach(w => { const tr = cur ? cur + ' ' + w : w; if (measure(tr, { s: 34, w: 700 }) > 500) { lines.push(cur); cur = w; } else cur = tr; }); lines.push(cur);
        lines.forEach((ln, j) => txt(ln, 60, y + j * 44, { s: 34, w: 700, c: C.cream, a: ka, id: 'cr0' + j })); y += lines.length * 44 + 30; return; }
      const parts = c.split(' · '); parts.forEach((pt, j) => { txt(pt, 60, y, { s: 17, f: 'Mono', w: 600, ls: 1, c: j === 0 && /^(PHOTOGRAPHS|HISTORY)$/.test(pt) ? C.red : C.dim, a: ka, id: 'cr' + i + '_' + j }); y += 27; }); y += 14; }); }
  const f = seg(t, FILM.dur - 1.0, FILM.dur); if (f > 0) shade(0, 0, W, H, f);
}


// ── the Season 2 logo (handoff 31 Dec 2026): 2–3 s over chapter 1's first picture, lower left on a dark plate, silent ──
let S2LOGO = null; const LOGOP = load('title/brand/MillTown_logo_stacked_for_dark.png').then(i => { S2LOGO = i; });
function logoOverlay(t) {
  const L_ = FILM.logo; if (!L_ || !S2LOGO || t < L_.t0 || t > L_.t1) return;
  const k = seg(t, L_.t0, L_.t0 + .4) * (1 - seg(t, L_.t1 - .4, L_.t1)), h = 150, w = h * S2LOGO.width / S2LOGO.height, X = 70, Y = 720;
  x.save(); x.globalAlpha = k * .82; rr(X - 28, Y - 26, Math.max(w, 300) + 56, h + 98, 10); x.fillStyle = '#100d0a'; x.fill(); x.restore();
  x.save(); x.globalAlpha = k; x.drawImage(S2LOGO, X + (Math.max(w, 300) - w) / 2, Y, w, h); x.restore();
  txt('SEASON 2 · EPISODE ' + (L_.ep || 1), X + Math.max(w, 300) / 2, Y + h + 46, { s: 20, f: 'Mono', w: 600, ls: 4, c: C.cream, al: 'center', a: k, id: 's2logo' });
}
const _counter0 = counter;
counter = function (s, t) { _counter0(s, t); logoOverlay(t); };


// ── the Mill Town Season 2 title card (user, 1 Jan 2027): straight after the cold open, 4 s, "This is Mill Town." 0.5 s in; ──
// the logo, SEASON 2 · EPISODE n, a red rule and the episode's title; fades out over the last 0.4 s into chapter 1's card
function sS2Title(t, s) {
  const l = t - s.t0, len = s.t1 - s.t0, INK = '#161514', PAPER = '#F2EDE3', RED = '#D63C34', ease = k => k * k * (3 - 2 * k);
  x.fillStyle = INK; x.fillRect(0, 0, W, H);
  const out = 1 - ease(seg(l, len - .4, len)), z = 1 + .02 * seg(l, 0, len);
  x.save(); x.translate(W / 2, H / 2); x.scale(z, z); x.translate(-W / 2, -H / 2);
  if (S2LOGO) { const LH = 330, lw = LH * S2LOGO.width / S2LOGO.height, kl = ease(seg(l, 0, .45)) * out; if (kl > 0) { x.globalAlpha = kl; x.drawImage(S2LOGO, (W - lw) / 2, 130 + (1 - kl) * 14, lw, LH); } }
  const k1 = ease(seg(l, .7, 1.1)) * out, kr = ease(seg(l, .9, 1.4)) * out, k2 = ease(seg(l, 1.2, 1.7)) * out;
  x.textAlign = 'center'; x.textBaseline = 'alphabetic';
  if (k1 > 0) { x.globalAlpha = k1; x.fillStyle = PAPER; x.font = '600 34px Mono'; x.letterSpacing = '10px'; x.fillText('SEASON 2 · EPISODE ' + (s.ep || 1), W / 2 + 5, 585); x.letterSpacing = '0px'; }
  if (kr > 0) { x.globalAlpha = kr; x.fillStyle = RED; const rw = 220 * kr; x.fillRect(W / 2 - rw / 2, 622, rw, 5); }
  if (k2 > 0) { x.globalAlpha = k2; x.fillStyle = PAPER; x.font = 'italic 400 56px LoraI'; (s.name || []).forEach((ln, i) => x.fillText(ln, W / 2, 720 + i * 76 + (1 - k2) * 10)); }
  x.restore(); x.globalAlpha = 1;
  x.globalCompositeOperation = 'overlay'; x.globalAlpha = .07; x.fillStyle = GRAIN[Math.floor(t * 30) % 6]; x.fillRect(0, 0, W, H); x.globalCompositeOperation = 'source-over'; x.globalAlpha = 1;
  if (out < 1) { x.globalAlpha = 1 - out; x.fillStyle = '#000'; x.fillRect(0, 0, W, H); x.globalAlpha = 1; }
}
