import streamlit as st,pandas as pd
def render(r):
 a,b,c,d=st.columns(4);a.metric('Sources',len(r.sources));b.metric('Events',len(r.events));c.metric('Network signals',len(r.network));d.metric('Risk',str(r.risk.get('score',0))+'/100')
 st.warning(r.risk.get('disclaimer',''))
 tabs=st.tabs(['Brief','Scam & Risk','Timeline','Evidence','Network','Contradictions','Leads'])
 with tabs[0]: st.write(f'TRACE collected {len(r.sources)} public-source discovery results for **{r.query}**. Review evidence before reaching conclusions.');st.dataframe(pd.DataFrame(r.sources)[['publisher','published','title','score']],use_container_width=True)
 with tabs[1]:
  st.subheader(f"{r.risk.get('level')} evidence signal");st.progress(r.risk.get('score',0));st.dataframe(pd.DataFrame(r.risk.get('signals',[])),use_container_width=True)
 with tabs[2]:st.dataframe(pd.DataFrame(r.events),use_container_width=True)
 with tabs[3]:st.dataframe(pd.DataFrame(r.claims),use_container_width=True);st.download_button('Export evidence CSV',pd.DataFrame(r.claims).to_csv(index=False),'trace_evidence.csv')
 with tabs[4]:st.dataframe(pd.DataFrame(r.network),use_container_width=True)
 with tabs[5]:st.dataframe(pd.DataFrame(r.contradictions) if r.contradictions else pd.DataFrame([{'status':'No first-pass contradiction pattern detected'}]),use_container_width=True)
 with tabs[6]:
  for x in r.leads:st.markdown(f"**{x['title']}** — {x['why']}")
