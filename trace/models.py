from dataclasses import dataclass,field

@dataclass
class Source:
    title:str; url:str; publisher:str=''; published:str=''; snippet:str=''; kind:str='news'; score:float=.6

@dataclass
class Result:
    query:str
    mode:str
    sources:list=field(default_factory=list)
    events:list=field(default_factory=list)
    claims:list=field(default_factory=list)
    network:list=field(default_factory=list)
    contradictions:list=field(default_factory=list)
    risk:dict=field(default_factory=dict)
    leads:list=field(default_factory=list)
    forecast:dict=field(default_factory=dict)
    source_clusters:list=field(default_factory=list)
    evidence_strength:list=field(default_factory=list)
    investigation_plan:list=field(default_factory=list)
    change_report:dict=field(default_factory=dict)
