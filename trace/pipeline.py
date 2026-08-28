from .sources import collect
from .analysis import analyze
from .models import Result
def investigate(q,mode='AUTO',days=90,limit=40):
 query=q if mode!='SCAM_RISK' else '('+q+') (fraud OR scam OR investigation OR corruption OR money laundering OR regulatory warning)'
 s=collect(query,days,limit);c,e,n,x,r,l=analyze(s)
 return Result(q,mode,s,e,c,n,x,r,l)
