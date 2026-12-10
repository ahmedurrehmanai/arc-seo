#!/usr/bin/env python3
"""Offline evidence checks; no live ranking or index status claims."""
import argparse, collections, csv, html, json, math
from pathlib import Path
from urllib.parse import urlsplit
from seo import readcsv, save
from micro import load, normalized

def mapping(a):
    groups=collections.defaultdict(set); urls=collections.defaultdict(set); invalid=[]
    rows=readcsv(a.input)
    for i,r in enumerate(rows,2):
        locale=r.get('locale','').strip(); cluster=normalized(r.get('cluster','')); intent=r.get('intent','').strip(); url=r.get('url','').strip()
        p=urlsplit(url)
        if not(locale and cluster and intent and p.scheme in ('http','https') and p.hostname): invalid.append(i); continue
        groups[(locale,cluster)].add(url); urls[(locale,url)].add((cluster,intent))
    return {'row_count':len(rows),'invalid_rows':invalid,'multi_target_clusters':[{'locale':k[0],'cluster':k[1],'urls':sorted(v)} for k,v in sorted(groups.items()) if len(v)>1],'multi_intent_urls':[{'locale':k[0],'url':k[1],'clusters_and_intents':sorted(v)} for k,v in sorted(urls.items()) if len({x[1] for x in v})>1],'limitations':'Review candidates only; multiple intents or targets can be legitimate.'}

def sitemap(a):
    rows=readcsv(a.input); pages={p['requested']:p for p in load(a.crawl)['pages']}; listed={r['url'].strip() for r in rows if r.get('url','').strip()}; issues=[]
    for url in sorted(listed & pages.keys()):
        p=pages[url]; flags=[]
        if p.get('status')!=200: flags.append('non_200_or_unknown')
        if p.get('canonical') and p['canonical']!=url: flags.append('canonical_differs_review')
        if 'noindex' in str(p.get('robots_directives','')).lower(): flags.append('noindex_review')
        if p.get('url') and p['url']!=url: flags.append('final_url_differs')
        if flags:issues.append({'url':url,'flags':flags})
    return {'listed_count':len(listed),'crawl_count':len(pages),'listed_not_observed':sorted(listed-pages.keys()),'observed_not_listed':sorted(pages.keys()-listed),'issues':issues,'limitations':'Exact URL comparison, bounded crawl, supplied sitemap export only; no proof of indexation.'}

def evidence(a):
    rows=readcsv(a.input); counts=collections.Counter(); errors=[]; valid={'pass','fail','not measured','not applicable'}
    for i,r in enumerate(rows,2):
        s=r.get('status','').strip().lower(); counts[s or 'blank']+=1
        missing=[k for k in ('skill','term') if not r.get(k,'').strip()]
        if s not in valid:missing.append('valid status')
        if s in {'pass','fail','not applicable'} and not r.get('evidence','').strip():missing.append('evidence or N/A reason')
        if s in {'fail','not measured'} and not r.get('next_action','').strip():missing.append('next_action')
        if missing:errors.append({'row':i,'missing':missing})
    measured=counts['pass']+counts['fail']; applicable=len(rows)-counts['not applicable']; return {'rows':len(rows),'status_counts':dict(counts),'invalid_rows':errors,'measured_coverage_pct':round(100*measured/applicable,2) if applicable else None,'limitations':'Checks evidence field presence, not its truth; coverage is not SEO score.'}

def metrics(a):
    def summarize(path):
        totals=collections.defaultdict(lambda:[0.,0.]); seen=set()
        for i,r in enumerate(readcsv(path),2):
            key=(r.get('query',''),r.get('page',''))
            if not all(key) or key in seen: raise ValueError(f'{path}: missing/duplicate query,page row {i}; aggregate first')
            seen.add(key); c=float(r['clicks']); imp=float(r['impressions'])
            if not all(math.isfinite(x) and x>=0 for x in (c,imp)) or c>imp: raise ValueError(f'{path}: invalid clicks/impressions row {i}')
            totals[key[1]][0]+=c; totals[key[1]][1]+=imp
        return totals
    old,new=summarize(a.before),summarize(a.after); results=[]
    for page in sorted(old.keys() & new.keys()):
        c0,i0=old[page];c1,i1=new[page]; ctr0=100*c0/i0 if i0 else None;ctr1=100*c1/i1 if i1 else None
        results.append({'page':page,'clicks_before':c0,'clicks_after':c1,'click_delta':c1-c0,'impressions_before':i0,'impressions_after':i1,'ctr_before_pct':ctr0,'ctr_after_pct':ctr1,'ctr_change_pp':ctr1-ctr0 if ctr0 is not None and ctr1 is not None else None})
    return {'shared_pages':results,'before_only':sorted(old.keys()-new.keys()),'after_only':sorted(new.keys()-old.keys()),'limitations':'Compare equal periods, filters and export completeness; absent rows are unknown. No causal attribution.'}

def report(a):
    data=readcsv(a.input); esc=lambda x:html.escape(str(x),quote=True); p=Path(a.out);p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():raise ValueError('Output exists')
    fields=['skill','term','status','evidence','next_action','priority','owner']; counts=collections.Counter(r.get('status','') for r in data)
    body='<!doctype html><html lang="en"><meta charset="utf-8"><title>ARC SEO evidence report</title><style>body{font:16px system-ui;margin:2rem;color:#17202a}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccc;padding:8px;text-align:left;overflow-wrap:anywhere}th{background:#edf3f5} @media print{body{margin:0}}</style><h1>ARC SEO evidence report</h1><p>Supplied evidence register, not a ranking score. Evidence is not independently verified.</p><p>'+esc(dict(counts))+'</p><table><thead><tr>'+''.join('<th>'+esc(f)+'</th>' for f in fields)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+esc(r.get(f,''))+'</td>' for f in fields)+'</tr>' for r in data)+'</tbody></table></html>'
    with p.open('x',encoding='utf-8') as f:f.write(body)
    print(p)

def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
    for name,func in [('mapping',mapping),('sitemap',sitemap),('evidence',evidence),('metrics',metrics),('report',report)]:
        q=s.add_parser(name);q.set_defaults(func=func);q.add_argument('--out',required=True)
        if name=='metrics':q.add_argument('--before',required=True);q.add_argument('--after',required=True)
        else:q.add_argument('--input',required=True)
        if name=='sitemap':q.add_argument('--crawl',required=True)
    a=p.parse_args(); result=a.func(a)
    if a.cmd!='report':save(a.out,result)
if __name__=='__main__':main()
