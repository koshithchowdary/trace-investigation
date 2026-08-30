from collections import Counter
from datetime import datetime, timezone

RISK_WORDS = {'fraud':8,'scam':8,'ponzi':10,'money laundering':9,'bribery':9,'corruption':8,'investigation':6,'probe':6,'charged':10,'indicted':10,'lawsuit':5,'fine':5,'penalty':5,'warning':5,'sanction':8,'arrest':8,'resigned':4,'restatement':6,'accounting':4,'default':7}

def _text(s):
    if isinstance(s, dict):
        title = s.get('title') or ''
        snippet = s.get('snippet') or ''
    else:
        title = getattr(s, 'title', '') or ''
        snippet = getattr(s, 'snippet', '') or ''
    return (str(title) + ' ' + str(snippet)).lower()

def _date(s):
    raw=(s.get('published','') if isinstance(s, dict) else getattr(s,'published','')) or ''
    for fmt in ('%Y%m%d%H%M%S','%a, %d %b %Y %H:%M:%S %Z'):
        try: return datetime.strptime(str(raw),fmt).replace(tzinfo=timezone.utc)
        except Exception: pass
    return None

def _kind(s):
    if isinstance(s, dict):
        return s.get('kind') or 'unknown'
    return getattr(s,'kind','unknown') or 'unknown'

def build_forecast(result):
    sources=list(getattr(result, 'sources', None) or [])
    counts=Counter()
    for s in sources:
        t=_text(s)
        for k in RISK_WORDS:
            if k in t: counts[k]+=1
    dated=sorted([(_date(s),s) for s in sources if _date(s)],key=lambda x:x[0])
    third=max(1,len(dated)//3)
    recent=dated[-third:] if dated else []; older=dated[:third] if dated else []
    rh=sum(any(k in _text(s) for k in RISK_WORDS) for _,s in recent)
    oh=sum(any(k in _text(s) for k in RISK_WORDS) for _,s in older)
    acceleration=max(-1.0,min(1.0,rh/max(1,len(recent))-oh/max(1,len(older))))
    diversity=min(1.0,len({_kind(s) for s in sources})/5)
    network=min(1.0,len(getattr(result, 'network', None) or [])/20)
    contradiction=min(1.0,len(getattr(result, 'contradictions', None) or [])/5)
    risk=getattr(result, 'risk', None) or {}
    base=float(risk.get('score',0) or 0)/100 if isinstance(risk, dict) else 0.0
    confidence=min(.92,.35+.25*diversity+.20*min(1,len(sources)/30)+.20*abs(acceleration))
    index=max(0,min(100,100*(.55*base+.25*max(0,acceleration)+.12*network+.08*(1-contradiction))))
    level='HIGH' if index>=65 else 'ELEVATED' if index>=35 else 'LOW'
    if index>=65: next_move='Higher probability of additional public scrutiny, regulatory/legal developments, rebuttals, or material disclosures.'
    elif index>=35: next_move='Possible escalation in media scrutiny, formal responses, investigations, or additional disclosures if the signal persists.'
    else: next_move='No strong evidence-based escalation signal; continue monitoring for new primary-source developments.'
    drivers=[{'signal':k,'mentions':n,'interpretation':'Repeated public reporting signal; requires corroboration.'} for k,n in counts.most_common(8)]
    if acceleration>.15: drivers.append({'signal':'rising momentum','mentions':round(acceleration,2),'interpretation':'Risk-related coverage is denser in the recent sample than the older sample.'})
    return {'index':round(index),'level':level,'confidence':round(confidence*100),'acceleration':round(acceleration,3),'method':'Evidence-trend forecast using recent signal intensity, source diversity, network activity and contradiction adjustment. This forecasts public-risk developments, not guilt or future criminal conduct.','drivers':drivers,'windows':[{'window':'7 days','outlook':'Monitor breaking developments, official statements, filings and corrections.'},{'window':'30 days','outlook':next_move},{'window':'90 days','outlook':'If the pattern persists, the evidence base may materially change the assessment; if it fades, downgrade the signal.'}],'next_checks':['Verify high-impact claims against primary regulator, court, exchange or company documents.','Check whether apparently independent outlets trace to the same original report.','Monitor public statements and rebuttals for changes in the factual record.','Re-run after new material events appear.']}
