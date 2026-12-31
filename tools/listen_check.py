#!/usr/bin/env python3
"""listen_check.py: compare what the narrator actually says (faster-whisper, NO initial prompt: audio/words.json) with the script
(captions, which use digits like whisper does), and the trimmed takes with the untrimmed ones (audio/words_preTrim.json).
Prints every difference so dropped, merged or misheard words and names can be checked by ear."""
import json, re, difflib, os, sys
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(D, 'audio/lines.json'), encoding='utf-8'))
post = json.load(open(os.path.join(D, 'audio/words.json'))); pre = json.load(open(os.path.join(D, 'audio/words_preTrim.json')))
def n(s): return re.sub(r"[^a-z0-9' ]", ' ', s.lower().replace('-', ' ').replace(',', '').replace('$', '')).split()
def diff(a, b): return [(' '.join(a[i1:i2]), ' '.join(b[j1:j2])) for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t != 'equal']
names = ['hershey', 'dauphin', 'lancaster', 'derry', 'mennonites', 'sweeney', 'kitty', 'hummel', 'fisher', 'morgan', 'wrigley', 'hinkle', 'caracas', 'trinidad', 'java', 'philadelphia', 'denver', 'chicago', 'orleans', 'flint', 'bend']
print('== script vs what is said (after trim) ==')
for l in L:
    want, got = n(' '.join(l['subs'])), n(post[l['id']]['got'])
    d = diff(want, got)
    if d: print(l['id'], d)
print('== untrimmed vs trimmed (should be empty or homophones) ==')
for k in pre:
    d = diff(n(pre[k]['got']), n(post[k]['got']))
    if d: print(k, d)
print('== name lines heard (no prompt) ==')
for l in L:
    hit = [w for w in names if w in ' '.join(n(l['shown']))]
    if hit and [w for w in hit if w not in ' '.join(n(post[l['id']]['got']))]: print('CHECK', l['id'], hit, '|', post[l['id']]['got'])
