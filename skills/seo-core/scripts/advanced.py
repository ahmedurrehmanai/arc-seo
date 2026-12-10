#!/usr/bin/env python3
"""Offline, auditable SEO diagnostics. No external calls or ranking guarantees."""
import argparse, collections, csv, itertools, json, math, re
from pathlib import Path
from urllib.parse import urlsplit
from seo import save, readcsv, norm

def terms(s): return re.findall(r'[^\W_]+',s.casefold(),re.UNICODE)
def lexical(a):
    docs={p.name:terms(p.read_text(encoding='utf-8')) for p in sorted(Path(a.corpus).glob('*.txt'))}
    if not docs: raise ValueError('Supply .txt documents in corpus folder')
    df=collections.Counter(t for ts in docs.values() for t in set(ts)); n=len(docs)
    vectors={}; result={}
    for name,ts in docs.items():
        count=collections.Counter(ts); v={t:(c/max(1,len(ts)))*(math.log((1+n)/(1+df[t]))+1) for t,c in count.items()}; vectors[name]=v
        result[name]={'tokens':len(ts),'top_tfidf':sorted(v.items(),key=lambda x:(-x[1],x[0]))[:a.top], 'bigrams':collections.Counter(zip(ts,ts[1:])).most_common(a.top)}
    pairs=[]
    for x,y in itertools.combinations(vectors,2):
        v,w=vectors[x],vectors[y]; den=math.sqrt(sum(z*z for z in v.values())*sum(z*z for z in w.values())); sim=sum(v[k]*w[k] for k in v.keys()&w.keys())/den if den else 0
        pairs.append({'a':x,'b':y,'cosine':round(sim,4)})
    out={'documents':result,'similarity':pairs,'limitations':'Unicode lexical tokenization; no stemming, NER, embeddings or true semantic inference. TF-IDF weights are corpus-specific, not Google scores.'}
    if a.target:
        if a.target not in docs: raise ValueError('Target must be a corpus filename')
        other=collections.Counter(t for name,ts in docs.items() if name!=a.target for t in set(ts)); out['candidate_lexical_gaps']=[(t,c) for t,c in other.most_common() if t not in vectors[a.target]][:a.top]
    return out

def opportunities(a):
    out=[]
    for r in readcsv(a.input):
        row=dict(r); row['score']=None
        try:
            v={k:float(r[k]) for k in ('demand','relevance','attainability','business_value')}
            if not all(math.isfinite(x) and 0<=x<=100 for x in v.values()): raise ValueError()
            row['score']=round(.25*v['demand']+.30*v['relevance']+.20*v['attainability']+.25*v['business_value'],2)
        except (ValueError,TypeError,KeyError): row['review']='Missing or invalid 0–100 inputs; no score'
        out.append(row)
    return {'rows':sorted(out,key=lambda x:(x['score'] is None,-(x['score'] or 0))), 'formula':'0.25*demand+0.30*relevance+0.20*attainability+0.25*business_value; all supplied on 0–100 scale; not a Google score'}

def diagnostics(a):
    raw=json.loads(Path(a.input).read_text(encoding='utf-8')); data=raw.get('data',raw); pages=data['pages']; by={p['requested']:p for p in pages}; incoming=collections.Counter(); out=[]
    for p in pages:
        for l in set(p.get('links',[])): incoming[l]+=1
    for p in pages:
        u=p['requested']; issues=list(p.get('issues',[])); cs=p.get('canonical',[])
        for c in cs:
            if c not in by: issues.append('canonical_target_not_observed')
            elif (by[c].get('status') or 0)>=400: issues.append('canonical_target_http_error')
            elif by[c].get('canonical') and by[c]['canonical']!=[c]: issues.append('canonical_chain_or_conflict_review')
        if p.get('in_discovered_sitemap') and (p.get('status')!=200 or 'noindex' in p.get('robots_directives','').lower() or (cs and cs!=[u])): issues.append('sitemap_eligibility_review')
        if u!=data.get('root') and not incoming[u]: issues.append('no_observed_inlinks_review')
        out.append({'url':u,'status':p.get('status'),'observed_inlinks':incoming[u],'depth':p.get('depth'),'issues':sorted(set(issues)),'broken_links':p.get('observed_broken_internal_links',[])})
    return {'pages':out,'issue_counts':dict(collections.Counter(i for p in out for i in p['issues'])),'limitations':'Bounded crawl only; absence of observed inlinks is not proof of orphaning; no actual Google index determination.'}

def backlinks(a):
    rows=readcsv(a.input); seen=set(); refs=collections.Counter(); anchors=collections.Counter(); rel=collections.Counter(); invalid=[]
    for r in rows:
        s=r.get('source_url',''); t=r.get('target_url',''); dom=urlsplit(s).hostname
        if not dom or not urlsplit(t).hostname or urlsplit(s).scheme not in ('http','https') or urlsplit(t).scheme not in ('http','https'): invalid.append(r);continue
        key=(s,t,r.get('anchor',''),r.get('rel',''))
        if key in seen:continue
        seen.add(key); refs[dom]+=1; anchors[r.get('anchor','')]+=1; rel[r.get('rel','') or 'unspecified']+=1
    return {'observed_unique_link_records':len(seen),'observed_source_hosts':len(refs),'hosts':refs.most_common(),'anchors':anchors.most_common(),'rel_labels':rel.most_common(),'invalid_rows':len(invalid),'limitations':'Export only; hostnames are not registrable domains; no live link validation or toxicity score.'}

def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='command',required=True)
    for name,fn in [('lexical',lexical),('opportunities',opportunities),('diagnostics',diagnostics),('backlinks',backlinks)]:
        q=sub.add_parser(name);q.set_defaults(fn=fn);q.add_argument('--out',required=True)
        if name=='lexical':q.add_argument('--corpus',required=True);q.add_argument('--target');q.add_argument('--top',type=int,default=20)
        else:q.add_argument('--input',required=True)
    a=p.parse_args();save(a.out,a.fn(a))
if __name__=='__main__': main()
