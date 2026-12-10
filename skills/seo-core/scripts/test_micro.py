import unittest,tempfile,json,csv
from pathlib import Path
from types import SimpleNamespace as N
from micro import seed,anchors,bm25,graph,drift
class Tests(unittest.TestCase):
 def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.p=Path(self.tmp.name)
 def tearDown(self):self.tmp.cleanup()
 def test_seed(self):
  f=self.p/'q.csv';f.write_text('query,source,locale,date\nbest red shoes,gsc,en-US,2026-12-01\nred shoes,gsc,en-US,2026-12-01\nblue shoes,gsc,en-US,2026-12-01\nred shoes,,,\n');o=seed(N(input=f,seeds=['red shoes']));self.assertEqual(len(o['rows']),2);self.assertEqual(o['skipped_missing_required_fields'],1)
 def test_anchor(self):
  f=self.p/'b.csv';f.write_text('source_url,target_url,anchor,rel\nhttps://a.test,https://b.test,red shoes,nofollow\nhttps://c.test,https://b.test,click here,\n');o=anchors(N(input=f,keywords=['red shoes'],brands=['Brand'],generic=['click here']));self.assertEqual(o['counts'],{'exact_match':1,'generic':1})
 def test_bm25(self):
  (self.p/'a.txt').write_text('red shoes red shoes');(self.p/'b.txt').write_text('coffee tea');self.assertEqual(bm25(N(corpus=self.p,query='red shoes'))['results'][0]['document'],'a.txt')
 def test_graph(self):
  f=self.p/'a.json';f.write_text(json.dumps({'pages':[{'requested':'a','links':['b']},{'requested':'b','links':[]}]}));o=graph(N(input=f));self.assertEqual(o['pages'][0]['url'],'b');self.assertAlmostEqual(sum(p['internal_graph_proxy'] for p in o['pages']),1)
 def test_drift(self):
  a=self.p/'a.json';b=self.p/'b.json';a.write_text(json.dumps({'root':'a','pages':[{'requested':'a','status':200}]}));b.write_text(json.dumps({'root':'a','pages':[{'requested':'a','status':404}]}));self.assertEqual(drift(N(before=a,after=b))['changed'][0]['changes']['status']['after'],404)
if __name__=='__main__':unittest.main()
