"""Validate manifest, skill, presets, worked examples and local Markdown links."""
import json,re,sys
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
def validate(root=ROOT):
    m=json.loads((root/'plugin.json').read_text());assert (root/'VERSION').read_text().strip()==m['version'];assert m['$schema']=='https://agent-plugins.org/schemas/1.0.0/plugin.schema.json'
    assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',m['name']);assert re.fullmatch(r'\d+\.\d+\.\d+',m['version'])
    i=m['extensions']['com.openai']['interface'];assert 0<len(i['shortDescription'])<=30
    official_site='https://github.com/Abdulrahman3M/AI-Message-Writer'
    assert m['repository']==m['homepage']==i['websiteURL']==official_site
    assert i['websiteURL'].startswith('https://')
    for k in ['logo','composerIcon']: assert (root/i[k]).is_file()
    assert i['logo']==i['composerIcon']=='./assets/plugin-icon.png'
    logo=root/'assets/plugin-icon.png'
    assert logo.stat().st_size<=5*1024*1024
    with logo.open('rb') as image:
        header=image.read(24)
    assert header[:8]==b'\x89PNG\r\n\x1a\n'
    width=int.from_bytes(header[16:20],'big');height=int.from_bytes(header[20:24],'big')
    assert 48<=width==height<=4096,(width,height)
    registry=json.loads((root/'skills/message-writer/config/functions.json').read_text());assert registry['version']==m['version'] and len(registry['functions'])==11
    assert len({f['name_en'] for f in registry['functions']})==11
    skills=list((root/'skills').glob('*/SKILL.md'));assert len(skills)==1
    s=skills[0];front=yaml.safe_load(s.read_text().split('---',2)[1]);assert front['name']==s.parent.name;assert front['description']
    assert s.stat().st_size<1024*1024
    meta=yaml.safe_load((s.parent/'agents/openai.yaml').read_text());assert meta['policy']['allow_implicit_invocation'] is False
    for key in ['icon_small','icon_large']:
        assert meta['interface'][key]=='./assets/icon.png'
        assert (s.parent/meta['interface'][key]).is_file()
    sys.path.insert(0,str(s.parent/'scripts'))
    from settings import validate as check_settings
    presets=list((s.parent/'config/presets').glob('*.json'))
    for p in presets:check_settings(json.loads(p.read_text()))
    examples=json.loads((s.parent/'examples/worked.json').read_text());assert len({e['id'] for e in examples})==len(examples)
    for e in examples:
        assert (s.parent/'config/presets'/(e['target']+'.json')).is_file(),e['id']
        assert e['input'] and isinstance(e['expected'],str) and e['tags']
        assert e['kind']=='control' or e['expected']
    for p in root.rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if '://' in link or link.startswith('#'):continue
            assert (p.parent/link.split('#')[0]).exists(),f'{p}: {link}'
    for p in root.rglob('*'):assert not p.is_symlink(),p
    assert (root/'assets/official-project-image.png').is_file()
    for p in [root/'README.md']:
        for link in re.findall(r'(?:src|href)=\"([^\"]+)\"',p.read_text()):
            if link.startswith('http') or link.startswith('#'): continue
            if not link.startswith(('assets/','docs/','LICENSE','CHANGELOG','VERSION','skills/')): continue
            assert (root/link.split('#')[0]).exists(),(str(p),link)
    return {'skills':len(skills),'presets':len(presets),'worked_examples':len(examples),'files':sum(p.is_file() for p in root.rglob('*'))}
if __name__=='__main__':print(json.dumps(validate(),indent=2))
