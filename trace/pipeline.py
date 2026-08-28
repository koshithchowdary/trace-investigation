from .sources import collect
from .analysis import analyze
from .models import Result
from .forecast import build_forecast
from .intelligence import cluster_sources,evidence_strength,build_network,change_report,scenario_forecast,deep_investigation_plan

def investigate(q,mode='AUTO',days=90,limit=40):
    base=q
    if mode=='SCAM_RISK':
        query=f'({q}) (fraud OR scam OR ponzi OR investigation OR corruption OR "money laundering" OR bribery OR lawsuit OR regulator OR warning OR sanction OR "financial misconduct")'
    elif mode=='FUTURE_OUTLOOK':
        query=f'({q}) (latest OR recent OR investigation OR regulation OR lawsuit OR funding OR acquisition OR resignation OR announcement OR risk OR controversy)'
    else:
        query=q
    s=collect(query,days,limit)
    c,e,n,x,r,l=analyze(s)
    result=Result(base,mode,s,e,c,n,x,r,l)
    result.source_clusters=cluster_sources(s)
    result.evidence_strength=evidence_strength(c,s)
    result.network=build_network(s,base)
    result.change_report=change_report(s)
    result.forecast=build_forecast(result)
    # Replace/augment the original forecast with transparent scenario forecasting.
    result.forecast.update(scenario_forecast(result))
    result.investigation_plan=deep_investigation_plan(result)
    return result
