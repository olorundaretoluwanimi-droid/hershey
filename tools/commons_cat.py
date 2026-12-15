# commons_cat.py <category> [depth]: list files (title | size | licence | date | desc) in a Commons category (and subcats to depth)
import json,urllib.request,urllib.parse,re,sys,time
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
H={"User-Agent":"lemo-film-research/1.0 (documentary research)"}
def api(p):
    for a in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(p),headers=H),timeout=60))
        except Exception: time.sleep(5)
seen=set()
def walk(cat,depth):
    if cat in seen: return
    seen.add(cat); cont={}
    while True:
        d=api(dict(action="query",generator="categorymembers",gcmtitle="Category:"+cat,gcmlimit=200,gcmtype="file|subcat",prop="imageinfo",iiprop="extmetadata|size",format="json",**cont))
        if not d: return
        for pg in (d.get("query",{}).get("pages",{}) or {}).values():
            if pg["ns"]==14:
                if depth>0: walk(pg["title"][9:],depth-1)
                continue
            ii=(pg.get("imageinfo") or [{}])[0]; m=ii.get("extmetadata",{})
            g=lambda k: re.sub("<[^>]+>","",m.get(k,{}).get("value",""))[:90].replace("\n"," ")
            print(f'[{cat[:25]}] {pg["title"][5:]} | {ii.get("width")}x{ii.get("height")} | {g("LicenseShortName")} | {g("DateTimeOriginal")[:20]} | {g("ImageDescription")[:80]}')
        if "continue" in d: cont=d["continue"]
        else: break
for c in sys.argv[1].split(";"): walk(c,int(sys.argv[2]) if len(sys.argv)>2 else 0)
