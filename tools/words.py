# words.py <dir>: faster-whisper word times for every cleaned line in <dir>/vo → <dir>/words.json {id: {d, words: [[w, s, e]...], got}}
import json, os, sys, glob, soundfile as sf
from faster_whisper import WhisperModel
D = sys.argv[1]; m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=2); out = {}
for f in sorted(glob.glob(os.path.join(D, 'vo', '*.wav'))):
    k = os.path.basename(f)[:-4]; segs, _ = m.transcribe(f, beam_size=1, word_timestamps=True); W = []
    for s in segs: W += [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for w in s.words]
    out[k] = dict(d=round(sf.info(f).duration, 3), words=W, got=' '.join(w[0] for w in W)); print(k, out[k]['got'], flush=True)
json.dump(out, open(os.path.join(D, 'words.json'), 'w'), indent=0)
