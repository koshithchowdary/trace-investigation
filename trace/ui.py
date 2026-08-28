import streamlit as st,pandas as pd
from trace.evidence_pack import build_evidence_pack, provenance, report_html, report_pdf, report_docx

def render(r):
 forecast=getattr(r,'forecast',{})
 a,b,c,d,e=st.columns(5);a.metric('Sources',len(r.sources));b.metric('Events',len(r.events));c.metric('Network signals',len(r.network));d.metric('Risk',str(r.risk.get('score',0))+'/100');e.metric('Future outlook',str(forecast.get('index',0))+'/100')
 st.warning(r.risk.get('disclaimer',''))
 prov=provenance(r)
 with st.expander('📦 Download complete Evidence Pack',expanded=True):
  pack=build_evidence_pack(r)
  x,y,z,w=st.columns(4)
  x.download_button('Download Evidence Pack ZIP',pack,f'TRACE_Evidence_Pack_{r.query.replace(" ","_")}.zip','application/zip',use_container_width=True)
  y.download_button('Download HTML Dossier',report_html(r,prov),f'TRACE_Dossier_{r.query.replace(" ","_")}.html','text/html',use_container_width=True)
  z.download_button('Download PDF Dossier',report_pdf(r,prov),f'TRACE_Dossier_{r.query.replace(" ","_")}.pdf','application/pdf',use_container_width=True)
  w.download_button('Download DOCX Dossier',report_docx(r,prov),f'TRACE_Dossier_{r.query.replace(" ","_")}.docx','application/vnd.openxmlformats-officedocument.wordprocessingml.document',use_container_width=True)
  st.caption('ZIP includes dossier, source register, evidence ledger, timeline, network, contradictions, leads and provenance manifest.')
 tabs=st.tabs(['Brief','Future Outlook','Scam & Risk','Timeline','Evidence','Network','Contradictions','Leads','Source Register'])
 with tabs[0]:
  st.write(f'TRACE collected {len(r.sources)} public-source discovery results for **{r.query}**. Review evidence before reaching conclusions.')
  st.dataframe(pd.DataFrame(r.sources)[['publisher','published','title','kind','score']],use_container_width=True)
 with tabs[1]:
  st.subheader(f"{forecast.get('level','LOW')} future public-risk outlook")
  st.progress(forecast.get('index',0)/100)
  st.caption(f"Confidence: {forecast.get('confidence',0)}% • Momentum: {forecast.get('acceleration',0)}")
  st.info(forecast.get('method',''))
  st.markdown('### Forecast windows')
  st.dataframe(pd.DataFrame(forecast.get('windows',[])),use_container_width=True,hide_index=True)
  st.markdown('### Drivers')
  st.dataframe(pd.DataFrame(forecast.get('drivers',[])),use_container_width=True,hide_index=True)
  st.markdown('### Next checks')
  for x in forecast.get('next_checks',[]): st.markdown('• '+x)
 with tabs[2]:
  st.subheader(f"{r.risk.get('level')} evidence signal");st.progress(r.risk.get('score',0)/100);st.dataframe(pd.DataFrame(r.risk.get('signals',[])),use_container_width=True)
 with tabs[3]:st.dataframe(pd.DataFrame(r.events),use_container_width=True)
 with tabs[4]:st.dataframe(pd.DataFrame(r.claims),use_container_width=True);st.download_button('Export evidence CSV',pd.DataFrame(r.claims).to_csv(index=False),'trace_evidence.csv')
 with tabs[5]:st.dataframe(pd.DataFrame(r.network),use_container_width=True)
 with tabs[6]:st.dataframe(pd.DataFrame(r.contradictions) if r.contradictions else pd.DataFrame([{'status':'No first-pass contradiction pattern detected'}]),use_container_width=True)
 with tabs[7]:
  for x in r.leads:st.markdown(f"**{x['title']}** — {x['why']}")
 with tabs[8]:st.dataframe(pd.DataFrame(prov),use_container_width=True,hide_index=True)
