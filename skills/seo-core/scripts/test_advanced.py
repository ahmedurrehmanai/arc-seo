import unittest,tempfile,json
from pathlib import Path
from types import SimpleNamespace as A
from advanced import lexical,opportunities,diagnostics,backlinks
class TestAdvanced(unittest.TestCase):
 def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.p=Path(self.tmp.name)
 def tearDown(self):self.tmp.cleanup()
 def file(self,n,s):p=self.p/n;p.write_text(s,encoding='utf-8');return p
 def test_lexical(self):
  self.file('a.txt','apple pear apple');self.file('b.txt','apple pear apple');self.file('c.txt','orange')
  d=lexical(A(corpus=self.p,top=10,target='a.txt'));self.assertEqual(d['similarity'][0]['cosine'],1);self.assertEqual(d['candidate_lexical_gaps'],[('orange',1)])
 def test_opportunities(self):
  p=self.file('o.csv','keyword,demand,relevance,attainability,business_value\na,100,100,100,100\nb,,100,100,100\nc,101,100,100,100\n');r=opportunities(A(input=p))['rows'];self.assertEqual(r[0]['score'],100);self.assertIsNone(r[1]['score']);self.assertIsNone(r[2]['score'])
 def test_diagnostics(self):
  p=self.file('c.json',json.dumps({'root':'https://a.test/','pages':[{'requested':'https://a.test/','status':200,'links':['https://a.test/b'],'canonical':['https://a.test/b']},{'requested':'https://a.test/b','status':404,'in_discovered_sitemap':True}]}));d=diagnostics(A(input=p));self.assertIn('canonical_target_http_error',d['pages'][0]['issues']);self.assertIn('sitemap_eligibility_review',d['pages'][1]['issues'])
 def test_backlinks(self):
  p=self.file('b.csv','source_url,target_url,anchor,rel\nhttps://a.test/a,https://b.test/,test,nofollow\nhttps://a.test/a,https://b.test/,test,nofollow\ninvalid,https://b.test/,test,\n');d=backlinks(A(input=p));self.assertEqual(d['observed_unique_link_records'],1);self.assertEqual(d['invalid_rows'],1)
if __name__=='__main__':unittest.main(verbosity=2)
