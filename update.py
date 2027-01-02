import json,os,time,email.utils,urllib.request,urllib.parse,xml.etree.ElementTree as E
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60).read()
def load(n):
    try: return json.load(open(n))
    except Exception: return []
SKIP=("BSS","PID","Bangladesh Sangbad Sangstha")
def fetch(q,days,cat,tag,limit=6):
    url="https://news.google.com/rss/search?"+urllib.parse.urlencode({"q":q+" when:%dd"%days,"hl":"en-BD","gl":"BD","ceid":"BD:en"})
    root=E.fromstring(get(url)); out=[]
    for i in root.findall(".//item"):
        src=i.findtext("source") or ""
        if src in SKIP: continue
        t=i.findtext("title") or ""
        if src and t.endswith(" - "+src): t=t[:-len(src)-3]
        try: d=email.utils.parsedate_to_datetime(i.findtext("pubDate")); ts=d.astimezone().isoformat(); ds=d.strftime("%d %b %Y")
        except Exception: ts=""; ds=""
        out.append({"cat":cat,"tag":tag,"title":t,"url":i.findtext("link"),"src":src,"date":ds,"ts":ts})
        if len(out)>=limit: break
    time.sleep(0.8)
    return out
def run(jobs,fname,keep_days=21):
    old=load(fname); res={}
    for key,cat,tag,q,days in jobs:
        try:
            r=fetch(q,days,cat,tag)
            if r: res[key]=r
        except Exception as e: print(key,e)
    fresh={key for key in res}
    kept=[x for x in old if (x.get("key") or (x.get("tag") or x.get("cat"))) not in fresh]
    new=[]
    for key,items in res.items():
        for x in items: x["key"]=key; new.append(x)
    allx=new+kept; seen=set(); out=[]
    for x in sorted(allx,key=lambda x:x.get("ts",""),reverse=True):
        if x["url"] in seen: continue
        seen.add(x["url"]); out.append(x)
    if out: json.dump(out[:600],open(fname,"w"),ensure_ascii=False)
    elif not os.path.exists(fname): json.dump([],open(fname,"w"))
CATS={"economy":"economy","industry":"exports","banks":"banks","energy":"power","ports":"port","skills":"jobs","living":"health","env":"environment"}
# metric id: (category, query)
TAGS={"gni":("economy","per capita income GDP growth"),"tax":("economy","tax revenue NBR"),"inv":("economy","investment private sector"),"infl":("economy","inflation prices"),
"nong":("industry","non-garment exports"),"elec":("industry","electronics export"),"npl":("banks","defaulted loans banks"),"fdi":("banks","foreign direct investment"),
"nuc":("energy","Rooppur nuclear power"),"sol":("energy","solar power rooftop"),"log":("ports","Chattogram port logistics"),"rem":("skills","remittance"),
"flp":("skills","women employment"),"school":("skills","school education dropout"),"egov":("skills","digital government services"),"pm":("living","Dhaka air pollution"),
"oop":("living","healthcare cost hospital"),"san":("living","sanitation sewage"),"pov":("living","poverty"),"hdi":("living","human development"),"life":("living","life expectancy health"),
"cpi":("banks","corruption"),"wjp":("banks","courts rule of law"),"press":("banks","press freedom journalists"),"gpi":("banks","law and order security"),
"wge":("banks","civil service reform"),"lpi":("ports","customs clearance"),"epi":("env","environment climate pollution")}
jobs=[("cat:"+c,c,"","Bangladesh "+q,2) for c,q in CATS.items()]+[(t,c,t,"Bangladesh "+q,7) for t,(c,q) in TAGS.items()]
run(jobs,"news.json")
run([("pol:general","politics","general","Bangladesh politics",3),("pol:election","politics","election","Bangladesh election parliament",5),("pol:government","politics","government","Bangladesh government minister policy",3),("pol:parties","politics","parties","Bangladesh political parties",5),("pol:foreign","politics","foreign","Bangladesh foreign policy diplomacy",5)],"politics.json")
run([("fg:1","defence","","Forces Goal 2030",30),("fg:2","defence","","Bangladesh army navy air force modernisation",14),("fg:3","defence","","Bangladesh defence procurement aircraft",14)],"forces.json")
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
for name,val in (("data.json",data),):
    if val or not os.path.exists(name):
        json.dump(val,open(name,"w"),ensure_ascii=False)
