import contextlib,copy,io,json,unittest
from unittest.mock import patch
import workbench,render_catalog

class CatalogTests(unittest.TestCase):
    def setUp(self):self.data=workbench.load()
    def reject(self):
        with self.assertRaises(workbench.ReviewError):workbench.validate(self.data)
    def test_13(self):self.assertEqual(len(self.data['items']),13)
    def test_six_releases(self):self.assertEqual(sum(bool(r['latest_stable_release']) for r in self.data['items']),6)
    def test_seven_no_release(self):self.assertEqual(sum(r['latest_stable_release'] is None for r in self.data['items']),7)
    def test_category_counts(self):
        self.assertEqual({c:sum(r['category']==c for r in self.data['items']) for c in workbench.CATS},{'web':3,'animation':4,'interactive':2,'simulation':2,'world':1,'reference':1})
    def test_bad_sha(self):self.data['items'][0]['commit']='main';self.reject()
    def test_bad_url(self):self.data['items'][0]['url']='https://invalid.example';self.reject()
    def test_bad_readme(self):self.data['items'][0]['readme']='../other';self.reject()
    def test_duplicate(self):self.data['items'][1]['id']=self.data['items'][0]['id'];self.reject()
    def test_wrong_count(self):self.data['items'].pop();self.reject()
    def test_bad_release_url(self):self.data['items'][0]['latest_stable_release']['html_url']='https://bad.example';self.reject()
    def test_bad_release_sha(self):self.data['items'][0]['latest_stable_release']['commit']='HEAD';self.reject()
    def test_release_not_prerelease(self):self.data['items'][0]['latest_stable_release']['prerelease']=True;self.reject()
    def test_claim_invalid(self):self.data['items'][0]['verification']='runtime-tested';self.reject()
    def test_reference_cannot_be_reclassified(self):
        r=next(r for r in self.data['items'] if r['id']=='claude-of-tanks');r.update(kind='skill',category='interactive');self.reject()
    def test_licenses(self):
        rows={r['id']:r for r in self.data['items']}
        self.assertIn('Mixed',rows['motion-sites']['license_review']);self.assertIn('CC BY-NC',rows['lemo-animi']['license_review']);self.assertIn('territory',rows['hy-world']['license_review'])
    def test_rendered_catalogs(self):
        for lang in ('en','ja'):self.assertEqual(render_catalog.render(lang),(workbench.ROOT/'docs'/f'CATALOG.{lang}.md').read_text(encoding='utf-8'))

class PlanTests(unittest.TestCase):
    def setUp(self):self.data=workbench.load()
    def test_all_plans_no_reference_no_execution(self):
        for profile in workbench.PROFILES:
            p=workbench.make_plan(self.data,profile)
            self.assertEqual(p['mode'],'planning-only');self.assertTrue(all(not s['executed'] and s['kind']!='reference-only' and s['id']!='claude-of-tanks' for s in p['candidates']))
    def test_hy_world_hold(self):self.assertEqual(workbench.make_plan(self.data,'world-research')['candidates'][0]['decision'],'hold')
    def test_lemo_hold(self):self.assertEqual(next(s['decision'] for s in workbench.make_plan(self.data,'silent-animation')['candidates'] if s['id']=='lemo-animi'),'hold')
    def test_silent_preview_gate(self):
        for s in workbench.make_plan(self.data,'silent-animation')['candidates']:self.assertIn('silent',' '.join(s['gates']))
    def test_factory_limit(self):
        s=next(s for s in workbench.make_plan(self.data,'benign-education')['candidates'] if s['id']=='factory-skill');self.assertIn('no rework loops',s['review'])
    def test_archived_hold(self):
        next(r for r in self.data['items'] if r['id']=='claymation')['archived']=True
        self.assertEqual(workbench.make_plan(self.data,'silent-animation')['candidates'][0]['decision'],'hold')
    def test_unknown_profile(self):
        with self.assertRaises(workbench.ReviewError):workbench.make_plan(self.data,'unknown')
    def test_no_mutation(self):
        before=copy.deepcopy(self.data);workbench.make_plan(self.data,'landing-page');self.assertEqual(before,self.data)
    def test_reference_cli_url_only(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:self.assertEqual(workbench.main(['show','claude-of-tanks']),0)
        self.assertEqual(set(json.loads(out.getvalue())),{'id','kind','reference_url'})
    def test_cli_offline(self):
        with patch('socket.socket',side_effect=AssertionError('network not allowed')),patch('subprocess.Popen',side_effect=AssertionError('process not allowed')),contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(workbench.main(['plan','--profile','silent-animation']),0)
        self.assertEqual(json.loads(out.getvalue())['mode'],'planning-only')
    def test_unknown_source(self):
        with contextlib.redirect_stderr(io.StringIO()) as err:self.assertEqual(workbench.main(['show','unknown']),2)
        self.assertIn('unknown',err.getvalue())
if __name__=='__main__':unittest.main()
