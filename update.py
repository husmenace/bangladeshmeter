import json,os,urllib.request,urllib.parse,xml.etree.ElementTree as E
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60).read()
Q={"economy":"economy","industry":"exports","banks":"banks","energy":"power","ports":"port","skills":"jobs","living":"health","env":"environment"}
news=[]
for cat,q in Q.items():
    try:
        root=E.fromstring(get("https://news.google.com/rss/search?"+urllib.parse.urlencode({"q":"Bangladesh "+q+" when:2d","hl":"en-BD","gl":"BD","ceid":"BD:en"})))
        for i in root.findall(".//item")[:5]:
            src=i.findtext("source") or ""
            if src not in ("BSS","PID"):
                news.append({"cat":cat,"title":i.findtext("title"),"url":i.findtext("link"),"src":src,"date":(i.findtext("pubDate") or "")[5:16]})
    except Exception as e: print(cat,e)
WB={"gni":"NY.GNP.PCAP.CD","tax":"GC.TAX.TOTL.GD.ZS","inv":"NE.GDI.TOTL.ZS","infl":"FP.CPI.TOTL.ZG","fdi":"BX.KLT.DINV.WD.GD.ZS","rem":"BX.TRF.PWKR.CD.DT","flp":"SL.TLF.CACT.FE.ZS","life":"SP.DYN.LE00.IN","san":"SH.STA.SMSS.ZS","oop":"SH.XPD.OOPC.CH.ZS","pov":"SI.POV.NAHC","lpi":"LP.LPI.OVRL.XQ","wge":"GOV_WGI_GE.SC"}
data={}
for k,code in WB.items():
    try:
        r=json.loads(get("https://api.worldbank.org/v2/country/BGD/indicator/"+code+"?format=json&mrnev=2"+("&source=3" if code.startswith("GOV") else "")))[1]
        d=1e9 if k=="rem" else 1
        data[k]={"now":round(r[0]["value"]/d,2),"year":int(r[0]["date"]),"prev":round(r[1]["value"]/d,2) if len(r)>1 else None}
    except Exception as e: print(k,e)
cmp={}
for c in ['NY.GNP.PCAP.CD', 'NY.GDP.MKTP.KD.ZG', 'FP.CPI.TOTL.ZG', 'NE.GDI.TOTL.ZS', 'GC.TAX.TOTL.GD.ZS', 'BX.KLT.DINV.WD.GD.ZS', 'NE.EXP.GNFS.ZS', 'SL.UEM.TOTL.ZS', 'SL.TLF.CACT.FE.ZS', 'SI.POV.DDAY', 'SP.DYN.LE00.IN', 'SH.DYN.MORT', 'SH.XPD.OOPC.CH.ZS', 'SH.STA.SMSS.ZS', 'EG.ELC.ACCS.ZS', 'IT.NET.USER.ZS', 'SE.ADT.LITR.ZS', 'EN.ATM.PM25.MC.M3', 'EG.FEC.RNEW.ZS', 'AG.LND.FRST.ZS', 'LP.LPI.OVRL.XQ', 'GOV_WGI_CC.SC', 'GOV_WGI_GE.SC', 'GOV_WGI_PV.SC', 'GOV_WGI_RQ.SC', 'GOV_WGI_RL.SC', 'GOV_WGI_VA.SC']:
    try:
        url="https://api.worldbank.org/v2/country/all/indicator/"+c+"?format=json&mrnev=1&per_page=400"+("&source=3" if c.startswith("GOV") else "")
        cmp[c]={x["country"]["id"]:[round(x["value"],2),x["date"]] for x in json.loads(get(url))[1] if x["value"] is not None}
    except Exception as e: print(c,e)
if cmp: data["_cmp"]=cmp
for name,val in (("news.json",news),("data.json",data)):
    if val or not os.path.exists(name):
        json.dump(val,open(name,"w"),ensure_ascii=False)
