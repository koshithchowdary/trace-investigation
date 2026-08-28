import re
RISK={'fraud':8,'scam':8,'ponzi':10,'money laundering':9,'bribery':9,'corruption':8,'probe':5,'investigation':5,'charged':9,'indicted':10,'lawsuit':4,'fine':4,'penalty':4,'warning':4,'arrest':8,'sanction':8,'denied':-2}
def analyze(src):
 claims=[]; events=[]; names={}; risk={'score':0,'level':'LOW','signals':[],'disclaimer':'Risk is an evidence-ranking signal, not a finding of guilt or a prediction that an entity will commit fraud.'}
 pos=neg=0
 for s in src:
  t=(s['title']+' '+s.get('snippet','')).lower(); claims.append({'text':s['title'],'url':s['url'],'status':'reported','confidence':s['score']})
  if any(k in t for k in ['acquired','appointed','resigned','investigation','probe','charged','fine','lawsuit','funding','merger']):events.append({'date':s['published'],'title':s['title'],'url':s['url']})
  for k,v in RISK.items():
   if k in t:
    if v>0: pos+=v;risk['signals'].append({'signal':k,'source':s['url'],'weight':v})
    else: neg+=abs(v)
  for n in re.findall(r'\b[A-Z][A-Za-z&.-]+(?:\s+[A-Z][A-Za-z&.-]+){1,3}\b',s['title']): names[n]=names.get(n,0)+1
 risk['score']=min(100,max(0,round((pos-neg*.25)/max(1,len(src))*100)))
 risk['level']='HIGH' if risk['score']>=60 else 'ELEVATED' if risk['score']>=30 else 'LOW'
 net=sorted(({'entity':k,'co_mentions':v} for k,v in names.items()),key=lambda x:-x['co_mentions'])[:25]
 contradictions=[]
 if any('denied' in (s['title']+' '+s.get('snippet','')).lower() for s in src) and pos: contradictions=[{'issue':'Adverse reporting and denial/rebuttal signals both appear','action':'Open primary documents and compare chronology before drawing conclusions.'}]
 leads=[{'title':'Verify primary records','why':'Use regulator, court, exchange and official documents for high-impact claims.'},{'title':'Trace source independence','why':'Many outlets may be repeating one original report.'},{'title':'Follow repeated entities','why':'Repeated co-mentions are leads, not proof of hidden control or wrongdoing.'}]
 return claims,events,net,contradictions,risk,leads
