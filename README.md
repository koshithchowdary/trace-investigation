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
- Complete downloadable **Evidence Pack ZIP**
- Clickable HTML, PDF and DOCX evidence dossiers
- Source register with publisher, URL, publication date, source type and collection timestamp
- Provenance manifest linking the investigation output back to collected evidence

## Evidence Pack
Every completed investigation can generate a ZIP containing:

```text
TRACE_Evidence_Pack/
├── 01_Executive_Brief.html
├── 02_Evidence_Dossier.pdf
├── 02_Evidence_Dossier.docx
├── 03_Source_Register.csv
├── 04_Evidence_Ledger.csv
├── 05_Timeline.csv
├── 06_Relationship_Network.csv
├── 07_Contradictions.csv
├── 08_Investigation_Leads.csv
├── 09_Provenance.json
├── manifest.json
└── README.txt
```

The evidence boundary is explicit: public reporting, allegations, investigations, rebuttals and AI-generated leads are not automatically established facts. Co-mentions and correlations do not prove causation, control, intent or wrongdoing.

Social-media evidence is supported by the provenance model through source type. Production connectors should add platform, public account URL, verification status, timestamp and corroboration fields, using permitted APIs or lawful public-source integrations.

## Scam Intelligence
`SCAM_RISK` expands a search into fraud/scam/investigation/corruption/money-laundering/regulatory-warning signals. The score is a **research-priority indicator**, not a declaration of guilt or a prediction that someone will commit fraud.

For production, add official regulator adapters (SEC, FCA, RBI, SEBI, ED, CBI, Europol/Interpol and jurisdiction-specific court/registry feeds), claim-level extraction, source-independence clustering, persistent graph storage and human review for high-impact allegations.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Architecture
User → Entity/Topic → Global discovery → Evidence ledger → Timeline → Network → Contradiction checks → Risk signals → Investigator leads → Evidence Pack + provenance.
