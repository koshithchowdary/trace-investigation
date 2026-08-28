from __future__ import annotations

import io, json, zipfile
from datetime import datetime, timezone
from html import escape
import pandas as pd
from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak


def _rows(items):
    return list(items or [])


def provenance(result):
    rows=[]
    for i,s in enumerate(_rows(result.sources),1):
        if hasattr(s,'__dict__'): s=s.__dict__
        rows.append({
            'evidence_id':f'SRC-{i:04d}', 'title':s.get('title',''),
            'url':s.get('url',''), 'publisher':s.get('publisher',''),
            'published':s.get('published',''), 'source_type':s.get('kind',s.get('source_type','news')),
            'discovery_score':s.get('score',s.get('reliability','')),
            'collection_method':'TRACE public-source discovery',
            'collected_at':datetime.now(timezone.utc).isoformat()
        })
    return rows


def report_html(result, prov):
    now=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    parts=[f'''<!doctype html><html><head><meta charset="utf-8"><title>TRACE Evidence Dossier</title>
<style>body{{font-family:Arial;max-width:1000px;margin:auto;padding:32px;line-height:1.5}}table{{border-collapse:collapse;width:100%;font-size:12px}}th,td{{border:1px solid #ccc;padding:7px;vertical-align:top}}th{{background:#eee}}a{{word-break:break-all}}</style></head><body>
<h1>TRACE Evidence & Intelligence Dossier</h1><p><b>Investigation:</b> {escape(result.query)}<br><b>Mode:</b> {escape(result.mode)}<br><b>Generated:</b> {now}<br><b>Sources:</b> {len(prov)}</p>
<h2>Evidence boundary</h2><p>This dossier is a public-source research record. Reported claims, allegations, investigations, rebuttals and AI-generated leads are not automatically established facts. Co-mentions and correlations do not prove causation, control, intent or wrongdoing. Review primary records and linked sources before reaching conclusions.</p>
<h2>Risk assessment</h2><pre>{escape(json.dumps(result.risk or {}, indent=2, default=str))}</pre>
<h2>Timeline</h2><pre>{escape(json.dumps(_rows(result.events), indent=2, default=str))}</pre>
<h2>Claims / evidence ledger</h2><pre>{escape(json.dumps(_rows(result.claims), indent=2, default=str))}</pre>
<h2>Network signals</h2><pre>{escape(json.dumps(_rows(result.network), indent=2, default=str))}</pre>
<h2>Contradictions</h2><pre>{escape(json.dumps(_rows(result.contradictions), indent=2, default=str))}</pre>
<h2>Investigation leads</h2><pre>{escape(json.dumps(_rows(result.leads), indent=2, default=str))}</pre>
<h2>Complete source register</h2><table><tr><th>ID</th><th>Publisher</th><th>Published</th><th>Type</th><th>Title / link</th></tr>''']
    for r in prov:
        parts.append(f"<tr><td>{escape(r['evidence_id'])}</td><td>{escape(str(r['publisher']))}</td><td>{escape(str(r['published']))}</td><td>{escape(str(r['source_type']))}</td><td>{escape(str(r['title']))}<br><a href='{escape(str(r['url']), quote=True)}'>{escape(str(r['url']))}</a></td></tr>")
    return ''.join(parts)+ '</table></body></html>'


def report_docx(result, prov):
    d=Document(); d.add_heading('TRACE Evidence & Intelligence Dossier',0)
    d.add_paragraph(f'Investigation: {result.query}\nMode: {result.mode}\nSources: {len(prov)}')
    d.add_heading('Evidence boundary',1); d.add_paragraph('This report records public-source research. Claims, allegations, investigations, rebuttals and AI-generated leads are not automatically established facts. Review linked primary records before reaching conclusions.')
    for title,data in [('Risk assessment',result.risk),('Timeline',result.events),('Claims / evidence ledger',result.claims),('Network signals',result.network),('Contradictions',result.contradictions),('Investigation leads',result.leads)]:
        d.add_heading(title,1); d.add_paragraph(json.dumps(data or [], indent=2, default=str))
    d.add_heading('Complete source register',1)
    for r in prov:
        d.add_paragraph(f"{r['evidence_id']} | {r['publisher']} | {r['published']}\n{r['title']}\n{r['url']}")
    out=io.BytesIO(); d.save(out); return out.getvalue()


def report_pdf(result, prov):
    out=io.BytesIO(); styles=getSampleStyleSheet(); story=[]
    story += [Paragraph('TRACE Evidence & Intelligence Dossier',styles['Title']), Spacer(1,12), Paragraph(f'Investigation: {escape(result.query)}<br/>Mode: {escape(result.mode)}<br/>Sources: {len(prov)}',styles['BodyText']), Spacer(1,12), Paragraph('Evidence boundary',styles['Heading2']), Paragraph('This dossier records public-source research. Claims, allegations, investigations, rebuttals and AI-generated leads are not automatically established facts. Co-mentions and correlations do not prove causation, control, intent or wrongdoing.',styles['BodyText'])]
    story += [PageBreak(), Paragraph('Complete Source Register',styles['Heading1'])]
    for r in prov:
        text=f"<b>{escape(r['evidence_id'])}</b><br/>{escape(str(r['publisher']))} | {escape(str(r['published']))} | {escape(str(r['source_type']))}<br/>{escape(str(r['title']))}<br/>{escape(str(r['url']))}"
        story += [Paragraph(text,styles['BodyText']), Spacer(1,8)]
    SimpleDocTemplate(out,pagesize=A4).build(story); return out.getvalue()


def build_evidence_pack(result):
    prov=provenance(result); html=report_html(result,prov)
    tables={
        '03_Source_Register.csv':prov,
        '04_Evidence_Ledger.csv':_rows(result.claims),
        '05_Timeline.csv':_rows(result.events),
        '06_Relationship_Network.csv':_rows(result.network),
        '07_Contradictions.csv':_rows(result.contradictions),
        '08_Investigation_Leads.csv':_rows(result.leads)
    }
    manifest={'product':'TRACE','investigation':result.query,'mode':result.mode,'generated_at':datetime.now(timezone.utc).isoformat(),'source_count':len(prov),'integrity_notice':'Public-source research; not a finding of wrongdoing. Verify high-impact claims against primary records.'}
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('01_Executive_Brief.html',html)
        z.writestr('02_Evidence_Dossier.pdf',report_pdf(result,prov))
        z.writestr('02_Evidence_Dossier.docx',report_docx(result,prov))
        for name,rows in tables.items(): z.writestr(name,pd.DataFrame(rows).to_csv(index=False))
        z.writestr('09_Provenance.json',json.dumps(prov,indent=2,default=str))
        z.writestr('manifest.json',json.dumps(manifest,indent=2))
        z.writestr('README.txt','TRACE Evidence Pack\n\nClaim -> evidence -> source -> publisher -> URL -> date -> source type.\nSource links are preserved as collected. Social-media items, when ingested through permitted APIs or public-source connectors, should be labelled by platform/account verification and corroboration status.\n')
    return out.getvalue()
