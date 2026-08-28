import re
from collections import Counter
from urllib.parse import urlparse

PRIMARY_DOMAINS={'sec.gov','justice.gov','fca.org.uk','gov.uk','sebi.gov.in','rbi.org.in','mca.gov.in','europa.eu','ftc.gov','cftc.gov','finra.org'}
SOCIAL_HOSTS={'x.com','twitter.com','reddit.com','youtube.com','youtu.be','facebook.com','instagram.com','tiktok.com','linkedin.com'}

def _domain(url):
    try:return urlparse(url).netloc.lower().removeprefix('www.')
    except Exception:return ''

def source_class(kind,url):
    d=_domain(url)
    if d in PRIMARY_DOMAINS or any(d.endswith('.'+x) for x in PRIMARY_DOMAINS): return 'PRIMARY/OFFICIAL'
    if d in SOCIAL_HOSTS or any(d.endswith('.'+x) for x in SOCIAL_HOSTS): return 'SOCIAL/COMMUNITY'
    if kind in {'blog','opinion'}: return 'BLOG/OPINION'
    return 'MEDIA'

def _title_key(title):
    words=re.findall(r'[a-z0-9]{4,}',title.lower())
    stop={'about','after','before','could','would','their','there','which','what','from','into','with','that','this','says','said'}
    return frozenset(w for w in words if w not in stop)

def cluster_sources(sources):
    clusters=[]
    for i,s in enumerate(sources):
        key=_title_key(s['title']); placed=False
        for c in clusters:
            overlap=len(key & c['key'])/max(1,len(key | c['key']))
            if overlap>=.45:
                c['source_indexes'].append(i); c['key']|=key; placed=True; break
        if not placed: clusters.append({'key':key,'source_indexes':[i]})
    out=[]
    for n,c in enumerate(clusters,1):
        items=[sources[i] for i in c['source_indexes']]; domains={_domain(x['url']) for x in items}
        out.append({'cluster_id':f'SC-{n:03d}','articles':len(items),'distinct_domains':len(domains),'independence':'HIGH' if len(domains)>=3 else 'MEDIUM' if len(domains)==2 else 'LOW','titles':[x['title'] for x in items[:4]]})
    return sorted(out,key=lambda x:-x['articles'])

def evidence_strength(claims,sources):
    rows=[]
    for i,c in enumerate(claims,1):
        url=c.get('url',''); s=next((x for x in sources if x.get('url')==url),{}); cls=source_class(s.get('kind','news'),url)
        base=float(c.get('confidence',.5))*60; bonus=30 if cls=='PRIMARY/OFFICIAL' else 18 if cls=='MEDIA' else 6
        rows.append({'claim_id':f'C-{i:03d}','claim':c.get('text',''),'evidence_strength':min(100,round(base+bonus)),'source_class':cls,'status':c.get('status','reported'),'verification_note':'Research strength only; inspect the cited source and primary record.'})
    return rows

def build_network(sources,query):
    counts=Counter()
    for s in sources:
        names=re.findall(r'\b[A-Z][A-Za-z0-9&.-]+(?:\s+[A-Z][A-Za-z0-9&.-]+){1,3}\b',s.get('title',''))
        for n in set(x.strip(' .,') for x in names):
            if len(n)>2 and n.lower()!=query.lower() and n not in {'The Company','The Government'}: counts[n]+=1
    return [{'entity':n,'co_mentions':c,'relationship_status':'PUBLIC CO-MENTION','investigate_next':f'{query} + {n}'} for n,c in counts.most_common(30)]

def change_report(sources):
    if not sources:return {'direction':'NO_DATA','recent_signals':0,'older_signals':0,'change_pct':0}
    ordered=sorted(sources,key=lambda s:s.get('published',''),reverse=True); mid=max(1,len(ordered)//2); recent,older=ordered[:mid],ordered[mid:]
    terms=('fraud','scam','investigation','probe','lawsuit','regulator','fine','sanction','warning','resigned','charged')
    sig=lambda xs:sum(1 for s in xs if any(t in (s.get('title','')+' '+s.get('snippet','')).lower() for t in terms))
    a,b=sig(recent),sig(older); pct=round((a-b)/max(1,b)*100)
    return {'direction':'RISING' if a>b else 'FALLING' if a<b else 'STABLE','recent_signals':a,'older_signals':b,'change_pct':pct}

def scenario_forecast(result):
    risk=result.risk if hasattr(result,'risk') else {}; change=change_report(result.sources); score=int(risk.get('score',0)); momentum=change['change_pct']
    base=max(10,min(90,score+(15 if momentum>50 else 8 if momentum>0 else -5 if momentum<0 else 0))); level='HIGH' if base>=65 else 'ELEVATED' if base>=40 else 'LOW'
    scenarios=[]
    if base>=40:
        scenarios += [{'scenario':'Further public scrutiny / regulatory attention','probability':min(85,base+8),'horizon':'7–30 days','basis':'Current adverse-signal level and/or rising signal momentum.'},{'scenario':'New legal, corporate or public disclosure','probability':min(78,base),'horizon':'30–90 days','basis':'Recent event density creates a measurable monitoring lead.'}]
    scenarios.append({'scenario':'Signal stabilizes or fades','probability':max(15,100-base),'horizon':'30–90 days','basis':'Possible if corroboration does not increase.'})
    return {'index':base,'level':level,'confidence':min(90,50+len(result.sources)),'acceleration':change['direction'],'change':change,'scenarios':scenarios,'drivers':[{'driver':'Evidence/risk score','value':score},{'driver':'Signal momentum %','value':momentum},{'driver':'Source count','value':len(result.sources)}],'method':'Scenario forecast from observable public-source signal momentum. Not a prediction of criminal intent or a finding of wrongdoing.','next_checks':['Verify strongest claims against primary records.','Check whether new reports are independent or copied.','Re-run after material new disclosures.']}

def deep_investigation_plan(result):
    return [{'step':1,'action':'Resolve the entity','why':'Confirm aliases, corporate names and similarly named entities.'},{'step':2,'action':'Cluster reporting','why':'Separate independent reporting from repeated coverage.'},{'step':3,'action':'Verify high-impact claims','why':'Prioritize official filings, regulator notices, court records and company statements.'},{'step':4,'action':'Trace strongest public relationships','why':'Repeated co-mentions are leads, not proof of hidden control or wrongdoing.'},{'step':5,'action':'Test contradictions','why':'Search denials, corrections, rebuttals and later developments.'},{'step':6,'action':'Forecast scenarios','why':'Use observable signal changes to decide what to monitor next.'}]
