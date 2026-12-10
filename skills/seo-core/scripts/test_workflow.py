import unittest,tempfile,json
from pathlib import Path
from types import SimpleNamespace as N
from workflow import mapping,sitemap,evidence,metrics,report
class Tests(unittest.TestCase):
 def setUp(self):self.t=tempfile.TemporaryDirectory();self.p=Path(self.t.name)
 def tearDown(self):self.t.cleanup()
 def file(self,n,s):p=self.p/n;p.write_text(s,encoding='utf-8');return p
 def test_map(self):
  p=self.file('m.csv','locale,cluster,intent,url\nen,red shoes,buy,https://a.test/a\nen,red shoes,buy,https://a.test/b\n');self.assertEqual(len(mapping(N(input=p))['multi_target_clusters']),1)
 def test_map_locale(self):
  p=self.file('m.csv','locale,cluster,intent,url\nen,shoes,buy,https://a.test/a\nur,shoes,buy,https://a.test/b\n');self.assertEqual(mapping(N(input=p))['multi_target_clusters'],[])
 def test_sitemap(self):
  p=self.file('s.csv','url\nhttps://a.test/a\nhttps://a.test/b\n');c=self.file('c.json',json.dumps({'pages':[{'requested':'https://a.test/a','status':404}]}));o=sitemap(N(input=p,crawl=c));self.assertEqual(o['listed_not_observed'],['https://a.test/b']);self.assertEqual(len(o['issues']),1)
 def test_evidence(self):
  p=self.file('e.csv','skill,term,status,evidence,next_action\na,b,pass,,\na,c,not measured,,collect\n');o=evidence(N(input=p));self.assertEqual(o['measured_coverage_pct'],50);self.assertEqual(len(o['invalid_rows']),1)
 def test_metrics(self):
  a=self.file('a.csv','query,page,clicks,impressions\nx,p,10,100\n');b=self.file('b.csv','query,page,clicks,impressions\nx,p,20,100\n');self.assertEqual(metrics(N(before=a,after=b))['shared_pages'][0]['ctr_change_pp'],10)
 def test_invalid_metrics(self):
  a=self.file('a.csv','query,page,clicks,impressions\nx,p,20,10\n');self.assertRaises(ValueError,metrics,N(before=a,after=a))
 def test_report_escape(self):
  a=self.file('a.csv','skill,term,status,evidence\na,b,pass,<script>alert(1)</script>\n');p=self.p/'r.html';report(N(input=a,out=p));self.assertIn('&lt;script&gt;',p.read_text());self.assertNotIn('<script>',p.read_text());self.assertRaises(ValueError,report,N(input=a,out=p))
if __name__=='__main__':unittest.main()
