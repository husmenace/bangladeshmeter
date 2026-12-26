import json,urllib.request,urllib.parse,xml.etree.ElementTree as E
Q={"economy":"economy","industry":"exports","banks":"banks","energy":"power","ports":"port","skills":"jobs","living":"health"}
out=[]
for cat,q in Q.items():
    u="https://news.google.com/rss/search?"+urllib.parse.urlencode({"q":"Bangladesh "+q+" when:2d","hl":"en-BD","gl":"BD","ceid":"BD:en"})
    try:
        root=E.fromstring(urllib.request.urlopen(u,timeout=30).read())
    except Exception as e:
        print(cat,e);continue
    for i in root.findall(".//item")[:5]:
        src=i.findtext("source") or ""
        if src in ("BSS","PID"): continue
        out.append({"cat":cat,"title":i.findtext("title"),"url":i.findtext("link"),"src":src,"date":(i.findtext("pubDate") or "")[5:16]})
if out: json.dump(out,open("news.json","w"),ensure_ascii=False)
