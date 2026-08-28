import urllib.parse,urllib.request,json,xml.etree.ElementTree as ET,html,re
UA={'User-Agent':'TRACE-Research/1.0'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=20).read()
def gdelt(q,days,limit):
 u='https://api.gdeltproject.org/api/v2/doc/doc?query='+urllib.parse.quote(q)+'&mode=artlist&format=json&maxrecords='+str(limit)+'&timespan='+str(days)+'d&sort=datedesc'
 try:
  d=json.loads(get(u)); return [{'title':html.unescape(x.get('title','')),'url':x.get('url',''),'publisher':x.get('domain',''),'published':x.get('seendate',''),'snippet':'','kind':'news','score':.72} for x in d.get('articles',[])]
 except Exception:return []
def rss(q,limit):
 u='https://news.google.com/rss/search?q='+urllib.parse.quote(q)+'&hl=en&gl=US&ceid=US:en'
 try:
  root=ET.fromstring(get(u)); out=[]
  for x in root.findall('./channel/item')[:limit]: out.append({'title':html.unescape(x.findtext('title','')),'url':x.findtext('link',''),'publisher':'Google News cluster','published':x.findtext('pubDate',''),'snippet':re.sub('<[^>]*>',' ',x.findtext('description','') or ''),'kind':'news','score':.62})
  return out
 except Exception:return []
def collect(q,days,limit):
 out=[]; seen=set()
 for x in gdelt(q,days,limit)+rss(q,limit):
  k=x['title'].lower()
  if x['url'] and k not in seen:seen.add(k);out.append(x)
 return out[:limit]
