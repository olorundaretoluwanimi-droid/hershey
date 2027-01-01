#!/usr/bin/env python3
"""lines.json + cleaned narration durations + the shot list below → film.json and audio/cues.json.
Episode 11 (Season 2, Episode 1), Hershey: the town that fought for its boss, twice. Each chapter opens on its year pressed into a
chocolate tablet over the place (the chapter's first line, "Philadelphia, 1876", is spoken over the card, no caption); a chip top
right keeps the place and year. After the cold open: the 10-s Season 2 title card, with its own sound only (no narration over it).
'at' values: seconds after the line starts, or a negative fraction of the line. R(line, f) = a time inside another line (resolved here)."""
import json, os, copy
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(D, 'audio/lines.json'), encoding='utf-8'))
DUR = json.load(open(os.environ.get('DURFILE') or os.path.join(D, 'audio/vo/dur.json')))
GAP, QGAP, END = 0.55, 1.0, 28.0
TITLE, TITLE_LEAD, HOOK_OUT = 4.0, 0.5, 0.6   # user, 1 Jan 2027: the channel title card (4 s, "This is Mill Town." 0.5 s in) between the cold open and chapter 1
PRE_CARD, CARD_LEAD = 0.3, 0.7   # handoff 31 Dec 2026: cards narrated over, gaps ≤ 3 s (first 2:00) / ≤ 4 s
CARD_FIRST, CARD_LATER = 2.0, 3.0   # the first card after the cold open lasts 2.0 s; later cards at least 3.0 s, narrated over
QUIET = {'h03', 'h05', 'h07', 'a06', 'a11', 'b07', 'c08', 'd06', 'd11', 'e06', 'f05', 'f10', 'g09', 'g13', 'k06', 'k10', 'k14', 'k16', 'm06', 'm08',
         'n08', 'n13', 'n15', 'p05', 'r05', 'r07', 's02', 's03'}

def R(lid, f=0.0): return dict(L=lid, f=f)
import re, difflib
WDS = json.load(open(os.path.join(D, 'audio/words.json')))
def ntok(s): return [w for w in re.sub(r"[^a-z0-9' ]", ' ', s.lower().replace('-', ' ').replace(',', '')).split() if w]
def cap_times(lid, chunks, d):   # each caption from the moment its first word is said to just after its last word (faster-whisper word times)
    wt, wtime = [], []
    for w, a, b in WDS.get(lid, {}).get('words', []):
        for k in ntok(w): wt.append(k); wtime.append((a, b))
    ct, owner = [], []
    for k, c in enumerate(chunks):
        for x_ in ntok(c): ct.append(x_); owner.append(k)
    tm = [None] * len(ct)
    for bl in difflib.SequenceMatcher(None, ct, wt, autojunk=False).get_matching_blocks():
        for j in range(bl.size): tm[bl.a + j] = wtime[bl.b + j]
    se = []
    for k in range(len(chunks)):
        idx = [i for i, o in enumerate(owner) if o == k and tm[i]]
        se.append([tm[idx[0]][0], tm[idx[-1]][1]] if idx else None)
    n = len(chunks)
    for k in range(n):   # a chunk with no matched word shares the gap between its neighbours
        if se[k] is None:
            a = se[k - 1][1] if k and se[k - 1] else 0.0; j = k
            while j < n and se[j] is None: j += 1
            b = se[j][0] if j < n else d; m = j - k
            for q in range(m): se[k + q] = [a + (b - a) * q / m, a + (b - a) * (q + 1) / m]
    out = []
    for k in range(n):
        a = max(0.0, se[k][0] - .05); b = se[k][1] + .35
        if k + 1 < n: b = min(b, se[k + 1][0] - .07)
        else: b = max(b, se[k][1] + .5)
        out.append((a, max(b, a + .5), chunks[k]))
    return out
def I(k, **o): return dict(k=k, **o)
def hero(img, tag, **k): return dict(type='hero', img=img, tag=tag, **k)
def full(img, tag, **k): return dict(type='hero', img=img, tag=tag, box=[0, 0, 1920, 1080], noflash=k.pop('noflash', 0), **k)
def pair(L_, R_, **k): return dict(type='pair', L=L_, R=R_, **k)
def typ(lines, **k): return dict(type='type', lines=lines, **k)
def cont(**k): return dict(cont=True, **k)
def card(q, who, role, src, img, **k): return dict(type='card', q=q, who=who, role=role, src=src, img=img, **k)
def ST(text, at=.3, x=1540, y=200, s=64, **k): return I('stamp', text=text, x=x, y=y, s=s, at=at, **k)
def CT(to, label, at=-.5, x=1440, y=880, s=100, **k): return I('count', to=to, label=label, x=x, y=y, s=s, at=at, **k)
def TX(text, x, y, at=.3, s=44, **k): return I('txt', text=text, x=x, y=y, s=s, at=at, **k)

T = {
 'c_mh1905': 'MILTON S. HERSHEY · 1905 (PUBLIC DOMAIN)',
 'c_mh1910': 'MILTON S. HERSHEY · 1910 (PUBLIC DOMAIN)',
 'c_mhapp': 'MILTON HERSHEY AS A CANDY APPRENTICE, LANCASTER · c. 1873 (PUBLIC DOMAIN)',
 'c_mhkitty': 'MILTON AND CATHERINE "KITTY" HERSHEY · 1910 (PUBLIC DOMAIN)',
 'c_mhcar': 'CATHERINE AND MILTON HERSHEY · c. 1910 (PUBLIC DOMAIN)',
 'c_mhgroup': 'THE HERSHEYS WITH FRIENDS ON THE PORCH AT HIGH POINT · c. 1911 (PUBLIC DOMAIN)',
 'c_mhmother': 'MILTON HERSHEY WITH KITTY AND HIS MOTHER, FANNY, AT HIGH POINT · c. 1914 (PUBLIC DOMAIN)',
 'c_mhtable': 'MILTON HERSHEY (LEFT) IN NICE, FRANCE · 1910 (PUBLIC DOMAIN)',
 'c_lcaramel': 'THE LANCASTER CARAMEL COMPANY · c. 1896 (PUBLIC DOMAIN)',
 'c_kiss1': 'A KISS-SHAPED STREETLIGHT, HERSHEY · 2009 (PUBLIC DOMAIN)',
 'c_kiss2': 'A "WRAPPED" KISS STREETLIGHT, HERSHEY · 2009 (PUBLIC DOMAIN)',
 'c_kiss3': 'A KISS STREETLIGHT AND FLAG, HERSHEY · 2009 (PUBLIC DOMAIN)',
 'c_stadium': 'HERSHEY STADIUM, POOLS AND ARENA · POSTCARD, 1940s (PUBLIC DOMAIN)',
 'c_chocav': 'CHOCOLATE AND COCOA AVENUES, HERSHEY · 2009 (PUBLIC DOMAIN)',
 'c_welcome': 'WELCOME TO HERSHEY · 2009 (PUBLIC DOMAIN)',
 'c_hspc': 'HERSHEY HIGH SCHOOL, "HOME OF THE HERSHEY CHOCOLATE CO." · POSTCARD, c. 1910 (PUBLIC DOMAIN)',
 'c_olderry': 'OLD DERRY CHURCH, DERRY TOWNSHIP · POSTCARD, BEFORE 1923 (PUBLIC DOMAIN)',
 'c_fac1926': 'HERSHEY\'S COCOA AND MILK CHOCOLATE · 1926 (PUBLIC DOMAIN)',
 'c_park1910': 'PICNIC DAY AT HERSHEY PARK · POSTCARD, c. 1910 (PUBLIC DOMAIN)',
 'c_park1913': 'A SCENE IN HERSHEY PARK · POSTCARD, 1913 (PUBLIC DOMAIN)',
 'c_park1915': 'THE ATHLETIC FIELD, HERSHEY PARK · POSTCARD, 1915 (PUBLIC DOMAIN)',
 'c_community': 'THE COMMUNITY BUILDING, CHOCOLATE AVENUE · 2011 (CC0)',
 'c_highpoint': 'HIGH POINT, MILTON HERSHEY\'S HOUSE · 2011 (CC0)',
 'c_schoolhouse': 'A SCHOOLHOUSE, HERSHEY · 2011 · PHOTO: SMALLBONES (CC0)',
 'c_hotelhill': 'THE HOTEL HERSHEY ON ITS HILL · 2009 (PUBLIC DOMAIN)',
 'c_arena08': 'THE HERSHEY ARENA (1936) · 2008 · PHOTO: ERIC BEATO (CC BY 2.0)',
 'c_arenain': 'INSIDE THE HERSHEY ARENA (PUBLIC DOMAIN)',
 'c_arena37': 'OPENING NIGHT AT THE HERSHEY ARENA · 1937 (PUBLIC DOMAIN)',
 'c_theatre': 'THE HERSHEY THEATRE · 2008 · PHOTO: ULAIREMINYA (CC BY-SA 4.0)',
 'c_theaceil': 'DESIGN FOR THE HERSHEY COMMUNITY THEATER · TIFFANY STUDIOS, c. 1915 · THE MET (CC0)',
 'c_stacks12': 'THE HERSHEY COCOA SMOKESTACKS AT NIGHT · 2012 · PHOTO: LIBRARIAN1984 (CC BY-SA 4.0)',
 'c_factory76': 'THE HERSHEY FACTORY, CHOCOLATE AVENUE · AUGUST 1976 · PHOTO: ANTARCTIC96 (CC BY-SA 3.0)',
 'c_town76': 'HERSHEY, PENNSYLVANIA · AUGUST 1976 · PHOTO: ANTARCTIC96 (CC BY-SA 3.0)',
 'c_plant07': 'THE HERSHEY PLANT · 2007 · PHOTO: JAYU (CC BY-SA 2.0)',
 'c_demo13': 'THE OLD FACTORY COMING DOWN · AUGUST 2013 · PHOTO: PAULO ORDOVEZA (CC BY 2.0)',
 'c_demo13b': 'THE DEMOLITION SEEN FROM THE KISSING TOWER · AUGUST 2013 · PHOTO: PAULO ORDOVEZA (CC BY 2.0)',
 'c_towers': 'THE SMOKESTACKS, HERSHEY · WIKIMEDIA COMMONS (CC BY-SA 3.0)',
 'c_trust84': 'HERSHEY TRUST CO., CHOCOLATE AVENUE · HABS, LIBRARY OF CONGRESS (PUBLIC DOMAIN)',
 'c_sunset13': 'HERSHEY AT SUNSET FROM THE KISSING TOWER · 2013 · PHOTO: PAULO ORDOVEZA (CC BY 2.0)',
 'c_kissview': 'HERSHEY FROM THE KISSING TOWER · 2013 · PHOTO: PAULO ORDOVEZA (CC BY 2.0)',
 'c_hpa11': 'HERSHEY, PENNSYLVANIA · 2011 · PHOTO: DOUG KERR (CC BY-SA 2.0)',
 'c_label_kiss': 'LABEL FOR HERSHEY\'S SWEET MILK CHOCOLATE KISSES · NATIONAL ARCHIVES (PUBLIC DOMAIN)',
 'c_titanic': 'RMS TITANIC LEAVES SOUTHAMPTON · 10 APRIL 1912 (PUBLIC DOMAIN)',
 'c_bread': 'A BREADLINE, NEW YORK CITY · c. 1932 · NATIONAL ARCHIVES (PUBLIC DOMAIN)',
 'c_lange': 'WHITE ANGEL BREADLINE, SAN FRANCISCO · 1932 · DOROTHEA LANGE (PUBLIC DOMAIN)',
 'c_ferris': 'THE FERRIS WHEEL, CHICAGO · B. L. SINGLEY, 1893 (PUBLIC DOMAIN)',
 'c_ferris2': 'THE FERRIS WHEEL, WORLD\'S COLUMBIAN EXPOSITION, CHICAGO · 1893 (PUBLIC DOMAIN)',
 'c_flint1': 'SIT-DOWN STRIKERS, FISHER BODY PLANT No. 3, FLINT · 1937 · SHELDON DICK, FSA (PUBLIC DOMAIN)',
 'c_flint2': 'THE FLINT SIT-DOWN STRIKE · 1937 · SHELDON DICK, FSA (PUBLIC DOMAIN)',
 'c_rail1877': 'BLOCKADE OF ENGINES, MARTINSBURG · HARPER\'S WEEKLY, 11 AUG 1877 (PUBLIC DOMAIN)',
}
def H(img, **k): return hero(img, T[img], **k)
def F(img, **k): return full(img, T[img], **k)
PORT = lambda img, name, life: [I('portrait', img=img, x=0, y=0)] if 0 else []

S = {
 # ── cold open ──
 'h01': F('c_kiss2', z=[1.0, 1.1], fx=.55, noflash=1),
 'h02': F('c_chocav', z=[1.0, 1.08]),
 'h03': H('c_mh1910', box=[660, 60, 600, 720], z=[1.0, 1.05], items=[TX('MILTON S. HERSHEY', 1300, 640, at=.6, s=36, f='Mono', w=600), TX('1857–1945', 1300, 684, at=.8, s=28, f='Mono', w=600, c='#E5512F')]),
 'h04': typ(['7 APRIL 1937', 'CHOCOLATE AVENUE'], redLine=0, s=110, img='c_town76', dim=.82, tag=T['c_town76']),
 'h05': F('c_olderry', z=[1.0, 1.1]),
 'h06': F('c_welcome', z=[1.0, 1.08], items=[ST('2002', at=.5, x=1560, y=200, s=80)]),
 'h07': F('c_kiss1', z=[1.0, 1.12], fx=.6),
 # ── 1876 ──
 'a02': F('c_olderry', z=[1.05, 1.15], fx=.3, items=[ST('1857 · DERRY TOWNSHIP', at=.4, x=1400, y=200, s=56)]),
 'a03': H('c_mhmother', box=[360, 70, 1200, 860], z=[1.0, 1.06], cap='HIS MOTHER, FANNY (RIGHT)'),
 'a04': H('c_mhapp', box=[700, 50, 520, 880], z=[1.0, 1.05], items=[ST('LANCASTER · 1871', at=-.6, x=1500, y=500, s=52)]),
 'a05': dict(type='journey', tag='', stops=[dict(to='lancaster', at=R('a05', .02), al='right', lx=-20, ly=-22),
                                            dict(to='philadelphia', at=R('a05', -.55), year='1876', lx=24, ly=46, fail=R('a06', .3)),
                                            dict(to='denver', at=R('a07', .05), year='c. 1882', bend=.12),
                                            dict(to='chicago', at=R('a08', .02), ly=-18),
                                            dict(to='neworleans', at=R('a08', .2)),
                                            dict(to='nyc', at=R('a08', .42), year='1883–1886', lx=26, ly=-70, fail=R('a08', -.85)),
                                            dict(to='lancaster', at=R('a09', .05), ok=1, nolabel=1, al='right', lx=-20, ly=-22)]),
 'a06': cont(), 'a07': cont(), 'a08': cont(), 'a09': cont(),
 'a10': H('c_lcaramel', box=[260, 80, 1400, 860], z=[1.0, 1.05]),
 'a11': F('c_lcaramel', z=[1.1, 1.2], items=[CT(1300, 'WORKERS, TWO FACTORIES', at=-.55, x=1480, y=760, s=110)]),
 # ── 1893 ──
 'b02': F('c_ferris2', z=[1.0, 1.08], items=[ST('CHICAGO · 1893', at=-.45, x=1460, y=200, s=60)]),
 'b03': F('c_ferris', z=[1.06, 1.16], fy=.6),
 'b04': typ(['THE GERMAN MACHINES', 'SHIPPED TO LANCASTER'], redLine=None, s=96, img='c_ferris', dim=.84, tag=T['c_ferris']),
 'b05': H('c_fac1926', box=[620, 50, 680, 900], z=[1.0, 1.05]),
 'b06': pair(dict(img='c_lcaramel', box=[110, 170, 860, 640], tag=T['c_lcaramel']), dict(img='c_mh1905', box=[1080, 90, 600, 800], at=.2, tag=T['c_mh1905']),
             items=[CT(1000000, 'FOR THE CARAMEL COMPANY · 1900', pre='$', at=-.4, x=540, y=880, s=96)]),
 'b07': F('c_mh1905', z=[1.08, 1.2], fy=.3),
 # ── 1903 ──
 'c02': F('c_olderry', z=[1.0, 1.08]),
 'c03': dict(type='milk', head='DERRY CHURCH · DAIRY COUNTRY', flowAt=R('c03', .1)),
 'c04': typ(['SPRING 1903', 'A CORNFIELD'], redLine=0, s=120, img='c_olderry', dim=.84, tag=T['c_olderry']),
 'c05': H('c_mh1905', box=[640, 50, 640, 860], z=[1.0, 1.05]),
 'c06': H('c_fac1926', box=[620, 50, 680, 900], z=[1.06, 1.12], fy=.7),
 'c07': F('c_factory76', z=[1.0, 1.08], items=[ST('1905', at=.4, x=1560, y=200, s=90), ST('5¢ A BAR', at=-.45, x=1480, y=820, s=70, seed=3)]),
 'c08': F('c_hspc', z=[1.0, 1.08], items=[ST('7 FEB 1906 · HERSHEY P.O.', at=-.5, x=1380, y=200, s=50)]),
 # ── 1909 ──
 'd02': F('c_hspc', z=[1.1, 1.2], fx=.3),
 'd03': F('c_hpa11', z=[1.0, 1.08]),
 'd04': F('c_chocav', z=[1.1, 1.2], items=[TX('JAVA · CARACAS · GRANADA · TRINIDAD', 960, 880, at=-.45, s=44, f='Mono', w=600, al='center', c='#F1E7D3')]),
 'd05': pair(dict(img='c_park1910', box=[80, 150, 880, 520], tag=T['c_park1910']), dict(img='c_park1913', box=[980, 380, 860, 480], at=-.6, tag=T['c_park1913']),
             items=[ST('1907', at=-.5, x=520, y=800, s=80)]),
 'd06': H('c_label_kiss', box=[560, 60, 800, 880], z=[1.0, 1.05], items=[ST('1907', at=-.4, x=1560, y=220, s=80)]),
 'd07': H('c_mhkitty', box=[400, 60, 1120, 860], z=[1.0, 1.05], cap='MILTON AND KITTY HERSHEY · 1910'),
 'd08': typ(['NOVEMBER 1909', 'A SCHOOL FOR ORPHAN BOYS'], redLine=0, s=100, img='c_olderry', dim=.84, tag=T['c_olderry'], items=[CT(486, 'ACRES OF FARMLAND', at=-.45, x=960, y=830, s=90)]),
 'd09': F('c_titanic', z=[1.0, 1.06], items=[ST('$300 · 18 DEC 1911', at=-.45, x=1440, y=200, s=56)]),
 'd10': cont(items=[ST('HOME · 7 APRIL 1912', at=-.55, x=520, y=200, s=52, seed=5), ST('TITANIC SAILS · 10 APRIL', at=-.2, x=520, y=880, s=52, seed=8)]),
 'd11': F('c_mhkitty', z=[1.1, 1.22], fx=.7, items=[ST('MARCH 1915', at=.3, x=1520, y=200, s=60)]),
 # ── 1918 ──
 'e02': H('c_mh1910', box=[660, 60, 600, 720], z=[1.0, 1.05], items=[ST('13 NOV 1918', at=-.5, x=1520, y=240, s=60)]),
 'e03': dict(type='shares', giveAt=R('e04', .05), items=[CT(60, 'MILLION DOLLARS, ABOUT', pre='$', at=-.35, x=1420, y=200, s=80)]),
 'e04': cont(),
 'e05': typ(['1923', 'THE NEW YORK TIMES FINDS OUT'], redLine=0, s=104, img='c_mh1910', dim=.86, tag=T['c_mh1910']),
 'e06': F('c_town76', z=[1.0, 1.1]),
 # ── 1930 ──
 'f02': F('c_bread', z=[1.0, 1.08]),
 'f03': F('c_lange', z=[1.0, 1.08], fy=.3),
 'f04': F('c_community', z=[1.0, 1.08]),
 'f05': card(['"I have brought about six hundred workmen', 'to this town. If I don\'t provide work', 'for them, I\'ll have to feed them."'],
             'MILTON S. HERSHEY', 'AS HE IS REPORTED TO HAVE SAID', 'HERSHEY COMMUNITY ARCHIVES, "THE GREAT BUILDING CAMPAIGN"', 'c_community'),
 'f06': dict(type='build', tag='THE GREAT BUILDING CAMPAIGN · PHOTOS: SEE CREDITS', b=[
     dict(y=1932, name='COMMUNITY BUILDING', img='c_community', at=R('f06', .04)), dict(y=1932.8, lbl='1933', name='HERSHEY THEATRE', img='c_theaceil', at=R('f06', .18)),
     dict(y=1933.4, lbl='1933', name='THE HOTEL HERSHEY', img='c_hotelhill', at=R('f06', .5)), dict(y=1936, name='THE ARENA', img='c_arena08', at=R('f06', .62)),
     dict(y=1939, name='THE STADIUM', img='c_stadium', fx=.1, fy=.2, at=R('f06', .9))], items=[CT(600, 'MEN AT WORK, ABOUT', at=.6, x=960, y=200, s=90)]),
 'f07': F('c_hotelhill', z=[1.0, 1.08]),
 'f08': F('c_theatre', z=[1.0, 1.08]),
 'f09': typ(['HOURS CUT', 'BONUSES STOPPED'], redLine=None, s=120, img='c_factory76', dim=.84, tag=T['c_factory76']),
 'f10': F('c_arena37', z=[1.0, 1.08], items=[ST('DECEMBER 1936', at=.6, x=1480, y=200, s=60)]),
 # ── 1937 · the red handkerchief ──
 'g02': F('c_flint1', z=[1.0, 1.08], items=[CT(44, 'DAYS SITTING DOWN · FLINT', at=-.5, x=1480, y=840, s=110)]),
 'g03': F('c_flint2', z=[1.0, 1.08]),
 'g04': typ(['JANUARY 1937', 'A FIREHOUSE IN PALMYRA'], redLine=0, s=104, img='c_factory76', dim=.86, tag=T['c_factory76']),
 'g05': F('c_towers', z=[1.0, 1.08]),
 'g06': typ(['60¢ AN HOUR · MEN', '45¢ AN HOUR · WOMEN'], redLine=None, s=96, img='c_town76', dim=.86, tag=T['c_town76']),
 'g07': H('c_mh1910', box=[660, 60, 600, 720], z=[1.04, 1.1], items=[TX('MILTON S. HERSHEY, 79', 1300, 640, at=.4, s=34, f='Mono', w=600)]),
 'g08': dict(type='hanky', waveAt=R('g08', -.75), clock='11:00 AM · 2 APRIL 1937'),
 'g09': dict(type='roof', stopAt=R('g09', .05), figAt=R('g11', .1), flagAt=R('g11', -.62)),
 'g10': cont(items=[CT(1200, 'SAID THE UNION', at=.3, x=520, y=200, s=90), CT(400, 'SAID THE COMPANY', at=-.35, x=1400, y=200, s=90)]),
 'g11': cont(),
 'g12': dict(type='head', paper='The New York Times · 3 April 1937', lines=['SIT-ON-ROOF STRIKE', 'SHUTS HERSHEY PLANT'], img='c_factory76'),
 'g13': F('c_town76', z=[1.06, 1.16], fx=.3),
 # ── 1937 · the milk ──
 'k02': dict(type='milk', flowAt=R('k02', .1), stopAt=R('k04', .05)),
 'k03': cont(items=[CT(800000, 'POUNDS OF MILK A DAY', at=.4, x=1500, y=210, s=90)]),
 'k04': cont(items=[ST('NOWHERE TO GO', at=-.45, x=500, y=880, s=60)]),
 'k05': cont(items=[ST('A DEAL: THE STRIKERS RUN THE CREAMERY', at=-.5, x=640, y=170, s=40, seed=6)]),
 'k06': cont(items=[ST('THE TRUCKS DON\'T COME', at=.4, x=1420, y=880, s=56, seed=7)]),
 'k07': F('c_arena37', z=[1.04, 1.14], items=[ST('EVENING · 6 APRIL', at=.4, x=1480, y=200, s=56)]),
 'k08': dict(type='crowd', gatherAt=R('k08', .05), stormAt=R('k11', .2), items=[ST('LEAVE BY 1 PM', at=-.4, x=1310, y=150, s=56)]),
 'k09': cont(), 'k10': cont(),
 'k11': cont(items=[ST('4 TO 1', at=-.4, x=480, y=240, s=90)]),
 'k12': cont(),
 'k13': dict(type='head', paper='The New York Times · 8 April 1937', lines=['SCORE HURT IN RIOT'], s=96, img='c_factory76'),
 'k14': F('c_plant07', z=[1.0, 1.08]),
 'k15': H('c_mh1910', box=[660, 60, 600, 720], z=[1.06, 1.12]),
 'k16': F('c_town76', z=[1.0, 1.1]),
 # ── 1939 ──
 'm02': F('c_towers', z=[1.05, 1.15]),
 'm03': typ(['THE FIRST VOTE', 'THROWN OUT'], redLine=None, s=110, img='c_plant07', dim=.86, tag=T['c_plant07']),
 'm04': typ(['31 MARCH 1939', 'LOCAL 464'], redLine=0, s=120, img='c_plant07', dim=.86, tag=T['c_plant07']),
 'm05': F('c_factory76', z=[1.08, 1.18], fx=.7),
 'm06': typ(['1937 · THE ARMY\'S ORDER', 'WEDNESDAY ON MILL TOWN'], redLine=0, s=92, img='c_fac1926', dim=.86, tag=T['c_fac1926']),
 'm07': H('c_mh1910', box=[660, 60, 600, 720], z=[1.0, 1.06], items=[ST('13 OCT 1945', at=.6, x=1520, y=240, s=60)]),
 'm08': F('c_trust84', z=[1.0, 1.1], fy=.4),
 # ── 2002 ──
 'n02': F('c_highpoint', z=[1.0, 1.08]),
 'n03': F('c_trust84', z=[1.1, 1.2], fy=.6, items=[ST('2002', at=.4, x=1540, y=200, s=80)]),
 'n04': typ(['25 JULY 2002', 'FOR SALE'], redLine=0, s=130, img='c_plant07', dim=.86, tag=T['c_plant07'], items=[ST('STOCK +25% IN ONE DAY', at=-.4, x=960, y=880, s=56)]),
 'n05': F('c_chocav', z=[1.0, 1.1], fx=.7),
 'n06': F('c_kiss3', z=[1.0, 1.08], items=[ST('NOT FOR SALE', at=-.35, x=600, y=820, s=80)]),
 'n07': F('c_welcome', z=[1.08, 1.18]),
 'n08': card(['"This is wrong, and this is not', 'how you treat people."'], 'BRUCE HUMMEL', 'UNION LEADER · MILTON HERSHEY SCHOOL GRADUATE', 'QUOTED BY VOICE OF AMERICA, SEPTEMBER 2002', 'c_kiss2'),
 'n09': F('c_kiss2', z=[1.0, 1.1]),
 'n10': card(['"a capriciousness that is an', 'abuse of their discretion."'], 'JUDGE WARREN MORGAN', 'DAUPHIN COUNTY ORPHANS\' COURT', 'TEMPORARY INJUNCTION, SEPTEMBER 2002', 'c_trust84'),
 'n11': dict(type='bid', img='c_hotelhill', tag=T['c_hotelhill']),
 'n12': dict(type='vote', voteAt=R('n12', -.45)),
 'n13': dict(type='bid', img='c_hotelhill', tag=T['c_hotelhill'], crossAt=R('n13', .12), stampAt=R('n13', .4)),
 'n14': F('c_hotelhill', z=[1.06, 1.16]),
 'n15': F('c_kiss1', z=[1.06, 1.16]),
 # ── 2012 ──
 'p02': F('c_plant07', z=[1.0, 1.08], items=[ST('2007', at=-.5, x=1540, y=200, s=80)]),
 'p03': F('c_demo13', z=[1.0, 1.08], items=[CT(107, 'YEARS · 1905–2012', at=-.6, x=1480, y=820, s=120)]),
 'p04': F('c_demo13b', z=[1.0, 1.1]),
 'p05': F('c_stacks12', z=[1.0, 1.1]),
 # ── today ──
 'r02': F('c_sunset13', z=[1.0, 1.08], items=[CT(13858, 'PEOPLE · 2020 CENSUS', at=.5, x=1460, y=800, s=100)]),
 'r03': F('c_towers', z=[1.0, 1.08]),
 'r04': F('c_highpoint', z=[1.04, 1.12], items=[ST('$20 BILLION+', at=.4, x=1520, y=200, s=70), CT(2200, 'CHILDREN AT THE SCHOOL, ABOUT', at=-.5, x=1440, y=820, s=100)]),
 'r05': F('c_schoolhouse', z=[1.0, 1.08]),
 'r06': F('c_kiss3', z=[1.04, 1.14], fx=.5, items=[ST('1963', at=.3, x=1560, y=200, s=80), TX('"HINKLE\'S TWINKLES"', 1560, 300, at=-.5, s=40, f='Mono', w=600, al='center', c='#F1E7D3')]),
 'r07': F('c_kiss2', z=[1.0, 1.1]),
 # ── close ──
 's01': F('c_stacks12', z=[1.05, 1.15], items=[ST('1937', at=.2, x=520, y=220, s=80), ST('2002', at=-.45, x=520, y=860, s=80, seed=4)]),
 's02': dict(type='next', routeAt=R('s02', .3)),
 's03': cont(),
 's04': dict(type='yearcard', y=1877, img='c_rail1877', grade='a', dim=.45, tag=T['c_rail1877'], sub='THE TOWNS THAT FOUGHT BACK'),
}
CARDS = {'y1876': dict(year=1876, place='Philadelphia', title='Three failures', img='c_mhapp', fy=.12, to='philadelphia'),
         'y1893': dict(year=1893, place='Chicago', title='The machines in Chicago', img='c_ferris2', to='chicago'),
         'y1903': dict(year=1903, place='Derry Church, Pennsylvania', title='A cornfield in Derry Church', img='c_olderry', to='derry'),
         'y1909': dict(year=1909, place='Hershey', title='The perfect town', img='c_park1910', to='hershey'),
         'y1918': dict(year=1918, place='Hershey', title='He gave it all away', img='c_mhtable', to='hershey'),
         'y1930': dict(year=1930, place='Hershey', title='No breadlines', img='c_bread', to='hershey'),
         'y1937a': dict(year=1937, place='Hershey', title='The red handkerchief', img='c_flint1', to='hershey'),
         'y1937b': dict(year=1937, place='Derry Township', title='The milk', img='c_olderry', to='hershey'),
         'y1939': dict(year=1939, place='Hershey', title='The vote', img='c_towers', to='hershey'),
         'y2002': dict(year=2002, place='Hershey', title='Not for sale', img='c_welcome', to='hershey'),
         'y2012': dict(year=2012, place='West Hershey', title='The old factory goes quiet', img='c_demo13', to='hershey'),
         'today': dict(year='TODAY', place='Hershey', title='The trust', img='c_kissview', to='hershey')}
CHIP = {k: [v['place'].split(',')[0].upper(), v['year']] for k, v in CARDS.items()}

scenes, subs, voice, cues, lineT = [], [], [], [], {}
def add(sc, t0): sc = dict(sc); sc['t0'] = round(t0, 3); scenes.append(sc); return sc
def rel(v, vt, t0, d): return round(vt - t0 + (v if v >= 0 else -v * d), 3)
t = 0.6; prev_ch = None; title_t = None; card_end = None; logo = None
for l in L:
    lid, ch = l['id'], l['chapter']
    d = DUR[lid]
    if ch == 'title':   # the title card: channel line, then chapter 1's card straight after it
        t0 = round(t * 30) / 30; title_t = t0; add(dict(type='s2title', ep=1, name=['Milton Hershey Built His Workers a Perfect Town.', 'Then They Went on Strike']), t0)
        cues.append(dict(k='title', t=t0)); vt = t0 + TITLE_LEAD; voice.append(dict(id=lid, t=round(vt, 3), d=d)); lineT[lid] = round(vt, 3)
        subs.append(dict(t0=round(vt, 3), t1=round(vt + d, 3), text=l['subs'][0])); t = t0 + TITLE; prev_ch = ch; continue
    if ch != prev_ch and ch in CARDS:   # a new chapter: the tablet card carries its first line (the place and year)
        t += 0 if prev_ch == 'title' else PRE_CARD; y = CARDS[ch]
        first_card = ch == 'y1876'
        add(dict(type='tablet', line=lid, tag=T[y['img']], nofade=1 if first_card else 0, **y), t); cues.append(dict(k='card', t=round(t + .6, 3)))
        vt = t + CARD_LEAD; voice.append(dict(id=lid, t=round(vt, 3), d=d)); lineT[lid] = round(vt, 3)
        if first_card: card_end = t + CARD_FIRST; t = vt + d + GAP   # chapter 1 starts while the card's line finishes
        else: card_end = None; t = max(vt + d + .5, t + CARD_LATER)
        prev_ch = ch; continue
    prev_ch = ch; vt = t
    sh = S.get(lid)
    if sh is None: raise SystemExit(f'no shot for {lid}')
    if sh.get('cont'):
        last = scenes[-1]
        for it in sh.get('items', []): it = dict(it); it['at'] = rel(it.get('at', .4), vt, last['t0'], d); last.setdefault('items', []).append(it)
    else:
        sc = copy.deepcopy(sh); sc['line'] = lid; sc['vd'] = d; sc['chip'] = CHIP.get(ch)
        t0_ = max(0.0, vt - .25)
        if card_end is not None:   # the first chapter card is cut at 2.0 s; the S2 logo shows over chapter 1's first picture
            t0_ = round(card_end * 30) / 30; card_end = None   # (no logo overlay any more: the title card carries the logo)
        add(sc, t0_)
    voice.append(dict(id=lid, t=round(vt, 3), d=d)); lineT[lid] = round(vt, 3)
    for a, b, s_ in cap_times(lid, l['subs'], d): subs.append(dict(t0=round(vt + a, 3), t1=round(vt + b, 3), text=s_))
    t = vt + d + (QGAP if lid in QUIET else GAP)
    if lid == 'h07': t = vt + d + HOOK_OUT   # the score fades out and the title card comes in
end = add(dict(type='send'), t + .8); DURT = round(t + .8 + END, 3)
for a, b in zip(scenes, scenes[1:] + [None]): a['t1'] = b['t0'] if b else DURT
scenes[0]['t0'] = 0.0
def resolve(o):   # {L, f} → {T}: seconds of a moment inside a line
    if isinstance(o, dict):
        if set(o) == {'L', 'f'}: f = o['f']; return dict(T=round(lineT[o['L']] + (f if f >= 0 else -f * DUR[o['L']]), 3))
        return {k: resolve(v) for k, v in o.items()}
    if isinstance(o, list): return [resolve(v) for v in o]
    return o
scenes = resolve(scenes)
CREDITS = ['Milton Hershey Built His Workers a Perfect Town. Then They Went on Strike',
           'PHOTOGRAPHS · WIKIMEDIA COMMONS: PUBLIC DOMAIN POSTCARDS AND PORTRAITS · NATIONAL ARCHIVES · LIBRARY OF CONGRESS (FSA, HABS)',
           'THE METROPOLITAN MUSEUM OF ART (CC0) · DOROTHEA LANGE · SHELDON DICK · B. L. SINGLEY',
           'AND THE COMMONS PHOTOGRAPHERS CREDITED IN THE DESCRIPTION (CC BY / CC BY-SA / CC0)',
           'HISTORY · HERSHEY COMMUNITY ARCHIVES · J. G. BRENNER, "THE EMPERORS OF CHOCOLATE" · M. D\'ANTONIO, "HERSHEY"',
           'NLRB CASE R-1098 (1939) · AP, CBS NEWS AND VOICE OF AMERICA (2002) · U.S. CENSUS 2020']
film = dict(dur=DURT, scenes=scenes, subs=subs, voice=voice, credits=CREDITS, lineT=lineT, logo=logo)
json.dump(film, open(os.path.join(D, 'film.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for s in scenes:
    for it in s.get('items', []):
        if it.get('k') in ('stamp', 'count'):
            a = it.get('at', .4); cues.append(dict(k=it['k'], t=round(s['t0'] + (a if a >= 0 else -a * s.get('vd', s['t1'] - s['t0'])), 3)))
    if s['type'] in ('hero', 'pair') and not s.get('noflash'): cues.append(dict(k='shutter', t=s['t0']))
    if s['type'] in ('card', 'head'): cues.append(dict(k='paper', t=s['t0']))
    if s['type'] == 'roof': cues.append(dict(k='machstop', t=s['stopAt']['T']))
    if s['type'] == 'crowd': cues.append(dict(k='storm', t=s['stormAt']['T']))
    if s['type'] == 'bid' and s.get('stampAt'): cues.append(dict(k='stamp', t=s['stampAt']['T']))
json.dump(dict(dur=DURT, voice=voice, cues=sorted(cues, key=lambda c: c['t']), title=title_t, lineT=lineT,
               scenes=[dict(type=s['type'], t0=s['t0'], t1=s['t1'], line=s.get('line'), chapter=next((l['chapter'] for l in L if l['id'] == s.get('line')), None)) for s in scenes]),
          open(os.path.join(D, 'audio/cues.json'), 'w'), indent=0)
print(f'{len(scenes)} scenes, {DURT:.1f} s = {DURT / 60:.2f} min, title card at {title_t}')
for s in scenes:
    if s['type'] == 'tablet': print(f"{int(s['t0'] // 60)}:{int(s['t0'] % 60):02d} {s['year']} · {s['title']}")
