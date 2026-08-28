from .sources import collect
from .analysis import analyze
from .models import Result
from .forecast import build_forecast

def investigate(q,mode='AUTO',days=90,limit=40):
    query=q if mode!='SCAM_RISK' else '('+q+') (fraud OR scam OR ponzi OR investigation OR corruption OR "money laundering" OR bribery OR lawsuit OR regulator OR warning OR sanction)'
    s=collect(query,days,limit)
    c,e,n,x,r,l=analyze(s)
    result=Result(q,mode,s,e,c,n,x,r,l)
    result.forecast=build_forecast(result)
    return result
