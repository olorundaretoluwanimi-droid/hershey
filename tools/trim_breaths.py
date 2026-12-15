#!/usr/bin/env python3
"""trim_breaths.py <dir>: remove end-of-sentence breaths and cut-off starts (user, 2026-12-15), after clean_vo.py.
Uses <dir>/words.json (faster-whisper word times on <dir>/vo). For every line:
  · before the first word: silence (keeps 0.2 s before the first frame of real speech);
  · between words more than 0.25 s apart (a sentence or clause break): from where the previous word really ends + 0.1 s (80 ms of silence, or of
    unvoiced breath; a voiced ending such as the n of 'eighteen' is kept) to 0.2 s before the next real speech (found in the audio, not only from whisper's times), everything is silenced (breaths, half-started words);
  · after the last word: the line ends where the last word really ends, plus 140 ms with an 80-ms fade; anything after is cut, unless more than 0.35 s of speech follows (words whisper missed).
Fades of 15 ms at every silenced edge. The originals are kept in <dir>/vo_preTrim. Report → <dir>/trim.json."""
import sys, os, json, shutil, glob
import numpy as np, soundfile as sf
D = sys.argv[1]; V = os.path.join(D, 'vo'); B = os.path.join(D, 'vo_preTrim')
if not os.path.exists(B): shutil.copytree(V, B)
WD = json.load(open(os.path.join(D, 'words.json')))
FR = .01; rep = {}
def level(y, sr):   # per 10-ms frame: level (dB re the line's loud speech) and voicing (share of energy below 1 kHz)
    n = int(FR * sr); m = len(y) // n; f = y[:m * n].reshape(m, n); e = np.sqrt((f ** 2).mean(1) + 1e-12); db = 20 * np.log10(e)
    spec = np.abs(np.fft.rfft(f * np.hanning(n), axis=1)) ** 2; fr = np.fft.rfftfreq(n, 1 / sr)
    low = spec[:, (fr > 70) & (fr < 1000)].sum(1) / (spec[:, fr > 70].sum(1) + 1e-12)
    return db - np.percentile(db[db > db.max() - 40], 90), low
def true_end(L, t, lim):   # first moment at/after t where, for 80 ms, it is silence (< −50 dB) or breath (unvoiced and under −20 dB)
    db, low = L; i = int(t / FR); j = int(lim / FR)
    ok = (db < -50) | ((low < .45) & (db < -20))
    while i < min(j, len(db) - 12):
        if ok[i:i + 12].all(): return i * FR
        i += 1
    return None
def fade_zero(y, a, b, sr):   # silence [a, b) seconds with 15-ms fades
    a, b = max(0, int(a * sr)), min(len(y), int(b * sr)); f = int(.015 * sr)
    if b - a < 2 * f: return 0
    y[a:a + f] *= np.linspace(1, 0, f); y[a + f:b - f] = 0; y[b - f:b] *= np.linspace(0, 1, f); return (b - a) / sr
for k, w in WD.items():
    f = os.path.join(B, k + '.wav'); y, sr = sf.read(f); y = y.astype(np.float64); words = w['words']
    if not words: shutil.copy(f, os.path.join(V, k + '.wav')); continue
    db = level(y if y.ndim == 1 else y.mean(1), sr); cut = 0.0; mono = y if y.ndim == 1 else None
    dbv, low = db; speech = (dbv > -20) | ((low >= .45) & (dbv > -35))
    def onset_after(a, b):   # the first frame of real speech in [a, b): whisper's start times are sometimes late (zero-length words)
        for i in range(int(a / FR), min(int(b / FR), len(speech) - 3)):
            if speech[i:i + 3].all(): return i * FR
        return b
    def voiced_after(a):   # seconds of speech after a
        return speech[int(a / FR):].sum() * FR
    cut += fade_zero(y, 0, max(0, onset_after(0, words[0][1]) - .2), sr)
    for (w0, s0, e0), (w1, s1, e1) in zip(words, words[1:]):
        if s1 - e0 > .25:
            te = true_end(db, max(s0 + .1, e0 - .1), e0 + .4)
            if te is None: te = e0 + .25
            a, b = te + .1, onset_after(te + .1, s1) - .2
            if b - a > .08: cut += fade_zero(y, a, b, sr)
    le = words[-1][2]; te = true_end(db, max(words[-1][1] + .1, le - .1), le + .45)
    if te is None: te = le + .3
    if voiced_after(te + .1) > .35: te = len(speech) * FR   # real words whisper missed: keep everything
    n = min(len(y), int((te + .14) * sr)); fo = int(.08 * sr); y = y[:n]; y[-fo:] *= np.linspace(1, 0, fo)[:, None] if y.ndim > 1 else np.linspace(1, 0, fo)
    rep[k] = dict(silenced=round(cut, 2), tail_cut=round(w['d'] - n / sr, 2))
    sf.write(os.path.join(V, k + '.wav'), y, sr)
json.dump(rep, open(os.path.join(D, 'trim.json'), 'w'), indent=0)
print(len(rep), 'lines; tail cut total', round(sum(r['tail_cut'] for r in rep.values()), 1), 's; silenced', round(sum(r['silenced'] for r in rep.values()), 1), 's')
print('biggest tail cuts:', sorted(((r['tail_cut'], k) for k, r in rep.items()), reverse=True)[:8])
