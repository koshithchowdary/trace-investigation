import streamlit as st
from trace.pipeline import investigate
from trace.ui import render
st.set_page_config(page_title='TRACE Investigation', page_icon='🔎', layout='wide')
st.title('TRACE 🔎')
st.caption('Global public-source investigative intelligence • evidence-first • live monitoring • future outlook')
q=st.text_input('Investigate a public figure, company, organization or scam topic')
col1,col2,col3=st.columns(3)
with col1: mode=st.selectbox('Mode',['AUTO','PERSON','COMPANY','SCAM_RISK','FUTURE_OUTLOOK'])
with col2: days=st.selectbox('Lookback',[7,30,90,365],index=2)
with col3: limit=st.slider('Sources',10,100,40)
if st.button('Investigate',type='primary') and q.strip():
    with st.spinner('Collecting public evidence, social/web signals, clustering stories and forecasting the next likely public developments...'):
        st.session_state.r=investigate(q,mode,days,limit)
if 'r' in st.session_state: render(st.session_state.r)
