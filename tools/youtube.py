#!/usr/bin/env python3
"""film.json + SOURCES.jsonl → YOUTUBE.md (title, description with chapters and photo credits, tags, pinned comment)."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
F = json.load(open('film.json', encoding='utf-8'))
mm = lambda t: f'{int(t // 60)}:{int(t % 60):02d}'
ch = [('0:00', 'Chocolate Avenue, 1937')]
ti = next(s for s in F['scenes'] if s['type'] == 'title'); ch.append((mm(ti['t0']), 'Mill Town, Season 2'))
for s in F['scenes']:
    if s['type'] == 'tablet': ch.append((mm(s['t0']), f"{s['year'] if s['year'] != 'TODAY' else 'Today'} · {s['title']}"))
cl = next(s for s in F['scenes'] if s.get('line') == 's01'); ch.append((mm(cl['t0']), 'Next time'))
used = set(open('research/used.txt').read().split())
cred = []
for l in open('SOURCES.jsonl', encoding='utf-8'):
    r = json.loads(l)
    if f"assets/{r['name']}.jpg" in used: cred.append(f"- {(r.get('title') or r['page'].rsplit('File:', 1)[-1].replace('_', ' ')).rsplit('.', 1)[0]}: {r['credit'].split(' — ', 1)[-1].replace(', Wikimedia Commons', '')} ({r['license']}), {r['page']}")
out = ['# YouTube: Mill Town S2 E1, Hershey', '',
 '## Title', 'Milton Hershey Built His Workers a Perfect Town. Then They Went on Strike', '',
 'Title test B: What Happened to Hershey, Pennsylvania? The Town That Fought for Its Boss', '',
 '## Description', '```',
 'What happened to Hershey, Pennsylvania, the town Milton Hershey built around his chocolate factory? In April 1937 his own neighbours stormed the factory to break a sit-down strike. In 2002 the same town marched to stop the company being sold, and won.', '',
 'Season 2, Episode 1 of Mill Town: The Towns That Fought Back.', '', 'Chapters:'] + [f'{a} {b}' for a, b in ch] + ['',
 'Next Sunday: South Bend, Indiana, and Studebaker. Wednesday: the chocolate bar the Army asked Hershey to make taste bad on purpose.', '',
 'Sources: Hershey Community Archives; Joel Glenn Brenner, The Emperors of Chocolate (1999); Michael D\'Antonio, Hershey (2006); Robert Weir, "Dark Chocolate", Labor History (2015); NLRB case R-1098 (1939); The New York Times, 3 and 8 April 1937 (headlines); AP, CBS News and Voice of America (September 2002); U.S. Census 2020.',
 'Drawings and diagrams in the film are illustrative. Quotes from Milton Hershey are given as the Hershey Community Archives reports them.', '',
 'Photos (Wikimedia Commons; public domain unless a licence is given):'] + cred + ['',
 'Music: original score. Narration: AI voice.', '```', '',
 '## Tags', 'hershey, milton hershey, hershey pennsylvania, hershey strike 1937, hershey history, company town, chocolate factory history, milton hershey school, hershey trust, mill town', '',
 '## Pinned comment', 'Season 2 starts here: The Towns That Fought Back. Did you grow up near Hershey, or work in a chocolate or food factory? Tell us below. We\'re collecting your family\'s factory stories for a special episode on 24 February.', '',
 '## Cards and end screen', '- Card at the 1937 chapter (' + next(a for a, b in ch if 'handkerchief' in b) + '): Flint (Episode 3), "The sit-down they copied"',
 '- Card at the 1893 chapter (' + next(a for a, b in ch if 'Chicago' in b) + '): Bethlehem (Episode 10)',
 f"- End screen: the last 20 s (from {mm(F['dur'] - 20)}): the Season 2 playlist until 7 Feb, then Studebaker; Subscribe"]
open('YOUTUBE.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n'); print('\n'.join(f'{a} {b}' for a, b in ch))
