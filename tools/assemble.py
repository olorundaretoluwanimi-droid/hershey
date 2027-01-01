# index.html = the series engine (from ../schenectady, lines 1–515) + tools/ep11.js (with the map helpers from ep10) + frame/boot code
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
head = open('research/_head.html', encoding='utf-8').read(); tail = open('research/_tail.html', encoding='utf-8').read()
ep = open('tools/ep11.js', encoding='utf-8').read().replace('__MAP__', open('research/_map.js', encoding='utf-8').read()).replace('__DIM__', open('research/_dim.js', encoding='utf-8').read())
head = head.replace('<title>What Happened to Schenectady? The City GE Built</title>', '<title>Milton Hershey Built His Workers a Perfect Town. Then They Went on Strike</title>')
a = """const SCN = { aer: sAer, hero: sHero, pair: sPair, clip: sClip, thennow: sThenNow, card: sCard, wall: sWall, page: sPage, title: sTitle, end: sEnd, type: sType,
  sign: sSign, scantv: sScanTV, ilium: sIlium, slogan: sSlogan, tomb: sTomb, split: sSplit, chart: sChart };"""
assert a in tail
tail = tail.replace(a, """const SCN = { hero: sHero, pair: sPair, thennow: sThenNow, card: sCard, wall: sWall, page: sPage, title: sTitle, end: sEnd, type: sType,
  tablet: sTablet, avenue: sAvenue, journey: sJourney, milk: sMilk, shares: sShares, roof: sRoof, hanky: sHanky, crowd: sCrowd, head: sHead,
  build: sBuild, vote: sVote, bid: sBid, next: sNextS2, yearcard: sYear, send: sSeasonEnd, s2title: sS2Title };""")
tail = tail.replace("if (nx && nx.type === 'sign' && t > s.t1 - .8) { const k = eio(seg(t, s.t1 - .8, s.t1));", "if (nx && nx.type === 'tablet' && !nx.nofade && t > s.t1 - .25) { const k = eio(seg(t, s.t1 - .25, s.t1));")
assert "!nx.nofade" in tail
tail = tail.replace("await Promise.all(L);", "await Promise.all(L); await LOGOP; await document.fonts.load('italic 400 56px LoraI');")
head = head.replace('</style>', "@font-face{font-family:LoraI;src:url(title/fonts/Lora-Italic.ttf) format('truetype');font-style:italic;font-weight:400} </style>", 1)
assert 'LoraI' in head
open('index.html', 'w', encoding='utf-8').write(head + ep + '\n' + tail); print('index.html assembled')
