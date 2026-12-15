#!/usr/bin/env python3
"""Short "He Had a Ticket for the Titanic" (1080×1920, ~45 s), after Mill Town S2 E1 (Hershey) → short/film.json, short/titanic.srt, short/mix.wav,
and short/index.html (_head.html + _scenes.js + the photo and end scenes + _tail.html). Run with the library Python.
Voice: short/vo (clean_vo.py); word times from short/words.json (tools/words.py, faster-whisper). Score: the episode's music-box motif,
soft strings; a low note when the ship sinks; the episode's chord under the end card. Foley: paper as the check appears, a stamp thump for
PAID and DISPUTED, soft shutters on photo cuts. Nothing before the first word but the first note."""
import json, os, sys
import numpy as np, soundfile as sf
D = os.path.dirname(os.path.abspath(__file__))
LIB = os.environ.get('LIB') or 'C:/Users/HP/lemo-opuscar'; sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio import pluck as P
from core.audio.sfx import SR, add, hp, bp, noise, env_exp, thump, norm, t_
L = {l['id']: l for l in json.load(open(f'{D}/lines.json', encoding='utf-8'))}
WD = json.load(open(f'{D}/words.json'))
T = {'c_mh1905': 'MILTON S. HERSHEY · 1905 (PUBLIC DOMAIN)', 'c_titanic': 'RMS TITANIC LEAVES SOUTHAMPTON\n10 APRIL 1912 (PUBLIC DOMAIN)',
     'c_mh1910': 'MILTON S. HERSHEY · 1910 (PUBLIC DOMAIN)', 'c_kiss1': 'A KISS-SHAPED STREETLIGHT, CHOCOLATE AVENUE\nHERSHEY · 2009 (PUBLIC DOMAIN)'}
GAP = {'t01': .45, 't02': .5, 't03': .7, 't04': .5, 't05': .7, 't06': .6}
IDS = ['t01', 't02', 't03', 't04', 't05', 't06', 't07']
voice, subs, t, VT = [], [], .3, {}
def W_(lid, w, n=1, end=False):   # start (or end) of the n-th word beginning with w, in film time
    c = 0
    for a, s, e in WD[lid]['words']:
        if a.lower().strip('.,?$').startswith(w.lower()):
            c += 1
            if c == n: return round(VT[lid] + (e if end else s), 3)
    raise SystemExit(f'{w} not in {lid}: {WD[lid]["got"]}')
for lid in IDS:
    d = WD[lid]['d']; VT[lid] = round(t, 3); voice.append(dict(id=lid, t=round(t, 3), d=round(d, 3)))
    ws = WD[lid]['words']; chunks = L[lid]['subs']; i = 0
    for k, c in enumerate(chunks):
        a = VT[lid] + (ws[min(i, len(ws) - 1)][1] if k else 0); i += len(c.split())
        b = VT[lid] + (ws[min(i, len(ws)) - 1][2] + .25 if k < len(chunks) - 1 else d)
        subs.append(dict(t0=round(a, 3), t1=round(b, 3), text=c))
    for s, n in zip(subs, subs[1:]): s['t1'] = min(s['t1'], n['t0'] - .02)
    t += d + GAP.get(lid, 0)
DUR = round(VT['t07'] + WD['t07']['d'] + 2.4, 3)
R = lambda v: dict(T=v)
scenes = [dict(type='check', t0=0, big='A TICKET FOR\nTHE TITANIC?', bigOut=VT['t01'] + 2.6, dateAt=R(W_('t01', 'December')), payAt=R(W_('t02', 'White')),
               cancelAt=R(W_('t03', 'deposit')), doubtAt=R(W_('t03', 'doubt')))]
scenes.append(dict(type='photo', t0=round(VT['t04'] - .15, 3), img='c_mh1910', place='MILTON S. HERSHEY', tag=T['c_mh1910'], fy=.25, z=[1.0, 1.08],
                   stampText='HOME EARLY', stampAt=R(W_('t04', 'home'))))
scenes.append(dict(type='cal', t0=round(VT['t05'] - .15, 3), img='c_titanic', grade='b', full=1, fx=.45, tag=T['c_titanic'],
                   marks=[dict(d=7, label='HOME', at=R(W_('t05', '7th'))), dict(d=10, label='SAILS', at=R(W_('t05', 'Titanic'))), dict(d=15, label='SINKS', red=1, at=R(W_('t05', 'sank')))]))
scenes.append(dict(type='photo', t0=round(VT['t06'] - .15, 3), img='c_mh1905', fy=.2, z=[1.0, 1.1], tag=T['c_mh1905'], stampText='33 MORE YEARS', stampAt=R(W_('t06', '33')),
                   split=dict(img='c_kiss1', at=R(W_('t06', 'gave') - .1), fx=.62, grade='m', full=1, z=[1.0, 1.12], place='CHOCOLATE AVENUE', tag=T['c_kiss1'])))
scenes.append(dict(type='end', t0=round(VT['t07'] - .2, 3), thumb='thumb_hershey', ep='MILTON HERSHEY\'S PERFECT TOWN'))
for a, b in zip(scenes, scenes[1:]): a['t1'] = b['t0']
scenes[-1]['t1'] = DUR
json.dump(dict(dur=DUR, scenes=scenes, subs=subs, voice=voice), open(f'{D}/film.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
def ts(v): m, s = divmod(v, 60); return f'00:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}'
open(f'{D}/titanic.srt', 'w', encoding='utf-8').write('\n'.join(f'{k + 1}\n{ts(s["t0"])} --> {ts(s["t1"])}\n{s["text"]}\n' for k, s in enumerate(subs)))
page = open(f'{D}/_head.html', encoding='utf-8').read().replace('<title>Mill Town — special Short</title>', '<title>He Had a Ticket for the Titanic — Mill Town Short</title>')
page += open(f'{D}/_scenes.js', encoding='utf-8').read() + open(f'{D}/_photo.js', encoding='utf-8').read() + open(f'{D}/_end.js', encoding='utf-8').read()
page += "const SCN = { check: sCheck, photo: sPhotoS, cal: sCal, end: sEndB };\n" + open(f'{D}/_tail.html', encoding='utf-8').read()
open(f'{D}/index.html', 'w', encoding='utf-8', newline='\n').write(page)
print('short', DUR, 's · end card', scenes[-1]['t0'])

# ── sound ──
N = int(DUR * SR); S.seed(12); np.random.seed(12); BEAT = 60 / 66; BAR = 4 * BEAT
CH = {'D': ('D2', ['A3', 'D4', 'F#4']), 'Bm': ('B1', ['B3', 'D4', 'F#4']), 'G': ('G1', ['B3', 'D4', 'G4']), 'A': ('A1', ['A3', 'C#4', 'E4'])}
MOTIF = [(0, 'A4', 1), (1, 'D5', 1), (2, 'F#5', 1), (3, 'E5', 1), (4, 'D5', 2), (6, 'B4', 1), (7, 'A4', 1), (8, 'G4', 1), (9, 'B4', 1), (10, 'A4', 2), (12, 'F#4', 1), (13, 'E4', 1), (14, 'D4', 2)]
ev, mb = [], []
def E(t, inst, p, d, v=.6, pan=0, g=.3, **k): ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v, pan=pan, gain=g, **k))
def b2(n): return n if n[-1] != '1' else n[:-1] + '2'
t0 = VT['t01'] - .05
for b_, p, n in MOTIF: mb.append((t0 + b_ * BEAT, p, .5, 0))
tb, i = t0 + BAR * 2, 0; sink = W_('t05', 'sank')
while tb < scenes[-1]['t0'] - .5:
    ch = ['D', 'Bm', 'G', 'A'][i % 4] if not (sink - BAR < tb < sink + BAR * 1.5) else 'Bm'; bb, cc = CH[ch]
    E(tb, 'cellos', b2(bb), BAR + .3, .22, -.15, .07, attack=1.0); E(tb, 'violas', cc[1], BAR + .3, .18, .15, .04, attack=1.2)
    tb += BAR; i += 1
E(sink, 'contrabass', 'B1', 5, .34, 0, .12, attack=.3); E(sink, 'timpani', 'B1' if False else 'F#2', 2.5, .3, 0, .06)
for b_, p, n in MOTIF: mb.append((VT['t06'] + .4 + b_ * BEAT * 1.25, p, .45, 0))
te = scenes[-1]['t0']
for p in ('D2', 'A3', 'D4', 'F#4'): E(te, 'piano' if p != 'D2' else 'contrabass', p, DUR - te + .5, .26, 0, .1)
mus = S.render(ev, dur=DUR, master=False)[:N]; mus = np.pad(mus, ((0, max(0, N - len(mus))), (0, 0)))[:N]
for a, p, v, sour in mb:
    if a < DUR - 1: y = P.pluck('music_box', p, None, v); add(mus, (y * .55).astype(np.float32), a, 1.0, .1)
mus = S.room(mus, size=.6, mix=.24)[:N]
fx = np.zeros((N, 2), np.float32)
def shutter(v=1.0):
    d = .09; a = hp(noise(d), 2000) * env_exp(d, .006); b = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a)]; return norm(a + b * .8) * v
def paper(v=1.0): d = .3; return (bp(noise(d), 1200, 6000) * env_exp(d, .06) * (1 - np.exp(-t_(d) / .01)) * v).astype(np.float32)
add(fx, paper(.6), .2, .2, .1)
for s in scenes:
    if s['type'] == 'check': [add(fx, thump(.25, 140), s[k]['T'], .06, .2) for k in ('cancelAt', 'doubtAt')]
    if s['type'] in ('photo', 'cal'): add(fx, shutter(.5), s['t0'], .1, -.2)
    if s.get('stampAt'): add(fx, thump(.25, 140), s['stampAt']['T'], .05, .2)
    if s.get('split'): add(fx, shutter(.5), s['split']['at']['T'], .1, -.2)
import soxr
voc = np.zeros((N, 2), np.float32); vm = np.zeros(N, bool)
for v in voice:
    y, sr = sf.read(f'{D}/vo/{v["id"]}.wav'); y = y if y.ndim == 1 else y.mean(1); y = soxr.resample(y, sr, SR)
    fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); vo = e > np.percentile(e, 60) * .35; y = y / (np.sqrt((fr[vo] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); vm[int(v['t'] * SR):int((v['t'] + len(y) / SR) * SR)] = True
from scipy.ndimage import uniform_filter1d
g = np.where(vm, .36, 1.0); g = uniform_filter1d(g, int(.5 * SR)); mus *= g[:, None]
out = mus * 14.0 + fx * .7 + voc
out[:int((VT['t01'] - .06) * SR)] = 0; tail = int(1.2 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
out = np.clip(out / (np.abs(out).max() + 1e-9) * .9, -1, 1)
sf.write(f'{D}/mix.wav', out.astype(np.float32), SR); print('mix written')
