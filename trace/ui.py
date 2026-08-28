import streamlit as st
import pandas as pd
from trace.evidence_pack import build_evidence_pack, provenance, report_html, report_pdf, report_docx

def render(r):
    forecast=getattr(r,'forecast',{})
    a,b,c,d,e=st.columns(5)
    a.metric('Sources',len(r.sources)); b.metric('Events',len(r.events)); c.metric('Network',len(r.network)); d.metric('Risk',str(r.risk.get('score',0))+'/100'); e.metric('Future outlook',str(forecast.get('index',0))+'/100')
    st.warning(r.risk.get('disclaimer',''))
    prov=provenance(r)
    with st.expander('📦 Download complete Evidence Pack',expanded=True):
        pack=build_evidence_pack(r)
        x,y,z,w=st.columns(4)
        safe=r.query.replace(' ','_')[:70]
        x.download_button('Download Evidence Pack ZIP',pack,f'TRACE_Evidence_Pack_{safe}.zip','application/zip',use_container_width=True)
        y.download_button('Download HTML Dossier',report_html(r,prov),f'TRACE_Dossier_{safe}.html','text/html',use_container_width=True)
        z.download_button('Download PDF Dossier',report_pdf(r,prov),f'TRACE_Dossier_{safe}.pdf','application/pdf',use_container_width=True)
        w.download_button('Download DOCX Dossier',report_docx(r,prov),f'TRACE_Dossier_{safe}.docx','application/vnd.openxmlformats-officedocument.wordprocessingml.document',use_container_width=True)
        st.caption('ZIP preserves the investigation trail: sources, claims, evidence strength, timeline, network, source clusters, contradictions, leads, forecast and provenance manifest.')

    tabs=st.tabs(['Brief','Future Intelligence','Scam & Risk','Evidence Graph','Source Independence','Timeline','Evidence','Contradictions','Deep Investigation','Source Register'])
    with tabs[0]:
        st.subheader('Executive brief')
        st.write(f'TRACE collected {len(r.sources)} public-source discovery results for **{r.query}**. Review cited evidence before reaching conclusions.')
        st.dataframe(pd.DataFrame(r.sources)[['publisher','published','title','kind','score']],use_container_width=True,hide_index=True)
    with tabs[1]:
        st.subheader(f"{forecast.get('level','LOW')} future public-risk outlook")
        st.progress(min(1,forecast.get('index',0)/100))
        st.caption(f"Confidence: {forecast.get('confidence',0)}% • Signal momentum: {forecast.get('acceleration','N/A')}")
        st.info(forecast.get('method',''))
        st.markdown('### Scenario forecast')
        st.dataframe(pd.DataFrame(forecast.get('scenarios',[])),use_container_width=True,hide_index=True)
        st.markdown('### Forecast drivers')
        st.dataframe(pd.DataFrame(forecast.get('drivers',[])),use_container_width=True,hide_index=True)
        st.markdown('### What changed?')
        st.json(getattr(r,'change_report',{}))
        st.markdown('### Next checks')
        for item in forecast.get('next_checks',[]): st.markdown('• '+item)
    with tabs[2]:
        st.subheader(f"{r.risk.get('level')} evidence signal")
        st.progress(r.risk.get('score',0)/100)
        st.dataframe(pd.DataFrame(r.risk.get('signals',[])),use_container_width=True,hide_index=True)
    with tabs[3]:
        st.subheader('Relationship signals')
        st.caption('Co-mentions are public-source leads, not proof of control, causation or wrongdoing.')
        df=pd.DataFrame(r.network)
        st.dataframe(df,use_container_width=True,hide_index=True)
        if not df.empty:
            pick=st.selectbox('Connection to investigate',df['entity'].tolist())
            if st.button('Investigate this connection'):
                st.session_state.r=investigate_connection=r
                st.info(f'Research query prepared: {r.query} + {pick}. Run a new investigation with that combined query to verify the connection.')
    with tabs[4]:
        clusters=pd.DataFrame(getattr(r,'source_clusters',[]))
        st.dataframe(clusters,use_container_width=True,hide_index=True)
        st.caption('Clusters estimate repeated/copy coverage. Independent domains improve, but do not prove, corroboration.')
    with tabs[5]: st.dataframe(pd.DataFrame(r.events),use_container_width=True,hide_index=True)
    with tabs[6]:
        st.dataframe(pd.DataFrame(getattr(r,'evidence_strength',r.claims)),use_container_width=True,hide_index=True)
        st.download_button('Export evidence CSV',pd.DataFrame(r.claims).to_csv(index=False),'trace_evidence.csv','text/csv')
    with tabs[7]: st.dataframe(pd.DataFrame(r.contradictions) if r.contradictions else pd.DataFrame([{'status':'No first-pass contradiction pattern detected'}]),use_container_width=True,hide_index=True)
    with tabs[8]:
        for item in getattr(r,'investigation_plan',[]): st.markdown(f"**{item['step']}. {item['action']}** — {item['why']}")
        st.markdown('### Existing investigation leads')
        for item in r.leads: st.markdown(f"**{item['title']}** — {item['why']}")
    with tabs[9]: st.dataframe(pd.DataFrame(prov),use_container_width=True,hide_index=True)
