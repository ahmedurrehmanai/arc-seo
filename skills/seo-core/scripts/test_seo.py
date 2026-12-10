import unittest,tempfile,subprocess,sys,json,types
from pathlib import Path
from unittest.mock import patch
import seo
HERE=Path(__file__).parent;EX=HERE.parent/'examples'
class Tests(unittest.TestCase):
 def run_cli(self,command,file,*args):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'out.json';subprocess.run([sys.executable,str(HERE/'seo.py'),command,'--input',str(EX/file),'--out',str(p),*args],check=True,capture_output=True);return json.loads(p.read_text())['data']
 def test_keywords(self):
  d=self.run_cli('keywords','keywords.csv');self.assertEqual(len(d['rows']),3);self.assertIsNone(d['rows'][1]['volume'])
 def test_gsc(self):
  d=self.run_cli('gsc','gsc.csv');self.assertEqual(d['groups'][0]['ctr_pct'],10);self.assertEqual(d['groups'][0]['weighted_position'],5)
 def test_serp(self):self.assertEqual(self.run_cli('serp','serp.csv')['pairs'][0]['jaccard'],.333)
 def test_citations(self):self.assertEqual(self.run_cli('citations','citations.csv')['groups'][0]['citation_rate'],.5)
 def test_logs(self):self.assertEqual(len(self.run_cli('logs','access.log')['rows']),2)
 def test_html(self):
  d=seo.inspect_html('<html lang="en"><title>Title</title><meta name="robots" content="noindex"><h1>Hi</h1><a href="/a">Link</a><img src="x"><script type="application/ld+json">{}</script></html>','https://example.com/');self.assertEqual(d['title'],'Title');self.assertIn('noindex_review',d['issues']);self.assertIn('missing_image_alt',d['issues']);self.assertEqual(d['links'],['https://example.com/a']);self.assertTrue(d['jsonld'][0]['valid_json'])
 def test_private_address(self):
  with self.assertRaises(ValueError):seo.safe('http://127.0.0.1/')
 def test_crawl_mock(self):
  def fake(u,*args,**kwargs):
   body={'/robots.txt':'User-agent: *\nDisallow: /private','/sitemap.xml':'<urlset><url><loc>https://example.com/a</loc></url></urlset>','/':'<title>Home</title><a href="/a">A</a><a href="/private">P</a>','/a':'<title>A</title>'}[seo.urlsplit(u).path]
   return {'url':u,'status':200,'chain':[],'headers':{'content-type':'text/html'},'body':body,'truncated':False}
  with patch.object(seo,'fetch',side_effect=fake):
   d=seo.crawl(types.SimpleNamespace(url='https://example.com/',delay=1,max_pages=5,max_depth=3));self.assertEqual(len(d['pages']),3);self.assertEqual(d['sitemap_url_count'],1);self.assertIn('robots_denied',d['pages'][2]['issues'])
 def test_redirect_mock(self):
  p=types.SimpleNamespace(can_fetch=lambda *x:True)
  with patch.object(seo,'robots_for',return_value=(p,200,1)),patch.object(seo,'fetch',return_value={'url':'https://example.com/new','status':200,'chain':[{'status':301}]}):
   d=seo.redirects(types.SimpleNamespace(input=EX/'redirects.csv',delay=1));self.assertTrue(d['rows'][0]['verified_final_200'])
 def test_psi_mock(self):
  import io
  with patch.object(seo,'safe'),patch.object(seo.urllib.request,'urlopen',return_value=io.BytesIO(b'{"lighthouseResult":{"categories":{"performance":{"score":0.9}}}}')):
   d=seo.psi(types.SimpleNamespace(url='https://example.com/',strategy='mobile'));self.assertEqual(d['performance_score'],.9)
 def test_gsc_live_mock(self):
  with patch.object(seo,'google_request',return_value={'rows':[{'keys':['q','u'],'clicks':2,'impressions':10,'ctr':.2,'position':3}]}):
   d=seo.gsc_live(types.SimpleNamespace(property='sc-domain:example.com',start='2026-12-01',end='2026-12-02',dimensions='query,page',type='web',max_batches=1));self.assertEqual(d['rows'][0]['query'],'q')
 def test_inspection_mock(self):
  with patch.object(seo,'google_request',return_value={'inspectionResult':{'indexStatusResult':{'verdict':'PASS'}}}):
   self.assertEqual(seo.inspect_index(types.SimpleNamespace(url='https://example.com/',property='sc-domain:example.com'))['inspectionResult']['indexStatusResult']['verdict'],'PASS')
if __name__=='__main__':unittest.main(verbosity=2)
