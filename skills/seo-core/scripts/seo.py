#!/usr/bin/env python3
"""Read-only SEO evidence CLI; Python 3.10+, standard library."""
import argparse,csv,json,re,sys,time,hashlib,os,ipaddress,socket,urllib.request,urllib.error,urllib.robotparser,collections,xml.etree.ElementTree as ET
from urllib.parse import urlsplit,urlunsplit,urljoin,urlencode,quote
from html.parser import HTMLParser
from pathlib import Path
from datetime import datetime,timezone
UA='SEO-Evidence-Audit/1.0'
def now(): return datetime.now(timezone.utc).isoformat()
def readcsv(p):
 with open(p,encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def save(p,data):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists(): raise ValueError(f'Output already exists: {p}')
 with p.open('w',encoding='utf-8') as f: json.dump({'generated_at':now(),'data':data},f,indent=2,ensure_ascii=False)
 print(p)
def norm(u):
 x=urlsplit(u);return urlunsplit((x.scheme.lower(),x.netloc.lower(),x.path or '/',x.query,''))
def safe(u):
 x=urlsplit(u)
 if x.scheme not in ('http','https') or not x.hostname or x.username or x.password: raise ValueError('Only public HTTP(S) URLs without credentials allowed')
 if x.port not in (None,80,443): raise ValueError('Only standard HTTP(S) ports allowed')
 for a in socket.getaddrinfo(x.hostname,x.port or (443 if x.scheme=='https' else 80)):
  if not ipaddress.ip_address(a[4][0]).is_global: raise ValueError('Nonpublic address refused')
 return u
def origin(u):
 x=urlsplit(u);return x.scheme,x.netloc.lower()
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a,**k):return None
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirect())
def fetch(u,scope=None,limit=2_000_000,delay=1,allow=None):
 chain=[];start=time.monotonic()
 for _ in range(8):
  safe(u)
  if scope and origin(u)!=scope: return {'url':u,'status':None,'chain':chain,'error':'cross-origin redirect not followed'}
  if allow and not allow(u): return {'url':u,'status':None,'chain':chain,'error':'robots denied'}
  time.sleep(max(1,delay))
  try: f=opener.open(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=15)
  except urllib.error.HTTPError as e:f=e
  except Exception as e:return {'url':u,'status':None,'chain':chain,'error':str(e)}
  with f:
   status=f.code; headers={k.lower():', '.join(f.headers.get_all(k) or []) for k in f.headers.keys() if k.lower() not in ('set-cookie','authorization','proxy-authenticate')}; loc=headers.get('location')
   if status in (301,302,303,307,308) and loc:
    dest=norm(urljoin(u,loc));chain.append({'url':u,'status':status,'destination':dest});u=dest;continue
   raw=f.read(limit+1);truncated=len(raw)>limit
   return {'url':u,'status':status,'chain':chain,'headers':headers,'body':raw[:limit].decode(f.headers.get_content_charset() or 'utf-8',errors='replace'),'truncated':truncated,'elapsed_seconds':round(time.monotonic()-start,2)}
 return {'url':u,'status':None,'chain':chain,'error':'redirect limit'}
class Page(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True);self.title='';self.h1=[];self.meta={};self.links=[];self.images=[];self.canonical=[];self.alternates=[];self.schema=[];self.text=[];self.capture=None;self.buf=[];self.skip=0;self.lang='';self.base=None
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=='html':self.lang=a.get('lang','')
  if t=='base' and not self.base:self.base=a.get('href')
  if t=='meta':self.meta[(a.get('name') or a.get('property') or '').lower()]=a.get('content','')
  if t=='link':
   rel=(a.get('rel') or '').lower().split()
   if 'canonical' in rel:self.canonical.append(a.get('href',''))
   if 'alternate' in rel and a.get('hreflang'):self.alternates.append({'lang':a['hreflang'],'href':a.get('href','')})
  if t=='a' and a.get('href'):self.links.append(a['href'])
  if t=='img':self.images.append({'src':a.get('src',''),'alt':a.get('alt'),'width':a.get('width'),'height':a.get('height')})
  if t in ('script','style','template'):self.skip+=1
  if t in ('title','h1') or (t=='script' and a.get('type')=='application/ld+json'):self.capture=t;self.buf=[]
 def handle_data(self,d):
  if self.capture:self.buf.append(d)
  if not self.skip and self.capture!='title' and d.strip():self.text.append(d.strip())
 def handle_endtag(self,t):
  if self.capture==t:
   val=' '.join(self.buf).strip()
   if t=='title':self.title=val
   elif t=='h1':self.h1.append(val)
   else:
    try:self.schema.append({'valid_json':True,'value':json.loads(val)})
    except ValueError:self.schema.append({'valid_json':False})
   self.capture=None
  if t in ('script','style','template'):self.skip=max(0,self.skip-1)
def inspect_html(html,u,headers=None):
 p=Page();p.feed(html);headers=headers or {};base=urljoin(u,p.base or u);text=' '.join(p.text);issues=[]
 if not p.title:issues.append('missing_title')
 if not p.meta.get('description'):issues.append('missing_description')
 if not p.h1:issues.append('missing_h1_review')
 if len(p.canonical)>1:issues.append('multiple_canonicals')
 if any(i['alt'] is None for i in p.images):issues.append('missing_image_alt')
 if any(not i['valid_json'] for i in p.schema):issues.append('invalid_jsonld')
 robots=' '.join([p.meta.get('robots',''),p.meta.get('googlebot',''),headers.get('x-robots-tag','')])
 if re.search(r'\bnoindex\b',robots,re.I):issues.append('noindex_review')
 return {'title':p.title,'description':p.meta.get('description',''),'h1':p.h1,'lang':p.lang,'canonical':[norm(urljoin(base,x)) for x in p.canonical if x],'hreflang':p.alternates,'robots_directives':robots,'links':sorted({norm(urljoin(base,x)) for x in p.links if urlsplit(urljoin(base,x)).scheme in ('http','https')}),'images':p.images,'jsonld':p.schema,'raw_text_words':len(text.split()),'text_hash':hashlib.sha256(text.encode()).hexdigest() if text else None,'issues':issues}
def robots_for(root,delay):
 u=urljoin(root,'/robots.txt');f=fetch(u,origin(root),delay=delay);p=urllib.robotparser.RobotFileParser();p.set_url(u)
 if f['status']==200 and not f.get('truncated'):p.parse(f['body'].splitlines())
 elif f['status'] in (404,410):p.allow_all=True
 else:p.disallow_all=True
 d=max(delay,p.crawl_delay(UA) or p.crawl_delay('*') or 1);rate=p.request_rate(UA) or p.request_rate('*')
 if rate and rate.requests:d=max(d,rate.seconds/rate.requests)
 return p,f['status'],d
def crawl(a):
 root=norm(a.url);scope=origin(root);rp,rs,delay=robots_for(root,a.delay);allow=lambda u:rp.can_fetch(UA,u)
 q=collections.deque([(root,0,'seed')]);seen=set();pages=[];sitemaps=[];sitemap_urls=set();mapq=collections.deque((rp.site_maps() or [])+[urljoin(root,'/sitemap.xml')]);mapseen=set()
 while mapq and len(mapseen)<5:
  u=norm(mapq.popleft())
  if u in mapseen or origin(u)!=scope or not allow(u):continue
  mapseen.add(u);f=fetch(u,scope,delay=delay,allow=allow);sitemaps.append({'url':u,'status':f['status']})
  if f['status']!=200 or f.get('truncated'):continue
  try:
   e=ET.fromstring(f['body']);tag=e.tag.split('}')[-1];loc=[norm(x.text.strip()) for x in e.iter() if x.tag.split('}')[-1]=='loc' and x.text]
   if tag=='sitemapindex':mapq.extend(loc)
   elif tag=='urlset':sitemap_urls.update(x for x in loc if origin(x)==scope)
  except ET.ParseError:pass
 while q and len(seen)<a.max_pages:
  u,depth,source=q.popleft()
  if u in seen or origin(u)!=scope:continue
  seen.add(u)
  if not allow(u):pages.append({'requested':u,'depth':depth,'source':source,'status':None,'issues':['robots_denied']});continue
  f=fetch(u,scope,delay=delay,allow=allow);row={'requested':u,'depth':depth,'source':source,**{k:v for k,v in f.items() if k!='body'}}
  if f.get('status')==200 and 'html' in f.get('headers',{}).get('content-type','').lower():
   row.update(inspect_html(f['body'],f['url'],f['headers']))
   if f.get('truncated'):row['issues'].append('html_truncated')
   if depth is not None and depth<a.max_depth:
    for link in row['links']:
     if origin(link)==scope and link not in seen and not re.search(r'\.(pdf|png|jpg|jpeg|zip|mp4|css|js|svg|webp)$',urlsplit(link).path,re.I):q.append((link,depth+1,'link'))
  else:row['issues']=['http_or_nonhtml_review']
  pages.append(row)
  if not q and len(seen)<a.max_pages:q.extend((x,None,'sitemap') for x in sorted(sitemap_urls-seen))
 for key in ('title','text_hash'):
  counts=collections.Counter(x.get(key) for x in pages if x.get(key))
  for x in pages:
   if x.get(key) and counts[x[key]]>1:x['issues'].append('duplicate_'+key+'_review')
 byurl={x['requested']:x for x in pages}
 for x in pages:
  x['in_discovered_sitemap']=x['requested'] in sitemap_urls
  x['observed_broken_internal_links']=[v for v in x.get('links',[]) if v in byurl and (byurl[v].get('status') or 0)>=400]
 return {'root':root,'robots_status':rs,'sitemaps':sitemaps,'sitemap_url_count':len(sitemap_urls),'sitemap_uncrawled':sorted(sitemap_urls-seen)[:1000],'pages':pages,'limitations':'Bounded raw HTML only, not rendered DOM, Google index or a complete crawl. Sitemap-only source is not proof of orphan status.'}
def number(v):
 try:return float(str(v).replace(',','').rstrip('%'))
 except (ValueError,TypeError):return None
def tokens(q):return set(re.findall(r'[^\W_]+',q.casefold(),re.UNICODE))
def keywords(a):
 rows=readcsv(a.input);out=[];seen=set();clusters=[]
 for row in rows:
  q=(row.get('keyword') or row.get('query') or '').strip();locale=row.get('locale','');key=(q.casefold(),locale)
  if not q or key in seen:continue
  seen.add(key);t=tokens(q);best=None;score=0
  for c in clusters:
   if c['locale']!=locale:continue
   sim=len(t&c['tokens'])/max(1,len(t|c['tokens']))
   if sim>score:best=c;score=sim
  if best is None or score<a.threshold:
   best={'id':len(clusters)+1,'seed':q,'tokens':t,'locale':locale};clusters.append(best);score=1
  intent='review_required'
  if t&{'buy','price','order','purchase','cheap'}:intent='transactional_candidate'
  elif t&{'best','vs','review','compare'}:intent='commercial_candidate'
  elif t&{'how','what','why','guide','tutorial'}:intent='informational_candidate'
  out.append({**row,'keyword':q,'volume':number(row.get('volume')),'difficulty':number(row.get('difficulty')),'cluster':best['id'],'cluster_seed':best['seed'],'lexical_similarity':round(score,3),'intent_heuristic':intent})
 return {'rows':out,'cluster_count':len(clusters),'limitations':'Lexical seed clustering, not semantic or SERP validation. Missing volume/difficulty remains null. Intent heuristics are English-only and require review.'}
def gsc(a):
 groups=collections.defaultdict(lambda:[0.,0.,0.,0.]);skipped=0
 for r in readcsv(a.input):
  c=number(r.get('clicks',r.get('Clicks')));i=number(r.get('impressions',r.get('Impressions')));p=number(r.get('position',r.get('Position')))
  if c is None or i is None or min(c,i)<0 or c>i:skipped+=1;continue
  key=r.get(a.group) or r.get(a.group.title()) or (r.get('Top queries') if a.group=='query' else r.get('Top pages')) or '(unknown)';g=groups[key];g[0]+=c;g[1]+=i
  if p is not None and p>0:g[2]+=p*i;g[3]+=i
 return {'groups':sorted([{'key':k,'clicks':v[0],'impressions':v[1],'ctr_pct':round(100*v[0]/v[1],3) if v[1] else None,'weighted_position':round(v[2]/v[3],3) if v[3] else None} for k,v in groups.items()],key=lambda x:-x['impressions']),'skipped_rows':skipped,'limitations':'Use a nonoverlapping export for one period and segment; GSC top rows and anonymized queries can limit coverage.'}
def serp(a):
 g=collections.defaultdict(set)
 for r in readcsv(a.input):
  if r.get('query') and r.get('url'):g[(r['query'],r.get('locale',''),r.get('device',''),r.get('engine',''),r.get('date',''))].add(norm(r['url']))
 out=[];keys=list(g)
 if len(keys)>500:raise ValueError('Limit SERP comparison to 500 query groups')
 for i,x in enumerate(keys):
  for y in keys[i+1:]:
   if x[1:]!=y[1:]:continue
   v,w=g[x],g[y];out.append({'query_a':x[0],'query_b':y[0],'segment':x[1:],'shared_urls':len(v&w),'jaccard':round(len(v&w)/len(v|w),3)})
 return {'pairs':sorted(out,key=lambda z:-z['jaccard']),'limitations':'Compare same-depth, dated SERP samples. Overlap is evidence, not a conclusive intent label.'}
def citations(a):
 g=collections.defaultdict(lambda:[0,0,0]);invalid=0
 for r in readcsv(a.input):
  k=(r.get('engine',''),r.get('model',''),r.get('prompt',''),r.get('locale',''));m=r.get('mentioned','').lower();c=r.get('cited','').lower()
  if m not in ('yes','no') or c not in ('yes','no') or not k[2]:invalid+=1;continue
  v=g[k];v[0]+=1;v[1]+=m=='yes';v[2]+=c=='yes'
 return {'groups':[{'engine':k[0],'model':k[1],'prompt':k[2],'locale':k[3],'samples':v[0],'mention_rate':v[1]/v[0],'citation_rate':v[2]/v[0]} for k,v in g.items()],'invalid_rows':invalid,'limitations':'Manual/authorized sampled observations only; not universal AI visibility.'}
def redirects(a):
 rows=readcsv(a.input)
 if len(rows)>100:raise ValueError('Maximum 100 rows per run')
 out=[];robots={}
 for r in rows:
  u=norm(r['old_url']);scope=origin(u)
  if scope not in robots:robots[scope]=robots_for(u,a.delay)
  rp,_,delay=robots[scope];f=fetch(u,scope,delay=delay,allow=lambda v:rp.can_fetch(UA,v));expected=norm(r['expected_url']);observed=f['url'];same=origin(observed)==scope
  out.append({'old_url':u,'expected':expected,'observed':observed,'status':f['status'],'chain':f['chain'],'destination_match':expected==observed,'verified_final_200':same and f['status']==200 and expected==observed,'error':f.get('error')})
 return {'rows':out,'limitations':'Cross-origin redirect target recorded but not fetched; verify new host separately with authorization.'}
def logs(a):
 counts=collections.Counter();bad=0
 pattern=re.compile(r'^\S+ .*?\[.*?\] "\S+ (\S+) [^"]+" (\d{3}) \S+ "[^"]*" "([^"]*)"')
 with open(a.input,encoding='utf-8',errors='replace') as f:
  for line in f:
   m=pattern.search(line)
   if not m:bad+=1;continue
   path,status,ua=m.groups();bot=next((b for b in ('googlebot','bingbot','oai-searchbot','gptbot','applebot','yandexbot') if b in ua.lower()),'other');counts[(bot,status,urlsplit(path).path)]+=1
 return {'rows':[{'ua_claim':k[0],'status':k[1],'path':k[2],'requests':n} for k,n in counts.most_common()],'unparsed_lines':bad,'limitations':'Combined log format. UA claims unverified; query strings omitted; sanitize input first.'}
def psi(a):
 safe(a.url);q={'url':a.url,'strategy':a.strategy,'category':'performance'}
 if os.getenv('PAGESPEED_API_KEY'):q['key']=os.environ['PAGESPEED_API_KEY']
 try:
  with urllib.request.urlopen('https://www.googleapis.com/pagespeedonline/v5/runPagespeed?'+urlencode(q),timeout=90) as f:d=json.load(f)
 except urllib.error.HTTPError as e:raise ValueError(f'PSI HTTP {e.code}; check API key, quota and availability') from None
 except Exception:raise ValueError('PSI request failed; check connectivity') from None
 l=d.get('lighthouseResult',{});aud=l.get('audits',{});return {'strategy':a.strategy,'performance_score':l.get('categories',{}).get('performance',{}).get('score'),'lab':{k:aud.get(k,{}).get('numericValue') for k in ('largest-contentful-paint','cumulative-layout-shift','total-blocking-time','first-contentful-paint')},'field_url':d.get('loadingExperience',{}),'field_origin':d.get('originLoadingExperience',{}),'limitations':'Lab is one run; field data may be absent; TBT is not INP.'}
def google_request(url,payload):
 token=os.getenv('GSC_ACCESS_TOKEN')
 if not token:raise ValueError('Set GSC_ACCESS_TOKEN to an authorized OAuth access token with webmasters.readonly scope')
 req=urllib.request.Request(url,data=json.dumps(payload).encode(),headers={'Authorization':'Bearer '+token,'Content-Type':'application/json'},method='POST')
 try:
  with urllib.request.urlopen(req,timeout=45) as f:return json.load(f)
 except urllib.error.HTTPError as e:raise ValueError(f'Google API HTTP {e.code}; check token, verified property and quotas') from None
 except Exception:raise ValueError('Google API request failed; check connectivity') from None
def gsc_live(a):
 from datetime import date
 start,end=date.fromisoformat(a.start),date.fromisoformat(a.end)
 if end<start:raise ValueError('End date must be on or after start')
 dims=a.dimensions.split(',')
 if len(dims)!=len(set(dims)) or any(d not in ('query','page','country','device','date') for d in dims):raise ValueError('Unsupported dimensions')
 url='https://www.googleapis.com/webmasters/v3/sites/'+quote(a.property,safe='')+'/searchAnalytics/query';rows=[]
 for page in range(a.max_batches):
  data=google_request(url,{'startDate':a.start,'endDate':a.end,'dimensions':dims,'type':a.type,'rowLimit':25000,'startRow':page*25000});batch=data.get('rows',[])
  for row in batch:rows.append({**dict(zip(dims,row.get('keys',[]))),**{k:row.get(k) for k in ('clicks','impressions','ctr','position')}})
  if len(batch)<25000:break
 return {'property':a.property,'start':a.start,'end':a.end,'dimensions':dims,'type':a.type,'rows':rows,'limitations':'Search Console returns top rows subject to limits; not exhaustive. CTR in API is a fraction.'}
def inspect_index(a):
 return google_request('https://searchconsole.googleapis.com/v1/urlInspection/index:inspect',{'inspectionUrl':a.url,'siteUrl':a.property})

def main():
 p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='command',required=True)
 for name,fn in [('crawl',crawl),('keywords',keywords),('gsc',gsc),('serp',serp),('citations',citations),('redirects',redirects),('logs',logs),('psi',psi)]:
  x=sp.add_parser(name);x.set_defaults(fn=fn);x.add_argument('--out',required=True)
  if name in ('crawl','psi'):x.add_argument('--url',required=True)
  else:x.add_argument('--input',required=True)
  if name in ('crawl','redirects'):x.add_argument('--delay',type=float,default=1)
  if name=='crawl':x.add_argument('--max-pages',type=int,default=30,choices=range(1,201),metavar='1-200');x.add_argument('--max-depth',type=int,default=3,choices=range(0,11),metavar='0-10')
  if name=='keywords':x.add_argument('--threshold',type=float,default=.5)
  if name=='gsc':x.add_argument('--group',choices=['query','page'],default='query')
  if name=='psi':x.add_argument('--strategy',choices=['mobile','desktop'],default='mobile')
 x=sp.add_parser('gsc-live');x.set_defaults(fn=gsc_live);x.add_argument('--property',required=True);x.add_argument('--start',required=True);x.add_argument('--end',required=True);x.add_argument('--dimensions',default='query,page');x.add_argument('--type',choices=['web','image','video','news','discover','googleNews'],default='web');x.add_argument('--max-batches',type=int,choices=range(1,5),default=1);x.add_argument('--out',required=True)
 x=sp.add_parser('inspect-index');x.set_defaults(fn=inspect_index);x.add_argument('--property',required=True);x.add_argument('--url',required=True);x.add_argument('--out',required=True)
 a=p.parse_args()
 try:save(a.out,a.fn(a))
 except Exception as e:print('ERROR:',e,file=sys.stderr);return 1
 return 0
if __name__=='__main__':sys.exit(main())
