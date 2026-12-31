#!/usr/bin/env python3
"""Mill Town Season 2 trailer, "The Towns That Fought Back" (1920×1080, about a minute) → trailer/film.json, trailer/mix.wav,
trailer/index.html (the episode engine ../index.html + _trailer.js), trailer/assets. Run with the library Python.
Plan (Hershey plan, "Season 2 trailer"), as changed by the user: a real 1937 photo with 1937 stamped on it (no drawn street, no noise); one line each for Hershey, Studebaker and Pullman;
the later towns' years stamped one after another, ending on 1877; the Season 2 title card; SUNDAY 31 JANUARY.
Sound: the Season 2 chord (D minor, low strings) building under a timpani pulse; a low thump with every
stamp; the Mill Town whistle only under the title card (../title-s2/audio/s2_title.wav); nothing before the first stamp."""
import json, os, sys, shutil, glob
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
D = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.dirname(D)
LIB = os.environ.get('LIB') or 'C:/Users/HP/lemo-opuscar'; sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, hp, bp, noise, env_exp, thump, norm
L = {l['id']: l for l in json.load(open(f'{D}/lines.json', encoding='utf-8'))}
WD = json.load(open(f'{D}/words.json'))
TAG = {'c_arena37': 'OPENING NIGHT AT THE HERSHEY ARENA · 1937 (PUBLIC DOMAIN)', 'c_hspc': 'HERSHEY, "HOME OF THE HERSHEY CHOCOLATE CO." · POSTCARD, c. 1910 (PUBLIC DOMAIN)',
       'c_stude64': 'THE LAST SOUTH BEND-BUILT STUDEBAKER, 1964 LARK DAYTONA · PHOTO: ARTISTMAC (CC BY-SA 2.0)',
       'c_pull94b': 'TROOPS GUARD A TRAIN DURING THE PULLMAN STRIKE · 1894 · LIBRARY OF CONGRESS (PUBLIC DOMAIN)',
       'c_home92': 'THE PINKERTON BARGES BURNING, HOMESTEAD · JULY 1892 · B. L. H. DABBS (PUBLIC DOMAIN)',
       'c_pat13': 'STRIKE LEADERS IN PATERSON, NEW JERSEY · 1913 (PUBLIC DOMAIN)', 'c_lud14': 'THE LUDLOW TENT COLONY BEFORE THE FIRE · 1914 (PUBLIC DOMAIN)',
       'c_flint2': 'THE FLINT SIT-DOWN STRIKE · 1936–37 · SHELDON DICK, FSA (PUBLIC DOMAIN)', 'c_rail1877': 'BLOCKADE OF ENGINES, MARTINSBURG · HARPER\'S WEEKLY, 11 AUG 1877 (PUBLIC DOMAIN)'}
VT, voice, subs = {}, [], []
def say(lid, t):
    d = WD[lid]['d']; VT[lid] = round(t, 3); voice.append(dict(id=lid, t=round(t, 3), d=d)); ws = WD[lid]['words']; i = 0
    for k, c in enumerate(L[lid]['subs']):
        a = t + (ws[min(i, len(ws) - 1)][1] if k else 0); i += len(c.split()); b = t + (ws[min(i, len(ws)) - 1][2] + .25 if k < len(L[lid]['subs']) - 1 else d)
        subs.append(dict(t0=round(a, 3), t1=round(b, 3), text=c))
    return t + d
def W_(lid, w):
    for a, s, e in WD[lid]['words']:
        if a.lower().strip('.,').startswith(w.lower()): return round(VT[lid] + s, 3)
    raise SystemExit(f'{w} not in {lid}')
sc = []
def add_s(d, t0): d = dict(d); d['t0'] = round(t0, 3); sc.append(d)
add_s(dict(type='syear', img='c_arena37', y=1937, at=.8, size=240, grade='b', dim=.35, place='HERSHEY, PENNSYLVANIA', tag=TAG['c_arena37']), 0.0)   # opens on a real photo (user)
t = 4.4; add_s(dict(type='syear', img='c_hspc', y='', grade='b', dim=.15, fx=.5, tag=TAG['c_hspc']), t)
e = say('v01', 6.2); add_s(dict(type='crowd', gatherAt=dict(T=W_('v01', 'until') - 1.6), stormAt=dict(T=W_('v01', 'clubs') + .1)), W_('v01', 'until') - .15)
t = e + 2.4
add_s(dict(type='syear', img='c_stude64', y=1963, place='SOUTH BEND, INDIANA · STUDEBAKER', grade='m', fx=.55, dim=.3, flash=1, size=170, tag=TAG['c_stude64']), t)
e = say('v02', t + .9); t = e + 1.2
add_s(dict(type='syear', img='c_pull94b', y=1894, place='PULLMAN, ILLINOIS', grade='b', fy=.5, dim=.3, flash=1, size=170, tag=TAG['c_pull94b']), t)
e = say('v03', t + .9); t = e + 1.0
e = say('v04', t + .3)
for k, (img, y) in enumerate([('c_home92', 1892), ('c_pat13', 1913), ('c_lud14', 1914), ('c_flint2', 1936)]):
    add_s(dict(type='syear', img=img, y=y, grade='b', dim=.4, flash=1, at=.08, size=200, tag=TAG[img]), t + k * 1.15)
t = t + 4 * 1.15
add_s(dict(type='syear', img='c_rail1877', y=1877, grade='a', dim=.4, flash=1, at=.12, size=230, sub='THE GREAT RAILROAD STRIKE', tag=TAG['c_rail1877']), t)
t = max(t + 1.0, e + .2); e = say('v05', t); t = e + 1.2
add_s(dict(type='s2t', year=1877), t); title_t = t; t += 4.0   # the logo card, cut to 4 s (user, 31 Dec 2026)
add_s(dict(type='date'), t); e = say('v06', t + .9); DUR = round(e + 3.0, 3)
for a, b in zip(sc, sc[1:] + [None]): a['t1'] = b['t0'] if b else DUR
for s, n in zip(subs, subs[1:]): s['t1'] = min(s['t1'], n['t0'] - .02)
json.dump(dict(dur=DUR, scenes=sc, subs=subs, voice=voice, credits=[], lineT=VT), open(f'{D}/film.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('trailer', DUR, 's · title card at', round(title_t, 2))
# page: the episode engine + the trailer scenes; Lora for the title card; wait for the logo before READY
page = open(f'{R0}/index.html', encoding='utf-8').read()
page = page.replace("<title>Milton Hershey Built His Workers a Perfect Town. Then They Went on Strike</title>", "<title>Mill Town Season 2: The Towns That Fought Back (trailer)</title>")
page = page.replace("</style>", "@font-face{font-family:LoraI;src:url(fonts/Lora-Italic.ttf) format('truetype');font-style:italic;font-weight:400}\n</style>", 1)
a = "\nconst SCN = {"; assert a in page; page = page.replace(a, "\n" + open(f'{D}/_trailer.js', encoding='utf-8').read() + a, 1)
page = page.replace("yearcard: sYear, send: sSeasonEnd };", "yearcard: sYear, send: sSeasonEnd, syear: sStampYear, s2t: sS2T, date: sDate };")
page = page.replace("await Promise.all(L); await LOGOP;", "await Promise.all(L); await LOGOP; await LOGOP2; await document.fonts.load('italic 400 64px LoraI');")
assert 'syear: sStampYear' in page and 'await LOGOP2' in page
open(f'{D}/index.html', 'w', encoding='utf-8', newline='\n').write(page)
os.makedirs(f'{D}/assets', exist_ok=True); os.makedirs(f'{D}/fonts', exist_ok=True); os.makedirs(f'{D}/brand', exist_ok=True); os.makedirs(f'{D}/tools', exist_ok=True)
from PIL import Image
names = {v for s_ in sc for v in s_.values() if isinstance(v, str) and v.startswith('c_')}
for n in names:
    src = f'{R0}/assets/{n}.jpg'
    if not os.path.exists(src):
        im = Image.open(glob.glob(f'{R0}/raw/{n}.*')[0]).convert('RGB'); im.thumbnail((2400, 2400)); im.save(f'{D}/assets/{n}.jpg', quality=88)
    else: shutil.copy(src, f'{D}/assets/{n}.jpg')
for f in glob.glob(f'{R0}/fonts/*'): shutil.copy(f, f'{D}/fonts/')
shutil.copy(f'{R0}/title/fonts/Lora-Italic.ttf', f'{D}/fonts/'); shutil.copy(f'{R0}/title/brand/MillTown_logo_stacked_for_dark.png', f'{D}/brand/')
for f in ('render_range.mjs', 'stills.mjs'): shutil.copy(f'{R0}/tools/{f}', f'{D}/tools/')
json.dump({os.path.basename(f)[:-4]: list(Image.open(f).size) for f in glob.glob(f'{D}/assets/*.jpg')}, open(f'{D}/assets/sizes.json', 'w')); json.dump({}, open(f'{D}/assets/clips.json', 'w'))

# ── sound ──
N = int(DUR * SR); S.seed(21); np.random.seed(21); BEAT = 60 / 72; BAR = 4 * BEAT
ev = []
def E(t, inst, p, d, v=.6, pan=0, g=.3, **k): ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v, pan=pan, gain=g, **k))
CH = {'Dm': ('D2', 'A2', 'F3'), 'Bb': ('Bb1', 'F2', 'D3'), 'Gm': ('G1', 'D2', 'Bb2'), 'A': ('A1', 'E2', 'C#3'), 'F': ('F1', 'C2', 'A2')}
prog = ['Dm', 'Bb', 'Gm', 'A']; tb, i = 4.4, 0
while tb < title_t - .6:
    c = CH[prog[i % 4]]; lvl = min(1, .45 + .08 * i)
    E(tb, 'cellos', c[1], BAR + .3, .3 * lvl, -.2, .09, attack=.8); E(tb, 'contrabass', c[0] if c[0][-1] != '1' else c[0][:-1] + '2', BAR + .3, .3 * lvl, 0, .09, attack=.9)
    E(tb, 'violas', c[2], BAR + .3, .24 * lvl, .2, .05, attack=1.0)
    if i >= 2: [E(tb + k * BEAT, 'timpani', 'D2' if prog[i % 4] in ('Dm', 'Bb') else 'A1', .8, .22 * lvl, 0, .05) for k in (0, 2)]
    if i >= 4: E(tb, 'horn', c[2][:-1] + '3' if c[2][-1] == '2' else c[2], BAR, .3 * lvl, 0, .06, attack=.5)
    tb += BAR; i += 1
de = [s_ for s_ in sc if s_['type'] == 'date'][0]['t0']
for p in ('D2', 'A2', 'F3', 'D4'): E(de + .3, 'cellos' if p[-1] in '23' else 'violas', p, DUR - de, .3, 0, .08, attack=1.2)
mus = S.render(ev, dur=DUR, master=False)[:N]; mus = np.pad(mus, ((0, max(0, N - len(mus))), (0, 0)))[:N]; mus = S.room(mus, size=.7, mix=.26)[:N]
i0 = int((title_t - .5) * SR); ff = int(.5 * SR); mus[i0:i0 + ff] *= np.linspace(1, 0, ff)[:, None]; mus[i0 + ff:int((title_t + 4.0) * SR)] = 0
fx = np.zeros((N, 2), np.float32)
def murmur(d):
    n = int(d * SR); tt = np.arange(n) / SR; y = bp(noise(d), 250, 1800)[:n] * (.7 + .3 * np.sin(tt * .9) * np.sin(tt * .37 + 1))
    return (y * np.clip(tt / 1.5, 0, 1) * np.clip((d - tt) / 2.0, 0, 1)).astype(np.float32)
# (no crowd noise at the start: user, 2026-12-15)
for s_ in sc:
    if s_['type'] == 'syear' and s_.get('y'): add(fx, (thump(.5, 60) * .9).astype(np.float32), s_['t0'] + s_.get('at', .15), .12, 0)
T_, tsr = sf.read(os.path.join(R0, '../title-s2/audio/s2_title.wav')); T_ = soxr.resample(T_, tsr, SR) if tsr != SR else T_
T_ = np.roll(T_, -int(.5 * SR), axis=0)[:int(4.0 * SR)].copy(); _f = int(.6 * SR); T_[-_f:] *= np.linspace(1, 0, _f)[:, None]   # whistle from 0.1 s, 4 s, faded
voc = np.zeros((N, 2), np.float32); vm = np.zeros(N, bool)
for v in voice:
    y, sr = sf.read(f'{D}/vo/{v["id"]}.wav'); y = y if y.ndim == 1 else y.mean(1); y = soxr.resample(y, sr, SR)
    fr = y[:len(y) // 480 * 480].reshape(-1, 480); e_ = np.sqrt((fr ** 2).mean(1)); vo = e_ > np.percentile(e_, 60) * .35; y = y / (np.sqrt((fr[vo] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); vm[int(v['t'] * SR):int((v['t'] + len(y) / SR) * SR)] = True
g = uniform_filter1d(np.where(vm, .4, 1.0), int(.5 * SR)); mus *= g[:, None]
out = mus * 14.0 + fx * .7 + voc
rv = np.sqrt(np.mean(voc[vm] ** 2)); tl = T_[:max(0, N - int(title_t * SR))].astype(np.float32); on = tl[np.abs(tl).mean(1) > 1e-3]
a = int(title_t * SR); out[a:a + len(tl)] += tl * (rv * 10 ** (-1.5 / 20) / (np.sqrt(np.mean(on ** 2)) + 1e-9))
tail = int(1.0 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
out = np.clip(out / (np.abs(out).max() + 1e-9) * .9, -1, 1)
sf.write(f'{D}/mix.wav', out.astype(np.float32), SR); print('mix written')
