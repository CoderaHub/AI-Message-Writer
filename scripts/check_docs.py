"""Validate multilingual documentation structure and canonical mode descriptions."""
from pathlib import Path
import json,sys,re
ROOT=Path(__file__).resolve().parents[1]
VERSION=(ROOT/'VERSION').read_text(encoding='utf-8').strip()
FUNCTIONS=json.loads((ROOT/'skills/message-writer/config/functions.json').read_text())['functions']
L=json.loads((ROOT/'skills/message-writer/config/function-localizations.json').read_text())
LANGUAGES=['en','ar','ru','zh-CN','es','fr','pt-BR','hi','bn','id']
def check():
 for language in LANGUAGES:
  p=ROOT/'docs'/language/'README.md'
  assert p.is_file(),p
  content=p.read_text(encoding='utf-8')
  assert VERSION in content and content.count('### ')>=14,language
  for function in FUNCTIONS:
   if language=='en':
    assert '### '+function['name_en']+'\n' in content,(language,function['id'])
    assert function['description_en'] in content,(language,function['id'])
   else:
    item=L[language][function['id']]
    assert '### '+function['name_en']+' - '+item['name']+'\n' in content,(language,function['id'])
    assert item['description'] in content,(language,function['id'])
  for literal in ['ChatGPT','Claude Code','Antigravity']:
   assert literal in content,(language,literal)
 assert (ROOT/'docs/ar/README.md').read_text().count('dir="rtl"')==1
 return {'languages':len(LANGUAGES),'canonical_modes':len(FUNCTIONS),'localized_descriptions':len(L)*len(FUNCTIONS)}
if __name__=='__main__':print(json.dumps(check(),ensure_ascii=False,indent=2))
