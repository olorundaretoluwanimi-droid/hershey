import json,urllib.request,urllib.parse,re,sys,time
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
H={"User-Agent":"lemo-film-research/1.0 (documentary research)"}
for q in sys.argv[1:]:
    p=dict(action="query",generator="search",gsrsearch=q,gsrnamespace=6,gsrlimit=50,prop="imageinfo",iiprop="extmetadata|size",format="json")
    d=json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(p),headers=H),timeout=60))
    for pg in (d.get("query",{}).get("pages",{}) or {}).values():
        ii=(pg.get("imageinfo") or [{}])[0]; m=ii.get("extmetadata",{})
        g=lambda k: re.sub("<[^>]+>","",m.get(k,{}).get("value",""))[:60].replace("\n"," ")
        print(f'{pg["title"][5:115]} | {ii.get("width")}x{ii.get("height")} | {g("LicenseShortName")} | {g("DateTimeOriginal")[:14]}')
    time.sleep(1)
