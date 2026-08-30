import streamlit as st
from trace.pipeline import investigate
from trace.ui import render

st.set_page_config(page_title='TRACE Investigation', page_icon='🔎', layout='wide')
st.title('TRACE 🔎')
st.caption('Global public-source investigative intelligence • evidence graph • source independence • scenario forecasting')

if 'watchlist' not in st.session_state:
    st.session_state.watchlist = []

q = st.text_input(
    'Investigate a public figure, company, organization, listed company or topic',
    placeholder='e.g. NVIDIA, a CEO, politician, bank or fraud case',
)
col1, col2, col3 = st.columns(3)
with col1:
    mode = st.selectbox('Mode', ['AUTO', 'PERSON', 'COMPANY', 'SCAM_RISK', 'FUTURE_OUTLOOK', 'DEEP_INVESTIGATION'])
with col2:
    days = st.selectbox('Lookback', [7, 30, 90, 365, 1095], index=2)
with col3:
    limit = st.slider('Sources', 10, 100, 40)

b1, b2, b3 = st.columns([1, 1, 2])
with b1:
    run = st.button('🔎 Investigate', type='primary', use_container_width=True)
with b2:
    if q.strip() and st.button('➕ Add to Watchlist', use_container_width=True):
        if q.strip() not in st.session_state.watchlist:
            st.session_state.watchlist.append(q.strip())
with b3:
    if st.session_state.watchlist:
        st.caption('Watchlist: ' + ', '.join(st.session_state.watchlist))

if run and q.strip():
    with st.spinner('Collecting public evidence → clustering stories → checking independence → mapping relationships → testing contradictions → forecasting scenarios...'):
        try:
            result = investigate(q.strip(), mode, days, limit)
        except Exception as exc:
            st.error('TRACE could not complete this investigation. A source or upstream feed returned data in an unexpected format. Please retry or use a shorter lookback/source count.')
            st.caption(f'Technical detail: {type(exc).__name__}: {exc}')
        else:
            st.session_state.r = result

if 'r' in st.session_state:
    render(st.session_state.r)
else:
    st.info('Start an investigation. TRACE separates facts, allegations, source-backed reporting, inference and unresolved research leads.')
