# TRACE — Final Project Document

## 1. Product
TRACE (Investigative Intelligence Engine) is an evidence-first AI research assistant for public-source investigation of prominent public figures, companies, banks, executives, investors, athletes, entertainers, government/public entities and listed companies.

## 2. Core objective
Turn fragmented public information into a traceable investigation: source discovery → evidence → claims → timeline → relationships → contradictions → risk signals → future observable-development scenarios → downloadable dossier.

## 3. Current capabilities
- Global news discovery using GDELT and Google News RSS.
- Public-web discovery signals for Reddit, X/Twitter, YouTube, Medium and Substack where public feeds/search results are available.
- Entity/topic resolution.
- Historical event/timeline extraction.
- Evidence ledger and source register.
- Entity co-mention network signals.
- Contradiction monitoring.
- Scam/fraud/regulatory research-priority signals.
- Future Outlook for 7/30/90-day observable public developments.
- Source provenance and collection timestamps.
- Evidence Pack ZIP with HTML/PDF/DOCX/CSV/JSON outputs.
- Session watchlist foundation.
- Clear distinction between reported claims, official allegations, rebuttals, inference and unknowns.

## 4. Investigation workflow
1. Resolve entity/topic.
2. Collect public sources.
3. Deduplicate and classify sources.
4. Extract evidence and event signals.
5. Build timeline.
6. Build public relationship signals.
7. Detect contradictions and rebuttals.
8. Score research-priority signals.
9. Generate Future Outlook scenarios.
10. Generate investigation leads.
11. Export a provenance-preserving Evidence Pack.

## 5. Scam/fraud intelligence
TRACE does not declare a person or organization guilty from media coverage. SCAM_RISK is a research-priority layer based on public signals such as fraud/scam reporting, investigations, regulatory warnings, lawsuits, sanctions, corruption, money laundering and related developments. High-impact findings should be verified against primary records.

## 6. Future Intelligence
Future Outlook forecasts likely publicly observable developments rather than criminal intent. Examples include further regulatory scrutiny, litigation, disclosures, rebuttals, media escalation or continued investigation. Forecasts should expose drivers, confidence and verification checks.

## 7. Evidence integrity
A co-mention is not proof of a relationship. A relationship is not proof of causation. An allegation is not a fact. Social media is a lower-weight lead unless independently corroborated. The system should prefer primary records and independent reporting chains.

## 8. Evidence Pack
The downloadable pack contains an executive brief, PDF/DOCX dossier, source register, evidence ledger, timeline, relationship network, contradictions, investigation leads, provenance JSON and manifest.

## 9. Deployment
Streamlit Community Cloud deployment settings:
- Repository: `koshithchowdary/trace-investigation`
- Branch: `main`
- Entrypoint: `app.py`
- Dependencies: root `requirements.txt`

See `docs/DEPLOYMENT.md` for the step-by-step deployment procedure.

## 10. Recommended production upgrades
- Primary-source connectors for regulators, exchanges, courts and company registries.
- Licensed news/social APIs.
- Full article retrieval subject to publisher terms.
- Claim-level extraction and source-independence clustering.
- Persistent PostgreSQL/Neo4j evidence graph.
- Automated watchlists and alerts.
- Human review for high-impact allegations.
- Authentication, workspaces and audit logs.
- Stronger entity resolution and multilingual processing.

## 11. Safety and integrity boundary
TRACE is intended for public-interest research, due diligence and investigative analysis. It should not be used for stalking, doxxing, private-person surveillance or unsupported accusations. Sensitive personal information should not be collected or inferred.
