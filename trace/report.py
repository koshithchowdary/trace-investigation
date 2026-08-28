from io import BytesIO
from datetime import datetime, timezone
from xml.sax.saxutils import escape

def _rows(items, fields):
    body=[]
    for item in items or []:
        cells=[]
        for field in fields:
            value=getattr(item,field,'') if not isinstance(item,dict) else item.get(field,'')
            cells.append('<td>'+escape(str(value or ''))+'</td>')
        body.append('<tr>'+''.join(cells)+'</tr>')
    return ''.join(body) or '<tr><td colspan="99">No evidence collected.</td></tr>'

def build_html(r):
    generated=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    source_rows=''.join('<tr><td>'+str(i+1)+'</td><td>'+escape(s.publisher or '')+'</td><td>'+escape(s.published or '')+'</td><td>'+escape(s.title or '')+'</td><td><a href="'+escape(s.url or '', {'"':'&quot;'})+'">'+escape(s.url or '')+'</a></td></tr>' for i,s in enumerate(r.sources)) or '<tr><td colspan="5">No sources collected.</td></tr>'
    risk_rows=_rows(r.risk.get('signals',[]),['signal','count','weight'])
    event_rows=_rows(r.events, ['date','title','description'])
    claim_rows=_rows(r.claims, ['claim','status','confidence','source'])
    network_rows=_rows(r.network, ['from','to','weight'])
    contradiction_rows=_rows(r.contradictions, ['issue','assessment'])
    lead_rows=_rows(r.leads, ['title','why','confidence'])
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>TRACE Evidence Dossier - {escape(r.query)}</title><style>body{{font-family:Arial,sans-serif;line-height:1.45;margin:34px;color:#111}}h1{{font-size:30px;border-bottom:3px solid #111;padding-bottom:10px}}h2{{margin-top:28px;border-bottom:1px solid #bbb;padding-bottom:5px}}table{{width:100%;border-collapse:collapse;font-size:11px;word-break:break-word}}th,td{{border:1px solid #bbb;padding:6px;vertical-align:top}}th{{background:#eee;text-align:left}}.meta{{color:#555}}.notice{{border-left:4px solid #555;padding:10px;background:#f4f4f4}}a{{color:#0645ad}}</style></head><body><h1>TRACE — Evidence & Intelligence Dossier</h1><p class="meta"><b>Investigation:</b> {escape(r.query)}<br><b>Mode:</b> {escape(r.mode)}<br><b>Generated:</b> {generated}<br><b>Sources collected:</b> {len(r.sources)}</p><div class="notice"><b>Evidence boundary:</b> This dossier is a public-source research record. It separates discovery signals, reported claims and investigation leads. A source, allegation, co-mention or AI-generated pattern is not proof of wrongdoing. Verify high-impact conclusions against primary records and current authoritative sources.</div><h2>1. Executive Evidence Summary</h2><p>TRACE collected {len(r.sources)} public-source results, extracted {len(r.events)} event signals and {len(r.claims)} evidence claims.</p><h2>2. Risk & Scam Signals</h2><p><b>Signal level:</b> {escape(str(r.risk.get('level','N/A')))} &nbsp; <b>Score:</b> {escape(str(r.risk.get('score',0)))}/100</p><p>{escape(str(r.risk.get('disclaimer','')))}</p><table><tr><th>Signal</th><th>Count</th><th>Weight</th></tr>{risk_rows}</table><h2>3. Timeline</h2><table><tr><th>Date</th><th>Event</th><th>Description</th></tr>{event_rows}</table><h2>4. Evidence Ledger</h2><table><tr><th>Claim</th><th>Status</th><th>Confidence</th><th>Source</th></tr>{claim_rows}</table><h2>5. Relationship & Network Signals</h2><table><tr><th>From</th><th>To</th><th>Weight</th></tr>{network_rows}</table><h2>6. Contradictions & Counter-Narratives</h2><table><tr><th>Issue</th><th>Assessment</th></tr>{contradiction_rows}</table><h2>7. Investigation Leads</h2><table><tr><th>Lead</th><th>Why it matters</th><th>Confidence</th></tr>{lead_rows}</table><h2>8. Complete Source Register</h2><p>This register preserves the evidence trail and clickable source links collected during this investigation.</p><table><tr><th>#</th><th>Publisher</th><th>Published</th><th>Headline</th><th>Source link</th></tr>{source_rows}</table></body></html>'''

def build_docx(r):
    from docx import Document
    doc=Document(); doc.add_heading('TRACE — Evidence & Intelligence Dossier',0)
    doc.add_paragraph(f'Investigation: {r.query}\nMode: {r.mode}\nGenerated: {datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}')
    doc.add_heading('Evidence boundary',1); doc.add_paragraph('This dossier is a public-source research record. Allegations, co-mentions and AI-generated patterns are not proof of wrongdoing. Verify high-impact conclusions against primary records.')
    doc.add_heading('Complete Source Register',1)
    for i,s in enumerate(r.sources,1): doc.add_paragraph(f'{i}. {s.title}\nPublisher: {s.publisher}\nPublished: {s.published}\n{s.url}')
    for title,items,fields in [('Timeline',r.events,['date','title','description']),('Evidence Ledger',r.claims,['claim','status','confidence','source']),('Network Signals',r.network,['from','to','weight']),('Contradictions',r.contradictions,['issue','assessment']),('Investigation Leads',r.leads,['title','why','confidence'])]:
        doc.add_heading(title,1)
        for item in items or []: doc.add_paragraph('\n'.join(f'{f}: {(item.get(f,"") if isinstance(item,dict) else getattr(item,f,""))}' for f in fields))
    out=BytesIO(); doc.save(out); return out.getvalue()

def build_pdf(r):
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib.units import inch
    out=BytesIO(); styles=getSampleStyleSheet(); story=[]
    story += [Paragraph('TRACE — Evidence & Intelligence Dossier',styles['Title']), Paragraph(f'Investigation: {escape(r.query)}<br/>Mode: {escape(r.mode)}<br/>Generated: {datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}',styles['BodyText']), Spacer(1,12), Paragraph('Evidence boundary: This report is a public-source research record. Allegations, co-mentions and AI-generated patterns are not proof of wrongdoing.',styles['BodyText']), Spacer(1,12)]
    sections=[('Complete Source Register',[f'{i+1}. {s.title}<br/>Publisher: {s.publisher}<br/>Published: {s.published}<br/>Link: {s.url}' for i,s in enumerate(r.sources)]),('Timeline',[str(x) for x in r.events]),('Evidence Ledger',[str(x) for x in r.claims]),('Network Signals',[str(x) for x in r.network]),('Contradictions',[str(x) for x in r.contradictions]),('Investigation Leads',[str(x) for x in r.leads])]
    for title,rows in sections:
        story += [Paragraph(title,styles['Heading1'])]
        for row in rows: story += [Paragraph(escape(row).replace('\n','<br/>'),styles['BodyText']),Spacer(1,5)]
    SimpleDocTemplate(out,pagesize=A4,rightMargin=36,leftMargin=36,topMargin=36,bottomMargin=36).build(story); return out.getvalue()
