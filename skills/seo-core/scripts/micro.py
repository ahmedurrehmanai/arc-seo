#!/usr/bin/env python3
"""Deterministic offline analysis. No search engine ranking or live metric claims."""
import argparse, collections, html, json, math, re
from pathlib import Path
from urllib.parse import urlsplit
from seo import readcsv, save

def tokens(s): return re.findall(r'[^\W_]+',s.casefold(),re.UNICODE)
def normalized(s): return ' '.join(tokens(s))
def load(p):
    x=json.loads(Path(p).read_text(encoding='utf-8'));return x.get('data',x)
def seed(a):
    seeds=[(x, tokens(x)) for x in a.seeds if tokens(x)]
    rows=[]; seen=set(); skipped=0
    for r in readcsv(a.input):
        q=r.get('query','').strip(); qs=tokens(q)
        if not q or not r.get('source') or not r.get('locale') or not r.get('date'): skipped+=1;continue
        matches=[s for s,ts in seeds if any(qs[i:i+len(ts)]==ts for i in range(len(qs)-len(ts)+1))]
        if not matches: continue
        key=(normalized(q),r['source'],r['locale'],r['date'])
        if key in seen:continue
        seen.add(key); rows.append({**r,'matched_seeds':matches,'observed_token_count':len(qs),'question_candidate':bool(q.endswith('?') or (qs and qs[0] in {'how','what','why','where','when','which','who','can','is','does'}))})
    return {'rows':rows,'skipped_missing_required_fields':skipped,'limitations':'Observed query export only. Contiguous token matching; no live suggestions or estimated search volume. Question heuristic is English-oriented.'}
def anchors(a):
    targets=[set(tokens(x)) for x in a.keywords if tokens(x)]; exact={normalized(x) for x in a.keywords}; brands={normalized(x) for x in a.brands if normalized(x)}; generic={normalized(x) for x in a.generic}; counts=collections.Counter(); out=[]; seen=set()
    for r in readcsv(a.input):
        s,t=r.get('source_url',''),r.get('target_url',''); an=r.get('anchor','').strip(); n=normalized(an); ts=set(tokens(an))
        if not all(urlsplit(u).scheme in ('http','https') and urlsplit(u).hostname for u in (s,t)):continue
        rel=sorted(set(r.get('rel','').lower().split())); key=(s,t,an,tuple(rel))
        if key in seen:continue
        seen.add(key)
        if not an: c='empty'
        elif urlsplit(an).scheme in ('http','https') or an.lower().startswith('www.'): c='naked_url'
        elif n in brands: c='branded'
        elif n in exact: c='exact_match'
        elif n in generic: c='generic'
        elif any(ts&x for x in targets): c='partial_match_candidate'
        else: c='other'
        counts[c]+=1;out.append({**r,'anchor_class':c,'rel_tokens':rel})
    total=len(out);return {'rows':out,'counts':dict(counts),'percentages':{k:round(100*v/total,2) for k,v in counts.items()},'limitations':'Classifications use supplied brand/keyword lists; partial match is token overlap. No ideal ratio, toxicity or ranking score.'}
def bm25(a):
    docs={p.name:tokens(p.read_text(encoding='utf-8')) for p in sorted(Path(a.corpus).glob('*.txt'))}; n=len(docs)
    if not n:raise ValueError('No .txt files in corpus')
    avg=sum(map(len,docs.values()))/n
    if avg==0:raise ValueError('Corpus has no tokens')
    df=collections.Counter(t for d in docs.values() for t in set(d)); q=set(tokens(a.query)); k1=1.2;b=.75; rows=[]
    for name,d in docs.items():
        tf=collections.Counter(d);score=0
        for t in q:
            f=tf[t];idf=math.log(1+(n-df[t]+.5)/(df[t]+.5));score+=idf*f*(k1+1)/(f+k1*(1-b+b*len(d)/avg))
        rows.append({'document':name,'score':round(score,8)})
    return {'query':a.query,'results':sorted(rows,key=lambda x:(-x['score'],x['document'])),'k1':k1,'b':b,'limitations':'Local corpus retrieval only; not Google ranking. No embeddings or NER.'}
def graph(a):
    data=load(a.input);pages=data['pages'];nodes={p['requested'] for p in pages};edges={p['requested']:set(p.get('links',[]))&nodes for p in pages}; n=len(nodes)
    if not n:return {'pages':[],'iterations':0}
    ranks={x:1/n for x in nodes};d=.85
    for step in range(100):
        dangling=sum(ranks[x] for x in nodes if not edges[x]);new={x:(1-d)/n+d*dangling/n for x in nodes}
        for x in nodes:
            for y in edges[x]:new[y]+=d*ranks[x]/len(edges[x])
        delta=sum(abs(new[x]-ranks[x]) for x in nodes);ranks=new
        if delta<1e-10:break
    inbound=collections.Counter(y for x in nodes for y in edges[x]);return {'pages':[{'url':x,'inlinks':inbound[x],'outlinks':len(edges[x]),'internal_graph_proxy':round(ranks[x],10)} for x in sorted(nodes,key=lambda x:(-ranks[x],x))],'iterations':step+1,'limitations':'Observed bounded crawl graph, unweighted unique links. Not Google PageRank or proof of orphan pages.'}
def drift(a):
    old,new=load(a.before),load(a.after); left={p['requested']:p for p in old['pages']};right={p['requested']:p for p in new['pages']};keys=('status','title','canonical','robots_directives','url','text_hash');changes=[]
    for u in sorted(left.keys()&right.keys()):
        diff={k:{'before':left[u].get(k),'after':right[u].get(k)} for k in keys if left[u].get(k)!=right[u].get(k)}
        if diff:changes.append({'url':u,'changes':diff})
    return {'same_root':old.get('root')==new.get('root') and bool(old.get('root')),'shared_urls':len(left.keys()&right.keys()),'changed':changes,'only_before':sorted(left.keys()-right.keys()),'only_after':sorted(right.keys()-left.keys()),'limitations':'Compare equivalent crawl settings manually. Only-before URLs are not proof of removal or deindexing.'}
def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
    for name,func in [('seed',seed),('anchors',anchors),('bm25',bm25),('graph',graph),('drift',drift)]:
        q=sub.add_parser(name);q.set_defaults(func=func);q.add_argument('--out',required=True)
        if name in ('seed','anchors','graph'):q.add_argument('--input',required=True)
        if name=='seed':q.add_argument('--seeds',nargs='+',required=True)
        if name=='anchors':q.add_argument('--keywords',nargs='+',default=[]);q.add_argument('--brands',nargs='+',default=[]);q.add_argument('--generic',nargs='+',default=['click here','read more','website'])
        if name=='bm25':q.add_argument('--corpus',required=True);q.add_argument('--query',required=True)
        if name=='drift':q.add_argument('--before',required=True);q.add_argument('--after',required=True)
    a=p.parse_args();save(a.out,a.func(a))
if __name__=='__main__':main()
