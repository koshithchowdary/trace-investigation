# TRACE Investigation

Evidence-first AI research assistant for prominent public figures, companies, organizations and scam/fraud topics.

## Features
- Global news discovery via GDELT + Google News RSS
- Historical timeline extraction
- Evidence ledger and CSV export
- Entity co-mention network signals
- Contradiction monitor
- Scam/fraud/regulatory risk signal engine
- Clear separation of reported claims, allegations, rebuttals and inference

## Scam Intelligence
`SCAM_RISK` expands a search into fraud/scam/investigation/corruption/money-laundering/regulatory-warning signals. The score is a **research-priority indicator**, not a declaration of guilt or a prediction that someone will commit fraud.

For production, add official regulator adapters (SEC, FCA, RBI, SEBI, ED, CBI, Europol/Interpol and jurisdiction-specific court/registry feeds), claim-level extraction, source-independence clustering, persistent graph storage and human review for high-impact allegations.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Architecture
User → Entity/Topic → Global discovery → Evidence ledger → Timeline → Network → Contradiction checks → Risk signals → Investigator leads.
