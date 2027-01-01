#!/usr/bin/env python3
"""Score, foley and narration for Mill Town S2 E1, "Milton Hershey Built His Workers a Perfect Town. Then They Went on Strike" → out/mix.wav.
Timing from ../film.json and cues.json.

THE SCORE (original, written in code; D major / B minor, 66 BPM): ONE score on ONE continuous bar grid (user rule: one continuous
  soundtrack, never two at once, no switching). Every bar's chord comes from one global timeline; each chapter has its own colour,
  and when a chapter changes the old colour fades out over two bars while the new one fades in on the same chords.
  The music box was removed at the user's request (2026-12-15); the motif lives only in the piano, flute, clarinet, horn and violins. Cold open: it plays sweetly, then slowly goes out of tune (the pins bend flat) as the clubs come
  down Chocolate Avenue. Act 1 (the man): warm piano and strings, the music box on chapter downbeats (alone: the rest of the score drops out under it),
  harp in the perfect town. Act 2 (the fight): B minor, the music box sour (detuned), a low cello pulse; on 7 April the score thins
  to a low drone. Act 3 (what's left): the motif comes back whole but slower, on piano, then the music box again; the close turns to
  the Season 2 chord (D minor, low strings) under the season line.
  The title card (user, 1 Jan 2027): the cold-open score fades out over 0.6 s into the 4-s Season 2 title card ("This is Mill Town." and the
  Mill Town whistle under it, nothing else), and picks up again on chapter 1's card, with no lead-in. Earlier:
  the score picks up on the first chapter card. No narration over the card.
Foley (the series' fixed set): a low thump as each chocolate tablet lands, soft shutter on photos, paper for quote and headline
  cards, low thumps for red stamps, quiet room tone; the factory's machines winding
  down once when the sit-down starts. Nothing before the first word."""
import json, os, sys
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.environ.get('LIB') or 'C:/Users/HP/lemo-opuscar'; sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio import pluck as P
from core.audio.sfx import SR, add, bp, hp, lp, noise, env_exp, t_, thump, norm, limit, brown
F = json.load(open(os.path.join(D, 'film.json'), encoding='utf-8')); DUR = F['dur']; SC = F['scenes']; VO = {v['id']: v for v in F['voice']}
CU = json.load(open(os.path.join(D, 'audio/cues.json'))); LT = F['lineT']
N = int(DUR * SR); S.seed(11); np.random.seed(11)
BPM = 66; BEAT = 60 / BPM; BAR = 4 * BEAT
def oc(n, k): return n[:-1] + str(int(n[-1]) + k)
CH = {'D': ('D2', ['A3', 'D4', 'F#4']), 'Bm': ('B1', ['B3', 'D4', 'F#4']), 'G': ('G1', ['B3', 'D4', 'G4']), 'A': ('A1', ['A3', 'C#4', 'E4']),
      'Em': ('E2', ['B3', 'E4', 'G4']), 'F#m': ('F#1', ['A3', 'C#4', 'F#4']), 'Dm': ('D2', ['A3', 'D4', 'F4']), 'Bb': ('Bb1', ['F3', 'Bb3', 'D4']),
      'Gm': ('G1', ['G3', 'Bb3', 'D4'])}
PROG = {'maj': ['D', 'Bm', 'G', 'A'], 'maj2': ['D', 'G', 'Bm', 'A'], 'min': ['Bm', 'G', 'Em', 'F#m'], 'drone': ['Bm', 'Bm', 'G', 'Bm'],
        'turn': ['Bm', 'G', 'D', 'A'], 's2': ['Dm', 'Bb', 'Dm', 'A']}
MOTIF = [(0, 'A4', 1), (1, 'D5', 1), (2, 'F#5', 1), (3, 'E5', 1), (4, 'D5', 2), (6, 'B4', 1), (7, 'A4', 1),
         (8, 'G4', 1), (9, 'B4', 1), (10, 'A4', 2), (12, 'F#4', 1), (13, 'E4', 1), (14, 'D4', 2)]   # 4 bars, over D Bm G A
title = next(s for s in SC if s['type'] == 's2title')   # the channel title card: the score is out under it
endcard = next(s for s in SC if s['type'] in ('end', 'send'))
cards = [s for s in SC if s['type'] == 'tablet']
CHAPS = [c['chapter'] for c in CU['scenes'] if c['type'] == 'tablet']
G0 = VO['h01']['t'] - BEAT
def bar_at(t): return int(np.floor((t - G0) / BAR + 1e-6))
def bt(i): return G0 + i * BAR
snap = lambda t: bar_at(t + BAR * .5)
spans = [('hook', 0, bar_at(title['t0']) + 1)]
for i, s in enumerate(cards): spans.append((CHAPS[i], snap(s['t0']), snap(cards[i + 1]['t0']) if i + 1 < len(cards) else snap(LT['s01'] - .5)))
spans.append(('close', snap(LT['s01'] - .5), bar_at(DUR) + 1))
COL = {'hook': 'maj', 'y1876': 'maj', 'y1893': 'maj2', 'y1903': 'maj', 'y1909': 'maj2', 'y1918': 'maj', 'y1930': 'min',
       'y1937a': 'min', 'y1937b': 'drone', 'y1939': 'turn', 'y2002': 'min', 'y2012': 'turn', 'today': 'maj', 'close': 's2'}
def chord(i):
    for n, b0, b1 in spans:
        if b0 <= i < b1:
            if n == 'hook' and bt(i) >= LT['h04'] - BAR * .5: return PROG['min'][(i - b0) % 4]
            return PROG[COL[n]][(i - b0) % 4]
    return 'D'
ev, mb = [], []
def E(t, inst, p, d, v=.6, pan=0, g=.3, fade=1.0, **k):
    if fade > .01: ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v * (.55 + .45 * fade), pan=pan, gain=g * fade, **k))
def low(bb): return oc(bb, 1) if bb[-1] == '1' else bb
def clamp01(v): return max(0.0, min(1.0, v))
XF = 2
def fader(i, b0, b1, first, last):
    fi = 1.0 if first else clamp01((i - (b0 - XF) + .5) / (2 * XF)); fo = 1.0 if last else clamp01(((b1 + XF) - i - .5) / (2 * XF)); return min(fi, fo)
def musicbox(t0, sour=0.0, span=1.0, v=.55, g=1.0, minor=False, sour_grow=0.0, tr=0):
    """the motif on the music box; sour = semitones flat on the long notes (pins bending), sour_grow = extra flatness by the end"""
    for k, (b, p, n) in enumerate(MOTIF):
        pp = p
        if minor: pp = {'F#5': 'F5', 'F#4': 'F4', 'B4': 'Bb4', 'E5': 'E5'}.get(p, p)
        if tr: pp = oc(pp, tr)
        s_ = sour + sour_grow * k / len(MOTIF)
        mb.append((t0 + b * BEAT * span, pp, n * BEAT * span * 1.6, v, g, -s_ * (1 if n >= 2 else .5)))
for k, (name, b0, b1) in enumerate(spans):
    first, last = k == 0, k == len(spans) - 1
    lo, hi = (b0 if first else b0 - XF), (b1 if last else b1 + XF)
    after_title = k > 0 and spans[k - 1][0] == 'hook'
    if name == 'hook': hi = bar_at(title['t0'] - .4) + 1
    if after_title: lo = b0   # after the title card the score starts on chapter 1's card, no lead-in
    for i in range(lo, hi):
        t = bt(i)
        if after_title and t < title['t1'] + .05:   # chapter 1's first bar lands on the card itself
            if bt(i + 1) <= title['t1'] + .5: continue
            t = title['t1'] + .05
        if t < VO['h01']['t'] - .1 or t > DUR - 2 or title['t0'] - .4 < t < title['t1']: continue
        f = fader(i, b0, b1, first or after_title, last)
        if name == 'hook' and t + BAR > title['t0']: f *= clamp01((title['t0'] - .3 - t) / BAR)
        c = chord(i); bb, cc = CH[c]
        if name == 'hook':
            minor_ = c in PROG['min']
            E(t, 'violas', cc[1], BAR + .3, .16, .15, .04, f, attack=1.4)
            if minor_ or bt(i) >= LT['h04'] - BAR: E(t, 'cellos', low(bb), BAR + .3, .24, -.2, .08, f, attack=1.0)
            else: E(t, 'piano', low(bb)[:-1] + '2', BAR * 1.1, .2, 0, .07, f)
        elif name in ('y1876', 'y1903', 'y1918', 'today'):   # warm piano arpeggio, strings
            q = .85 if name == 'today' else 1.0
            for j, p in enumerate([low(bb)[:-1] + '2', cc[0], cc[1], cc[2], cc[1], cc[0]]): E(t + j * BEAT * 2 / 3, 'piano', p, BEAT * 1.4, .19, .1, .05 * q, f)
            E(t, 'cellos', low(bb), BAR + .3, .23, -.2, .065 * q, f, attack=1.0); E(t, 'violins', cc[2], BAR + .3, .15, .25, .03 * q, f, attack=1.4)
        elif name in ('y1893', 'y1909'):   # brighter: harp (and glockenspiel at the fair)
            for j, p in enumerate([low(bb)[:-1] + '3'] + cc): E(t + j * BEAT * .5, 'harp', p, BEAT * 2.5, .25, .2, .075, f)
            E(t, 'violas', cc[1], BAR + .3, .2, -.2, .05, f, attack=1.0); E(t, 'cellos', low(bb), BAR + .3, .2, -.25, .055, f, attack=1.0)
        elif name in ('y1930', 'y2002'):   # minor, a slow piano and cellos
            E(t, 'cellos', low(bb), BAR + .3, .25, -.2, .08, f, attack=.9)
            if i % 2 == 0: E(t + 2 * BEAT, 'piano', cc[1], BEAT * 2, .18, .15, .06, f)
            E(t + BEAT, 'piano', cc[2], BEAT * 1.5, .15, .1, .04, f)
            if name == 'y2002': [E(t + j * BEAT, 'contrabass_pizz', low(bb), BEAT * .6, .3, 0, .06, f) for j in range(4)]
        elif name == 'y1937a':   # the fight: a low cello pulse under minor chords
            for j in range(4): E(t + j * BEAT, 'cellos', low(bb), BEAT * .7, .26, -.15, .06, f, attack=.08)
            E(t, 'violas', cc[0], BAR + .3, .18, .15, .045, f, attack=1.2)
        elif name == 'y1937b':   # the milk and 7 April: thins to a low drone
            E(t, 'contrabass', 'B1', BAR + .3, .28, 0, .11, f, attack=1.4); E(t, 'cellos', 'F#2', BAR + .3, .22, -.2, .08, f, attack=1.4)
            if i % 2 == 0 and t < LT['k08']: E(t + BEAT, 'piano', cc[2], BEAT * 3, .18, .15, .06, f)
        elif name in ('y1939', 'y2012'):   # minor turning to major
            E(t, 'cellos', low(bb), BAR + .3, .23, -.2, .07, f, attack=1.0); E(t, 'violas', cc[1], BAR + .3, .18, .2, .045, f, attack=1.2)
            E(t + 2 * BEAT, 'piano', cc[2], BEAT * 2, .17, .15, .05, f)
        elif name == 'close':   # the Season 2 chord: low strings, D minor
            E(t, 'cellos', low(bb), BAR + .3, .26, -.2, .085, f, attack=1.4); E(t, 'contrabass', low(bb), BAR + .3, .24, 0, .07, f, attack=1.6)
            E(t, 'violas', cc[1], BAR + .3, .18, .2, .045, f, attack=1.6)
    # the motif, on chapter downbeats (cards carry their first line; the box plays under it softly)
    if name == 'hook':
        musicbox(LT['h01'] + .2, v=.5); musicbox(bt(bar_at(LT['h01']) + 5), v=.48, sour=.05, sour_grow=.55)
    elif name in ('y1876', 'y1903', 'y1909'): musicbox(bt(b0), v=.42)
    elif name == 'y1893': musicbox(bt(b0), v=.42, tr=0); [E(bt(b0 + 4) + b * BEAT, 'flute', p, n * BEAT * .95, .36, .1, .1) for b, p, n in MOTIF]
    elif name == 'y1918': [E(bt(b0 + 1) + b * BEAT, 'clarinet', oc(p, -1), n * BEAT * .95, .36, -.1, .11) for b, p, n in MOTIF]
    elif name == 'y1930': musicbox(bt(b0), v=.38, minor=True)
    elif name == 'y1937a': musicbox(bt(b0), v=.4, minor=True, sour=.3)
    elif name == 'y1937b': musicbox(bt(b0 + 1), v=.34, minor=True, sour=.45, sour_grow=.3)
    elif name == 'y1939': [E(bt(b0 + 2) + b * BEAT * 1.2, 'horn', oc(p, -1), n * BEAT * 1.15, .32, 0, .09) for b, p, n in MOTIF]
    elif name == 'y2002':
        nfs = bar_at(LT['n13']) + 1   # the motif comes back, whole, as the sale is turned down
        [E(bt(nfs) + b * BEAT * 1.3, 'piano', p, n * BEAT * 1.25, .34, 0, .11) for b, p, n in MOTIF]
    elif name == 'today': musicbox(bt(b0), v=.4, span=1.35); [E(bt(b0 + 6) + b * BEAT * 1.35, 'violins', p, n * BEAT * 1.3, .24, .2, .06, attack=.4) for b, p, n in MOTIF]
    elif name == 'close':
        te = bar_at(endcard['t0']) + 1; musicbox(bt(te), v=.4, span=1.4)
        for p in ('D2', 'A3', 'D4', 'F#4'): E(bt(te + 6), 'piano', p, 8, .26, .1, .09)
ev = [e for e in ev if e['t'] < DUR - 1 and e['gain'] > 0]
mus = S.render(ev, dur=DUR, master=False)[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
# the music box notes (modal synth), each bent flat by its 'sour' amount over its length
box = np.zeros((N, 2), np.float32); bspan = []
mb = []   # user, 2026-12-15: remove the music box ("bell") entirely; only the score underneath plays
for t0, p, d, v, g, sour in mb:
    if t0 >= DUR - 1: continue
    y = P.pluck('music_box', p, None, v, bend=[(0, 0), (d, sour)] if sour else None) if sour else P.pluck('music_box', p, None, v)
    add(box, (y * .55 * g).astype(np.float32), t0, 1.0, .12); bspan.append((t0, t0 + min(len(y) / SR, 2.5)))
# user rule (2026-12-15): the music box never plays over other music. While it plays, the rest of the score drops out completely
# (0.6-s ramps), then comes back; phrases closer than 2 s count as one.
bspan.sort(); merged = []
for a, b in bspan:
    if merged and a - merged[-1][1] < 2.0: merged[-1][1] = max(merged[-1][1], b)
    else: merged.append([a, b])
gate = np.ones(N, np.float32)
for a, b in merged: gate[max(0, int((a - .7) * SR)):min(N, int((b + .2) * SR))] = 0
gate = uniform_filter1d(gate, int(.6 * SR)); gate[gate < .02] = 0
mus = mus * gate[:, None] + box
print('music box phrases (score silent under them):', [(round(a, 1), round(b, 1)) for a, b in merged])
mus = S.room(mus, size=.65, mix=.24)
_e = np.sqrt(uniform_filter1d((mus ** 2).mean(1), int(2.0 * SR)) + 1e-12); _on = _e > np.percentile(_e, 20) * 1.5
_g = np.where(_on, np.clip(np.median(_e[_on]) / _e, 10 ** (-4 / 20), 10 ** (4 / 20)), 1.0); mus *= uniform_filter1d(_g, int(1.5 * SR))[:, None]
# ── foley ──
fx = np.zeros((N, 2), np.float32)
def shutter(v=1.0):
    d = .09; a_ = hp(noise(d), 2000) * env_exp(d, .006); b_ = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a_)]; return norm(a_ + b_ * .8) * v
def paper(v=1.0): d = .25; return bp(noise(d), 1200, 6000) * env_exp(d, .05) * (1 - np.exp(-t_(d) / .01)) * v
def tablet_land(v=1.0):   # a low, soft thump (the tablet on the card) with a little dry snap
    y = thump(.55, 62) * .9; s = hp(noise(.03), 1800) * env_exp(.03, .004) * .18; y[:len(s)] += s; return (y * v).astype(np.float32)
def winddown(d=2.4):   # machines slowing to a stop: a low hum and a rattle falling in pitch and level
    n = int(d * SR); tt = np.arange(n) / SR; f0 = 55 * (1 - .7 * tt / d); ph = 2 * np.pi * np.cumsum(f0) / SR
    y = (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * (1 - tt / d) ** 1.5
    r = lp(noise(d), 900)[:n] * (1 - tt / d) ** 2 * .6 * (np.sin(ph * 4) > .6); return (y + r).astype(np.float32) * .5
def murmur(d):   # a distant crowd: band-limited noise with slow swells
    n = int(d * SR); tt = np.arange(n) / SR; y = bp(noise(d), 250, 1800)[:n] * (.7 + .3 * np.sin(tt * .9) * np.sin(tt * .37 + 1))
    return (y * np.clip(tt / 2.5, 0, 1) * np.clip((d - tt) / 2.5, 0, 1)).astype(np.float32)
for c in CU['cues']:
    if c['k'] == 'card': add(fx, tablet_land(.55), c['t'], .1, 0)
    elif c['k'] == 'shutter': add(fx, shutter(.5), c['t'], .1, -.2)
    elif c['k'] == 'paper': add(fx, paper(.7), c['t'] + .15, .16, .2)
    elif c['k'] == 'stamp': add(fx, thump(.25, 140), c['t'], .05, .2)
    elif c['k'] == 'machstop': y = winddown(); add(fx, y, c['t'] - .2, .05, -.1); add(fx, y, c['t'] - .19, .05, .1)
# (the crowd murmur under 6–7 April was removed at the user's request: it sounded like rain / white noise)
room = np.repeat(lp(brown(DUR), 400)[:N, None] * .007, 2, axis=1).astype(np.float32)
r0 = int((VO['h01']['t'] + .5) * SR); room[:r0] = 0; room[r0:r0 + 2 * SR] *= np.linspace(0, 1, 2 * SR)[:, None]
ti0, ti1 = int(title['t0'] * SR), int(title['t1'] * SR); room[ti0:ti1] = 0
fx += room
# the Season 2 title card's own sound (../title-s2/audio/s2_title.wav), levelled to about −16 LUFS
T_, tsr = sf.read(os.path.join(D, '../title-s2/audio/s2_title.wav')); T_ = soxr.resample(T_, tsr, SR) if tsr != SR else T_
T_ = (T_ if T_.ndim == 2 else np.repeat(T_[:, None], 2, 1)).astype(np.float32)
T_ = np.roll(T_, -int(.5 * SR), axis=0)[:ti1 - ti0].copy(); _f = int(.6 * SR); T_[-_f:] *= np.linspace(1, 0, _f)[:, None]   # whistle from 0.1 s, as long as the card, faded
# ── narration: every line levelled to the same loudness ──
voc = np.zeros((N, 2), np.float32); spans_v = []
for k, v in VO.items():
    y, sr = sf.read(os.path.join(D, f'audio/vo/{k}.wav')); y = y if y.ndim == 1 else y.mean(1)
    y = soxr.resample(y, sr, SR); fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); vo = e > np.percentile(e, 60) * .35
    y = y / (np.sqrt((fr[vo] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); spans_v.append((v['t'], v['t'] + len(y) / SR))
g = np.ones(N)
for a, b in spans_v: g[int(a * SR):int(b * SR)] = np.minimum(g[int(a * SR):int(b * SR)], .36)
g = uniform_filter1d(g, int(.5 * SR)); mus *= g[:, None]
i0 = int((title['t0'] - .6) * SR); ff = int(.6 * SR)   # the score fades out into the title card and is silent under it
mus[i0:i0 + ff] *= np.linspace(1, 0, ff)[:, None]; mus[i0 + ff:ti1] = 0
out = mus * 22.0 + fx * .7 + voc   # +4 dB: the score alone, without the music box, at the series level under the voice
vm = np.zeros(N, bool)
for a, b in spans_v: vm[int(a * SR):int(b * SR)] = True
def rms(a): return np.sqrt(np.mean(a ** 2)) + 1e-12
def rms_(a): return np.sqrt(np.mean(a ** 2)) + 1e-12
tl = T_[:max(0, min(len(T_), N - ti0))]; on_ = tl[np.abs(tl).mean(1) > 1e-3]; out[ti0:ti0 + len(tl)] += tl * (rms_(voc[vm]) * 10 ** (-7 / 20) / rms_(on_))   # whistle 7 dB under the voice
first = int((VO['h01']['t'] - .06) * SR); out[:first] = 0
tail = int(3.0 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
def tp_limit(x, ceil):
    from scipy.signal import resample_poly
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    up = resample_poly(x, 4, 1); n = int(.004 * SR * 4)
    gg = np.minimum(1, ceil / np.maximum(maximum_filter1d(np.abs(up), 2 * n + 1), 1e-9)); gg = uniform_filter1d(minimum_filter1d(gg, 2 * n + 1), n)
    return resample_poly(up * gg, 1, 4)[:len(x)]
def tp_chunks(y, ceil, blk=60 * SR, ov=SR):   # the true-peak limiter in 60-s blocks (memory), 1 s of overlap each side
    res = np.zeros_like(y)
    for a0 in range(0, len(y), blk):
        lo, hi = max(0, a0 - ov), min(len(y), a0 + blk + ov); z = tp_limit(y[lo:hi].astype(np.float64), ceil).astype(np.float32)
        res[a0:min(len(y), a0 + blk)] = z[a0 - lo:a0 - lo + min(blk, len(y) - a0)]
    return res
out = out.astype(np.float32); np.save(os.path.join(D, 'out/premix.npy'), out)
out = np.stack([tp_chunks(limit(out[:, c], .5).astype(np.float32), .45) for c in range(2)], 1)
os.makedirs(os.path.join(D, 'out'), exist_ok=True); sf.write(os.path.join(D, 'out/mix.wav'), out.astype(np.float32), SR)
def db(a): return 20 * np.log10(rms(a))
print('mix', round(DUR, 1), 's | voice', round(db(voc[vm]), 1), 'bed under voice', round(db((mus * 22 + fx * .7)[vm]), 1), 'music alone', round(db((mus * 22)[~vm]), 1),
      '| music-box notes', len(mb), '| events', len(ev))
