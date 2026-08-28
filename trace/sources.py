import urllib.parse,urllib.request,json,xml.etree.ElementTree as ET,html,re
UA={'User-Agent':'TRACE-Research/1.0'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=20).read()
def gdelt(q,days,limit):
 u='https://api.gdeltproject.org/api/v2/doc/doc?query='+urllib.parse.quote(q)+'&mode=artlist&format=json&maxrecords='+str(limit)+'&timespan='+str(days)+'d&sort=datedesc'
 try:
  d=json.loads(get(u)); return [{'title':html.unescape(x.get('title','')),'url':x.get('url',''),'publisher':x.get('domain',''),'published':x.get('seendate',''),'snippet':'','kind':'news','score':.72} for x in d.get('articles',[])]
 except Exception:return []
def rss(q,limit,kind='news'):
 u='https://news.google.com/rss/search?q='+urllib.parse.quote(q)+'&hl=en&gl=US&ceid=US:en'
 try:
  root=ET.fromstring(get(u)); out=[]
  for x in root.findall('./channel/item')[:limit]: out.append({'title':html.unescape(x.findtext('title','')),'url':x.findtext('link',''),'publisher':'Google News cluster','published':x.findtext('pubDate',''),'snippet':re.sub('<[^>]*>',' ',x.findtext('description','') or ''),'kind':kind,'score':.60 if kind!='news' else .62})
  return out
 except Exception:return []
def collect(q,days,limit):
 out=[]; seen=set()
 queries=[(q,'news'),('site:reddit.com '+q,'social'),('site:x.com '+q,'social'),('site:twitter.com '+q,'social'),('site:youtube.com '+q,'video'),('site:medium.com '+q,'blog'),('site:substack.com '+q,'blog')]
 for query,kind in queries:
  batch=gdelt(query,days,max(5,limit//2)) if kind=='news' else rss(query,max(5,limit//3),kind)
  for x in batch:
   k=(x['title'].lower(),x['url'].split('?')[0])
   if x['url'] and k not in seen: seen.add(k);out.append(x)
 return out[:limit]
