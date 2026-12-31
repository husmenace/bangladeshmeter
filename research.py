"""Weekly AI research: looks up newer published figures with web search and writes research.json.
Runs only if the ANTHROPIC_API_KEY secret is set. Every accepted value is range-checked and labelled for verification."""
import json,os,re,urllib.request,datetime
KEY=os.environ.get("ANTHROPIC_API_KEY")
if not KEY:
    print("ANTHROPIC_API_KEY not set; skipping"); raise SystemExit
# id: (what to find, baseline value, baseline date, max allowed value)
M={
"tax":("Bangladesh tax revenue as a percentage of GDP",6.78,"2026-06-30",30),
"npl":("Bangladesh non-performing (defaulted) loans as a percentage of total bank loans",32.8,"2026-06-30",80),
"nong":("Share of Bangladesh goods exports that are not garments (percent)",19.4,"2026-06-30",60),
"elec":("Bangladesh electronics exports in US$ billion, latest financial year",0.206,"2026-06-30",5),
"sol":("Bangladesh installed solar capacity in GW",1.506,"2026-12-01",20),
"nuc":("Bangladesh nuclear power capacity in commercial operation in GW (Rooppur)",0,"2026-12-01",7),
"pm":("Dhaka annual average PM2.5 in micrograms per cubic metre",68,"2025-12-31",300),
"cpi":("Bangladesh Corruption Perceptions Index score out of 100 (Transparency International)",24,"2026-02-01",100),
"wjp":("Bangladesh World Justice Project Rule of Law Index overall score (0 to 1)",0.393,"2026-10-01",1),
"press":("Bangladesh RSF World Press Freedom Index score (0 to 100)",33.05,"2026-05-01",100),
"epi":("Bangladesh Environmental Performance Index score (Yale, 0 to 100)",23.46,"2026-06-01",100),
"egov":("Bangladesh UN E-Government Development Index score (0 to 1)",0.689,"2026-11-01",1),
"gpi":("Bangladesh Global Peace Index overall score (lower is better)",2.226,"2026-06-01",5),
"school":("Bangladesh mean years of schooling (UNDP Human Development Report)",7.1,"2026-12-01",15),
"hdi":("Bangladesh Human Development Index value (UNDP)",0.681,"2026-12-01",1),
}
def ask(q):
    body={"model":"claude-sonnet-5-5","max_tokens":1500,
     "tools":[{"type":"web_search_20250305","name":"web_search","max_uses":5}],
     "messages":[{"role":"user","content":"Today is %s. Find the most recent published value of: %s. Prefer independent or international sources (index publishers, World Bank, IMF, UN, reputable news); use government sources only if nothing else exists. Reply with ONLY a JSON object: {\"value\":number,\"as_of\":\"YYYY-MM-DD\",\"previous\":number or null,\"source_name\":\"...\",\"source_url\":\"https://...\"} or {\"found\":false}. Never guess; use only what the search shows."%(datetime.date.today(),q)}]}
    req=urllib.request.Request("https://api.anthropic.com/v1/messages",json.dumps(body).encode(),{"x-api-key":KEY,"anthropic-version":"2023-06-01","content-type":"application/json"})
    r=json.loads(urllib.request.urlopen(req,timeout=240).read())
    t="".join(b.get("text","") for b in r["content"] if b["type"]=="text")
    m=re.findall(r"\{.*\}",t,re.S)
    return json.loads(m[-1]) if m else {}
out=json.load(open("research.json")) if os.path.exists("research.json") else {}
for k,(q,base,bdate,hi) in M.items():
    try:
        r=ask(q)
        v=float(r["value"]); d=r["as_of"]; u=r.get("source_url","")
        ok=(d>bdate or k in out and d>out[k].get("date","")) and 0<=v<=hi and u.startswith("https://")
        if base>0: ok=ok and 0.5*base<=v<=1.6*base
        if ok:
            out[k]={"now":v,"prev":r.get("previous"),"year":int(d[:4]),"date":d,"asof":"AI research, verify: %s (%s)"%(r.get("source_name","source"),d),"url":u}
            print("updated",k,v,d)
        else: print("kept",k)
    except Exception as e: print("skip",k,e)
json.dump(out,open("research.json","w"),ensure_ascii=False,indent=1)
