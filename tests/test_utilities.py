import importlib.util,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];S=ROOT/'skills/message-writer'
sys.path.insert(0,str(S/'scripts'));sys.path.insert(0,str(ROOT/'scripts'))
from settings import resolve,validate
from literals import verify
from select_examples import select
from validate_package import validate as package_validate
class Utilities(unittest.TestCase):
    def test_required_target(self):
        with self.assertRaises(ValueError):resolve()
    def test_unknown_language_allowed(self):self.assertEqual(resolve(overrides={'target_language':'Welsh'})['target_language'],'Welsh')
    def test_arabic_default(self):self.assertEqual(resolve(overrides={'target_language':'Arabic'})['target_dialect'],'MSA')
    def test_override_dialect(self):self.assertEqual(resolve('arabic-msa',{'target_dialect':'Egyptian'})['target_dialect'],'Egyptian')
    def test_bad_enum(self):
        with self.assertRaises(ValueError):resolve('english-neutral',{'tone':'invent facts'})
    def test_unknown_key(self):
        with self.assertRaises(ValueError):resolve('english-neutral',{'typo':'x'})
    def test_wrong_type(self):
        with self.assertRaises(ValueError):resolve('english-neutral',{'length':3})
    def test_traversal(self):
        with self.assertRaises(ValueError):resolve('../defaults')
    def test_literal_missing(self):self.assertEqual(verify('950 AED ChatGPT','950 AED',['ChatGPT'])['missing_from_output'],['ChatGPT'])
    def test_no_freeze_ordinary_prose(self):self.assertEqual(verify('I need help','أحتاج إلى مساعدة',[]),{'missing_from_source':[],'missing_from_output':[]})
    def test_literal_preserved(self):self.assertFalse(any(verify('D:\\Work\\a.md','احفظ D:\\Work\\a.md',['D:\\Work\\a.md']).values()))
    def test_invalid_literal_manifest(self):
        with self.assertRaises(ValueError):verify('a','a','a')
    def test_manifest_not_in_source(self):self.assertEqual(verify('a','b',['b'])['missing_from_source'],['b'])
    def test_selection(self):self.assertTrue(all(e['target']=='arabic-egyptian' for e in select('arabic-egyptian')))
    def test_empty_selection(self):self.assertEqual(select('nonexistent'),[])
    def test_tag_selection(self):self.assertTrue(all('double-negation' in e['tags'] for e in select(tag='double-negation')))
    def test_selection_limit(self):
        with self.assertRaises(ValueError):select(limit=-1)
    def test_all_presets(self):
        for p in (S/'config/presets').glob('*.json'):self.assertTrue(validate(json.loads(p.read_text()))['target_language'])
    def test_package(self):self.assertEqual(package_validate()['skills'],1)
    def test_cli_settings(self):
        r=subprocess.run([sys.executable,str(S/'scripts/settings.py'),'--preset','arabic-egyptian'],capture_output=True,text=True);self.assertEqual(r.returncode,0);self.assertEqual(json.loads(r.stdout)['target_dialect'],'Egyptian')
    def test_cli_literature_exit(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as d:
            p=Path(d)
            for f,t in [('s.txt','950 AED'),('o.txt','900 AED'),('l.json','["950"]')]: (p/f).write_text(t)
            r=subprocess.run([sys.executable,str(S/'scripts/literals.py'),'--source',str(p/'s.txt'),'--output',str(p/'o.txt'),'--literals',str(p/'l.json')],capture_output=True,text=True)
            self.assertEqual(r.returncode,1)
if __name__=='__main__':unittest.main()
