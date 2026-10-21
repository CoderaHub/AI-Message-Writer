"""Build and check platform-specific versioned distribution archives.

No network access or account installation is performed. Stdlib Python 3.10+.
"""
import hashlib,json,zipfile,re
from pathlib import Path
from validate_package import validate, ROOT
from check_docs import check

VERSION=(ROOT/'VERSION').read_text(encoding='utf8').strip()
TARGET=ROOT/'dist'
BASE_SKILL=ROOT/'skills/message-writer'
EXCLUDE={'__pycache__','.pytest_cache','.git','.venv','node_modules','dist'}

def add_file(z, path, arcname):
    if not path.is_file(): raise FileNotFoundError(path)
    z.write(path,arcname)

def add_skill(z,prefix):
    for path in sorted(BASE_SKILL.rglob('*')):
        if not path.is_file() or any(x in EXCLUDE for x in path.relative_to(BASE_SKILL).parts):continue
        rel=path.relative_to(BASE_SKILL).as_posix()
        z.write(path,prefix+'/'+rel)

def build(platform):
    name={'ChatGPT':f'AI-Message-Writer-ChatGPT-v{VERSION}.zip',
          'Claude-Code':f'AI-Message-Writer-Claude-Code-v{VERSION}.zip',
          'Antigravity':f'AI-Message-Writer-Antigravity-v{VERSION}.zip'}[platform]
    dest=TARGET/name
    with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
        if platform=='ChatGPT':
            base='ai-message-writer'
            add_file(z,ROOT/'plugin.json',base+'/plugin.json')
            add_file(z,ROOT/'assets/plugin-icon.png',base+'/assets/plugin-icon.png')
            add_skill(z,base+'/skills/message-writer')
        elif platform=='Claude-Code':
            # Claude Code automatically discovers workspace skills under .claude/skills.
            add_skill(z,'.claude/skills/message-writer')
            instructions=("# AI Message Writer — Claude Code workspace skill\n\n"
                          "Extract the ZIP into your project root. Confirm `.claude/skills/message-writer/SKILL.md`. "
                          "Open Claude Code in the project; use `/message-writer` where supported. "
                          "No GUI, voice-transcription, or messenger-access capability is bundled.\n")
            z.writestr('README-INSTALL.md',instructions)
        elif platform=='Antigravity':
            # Current Antigravity workspace skill discovery is .agents/skills.
            add_skill(z,'.agents/skills/message-writer')
            instructions=("# AI Message Writer — Google Antigravity workspace skill\n\n"
                          "Extract into your workspace root. Confirm `.agents/skills/message-writer/SKILL.md`. "
                          "Open Antigravity and invoke `/message-writer` where supported. "
                          "This archive is not an installer for the Gemini web chat.\n")
            z.writestr('README-INSTALL.md',instructions)
    with zipfile.ZipFile(dest) as z:
        assert z.testzip() is None
        names=z.namelist()
        assert len(names)==len(set(names)),name
        assert len([x for x in names if x.endswith('/SKILL.md')])==1,name
        assert all(not x.startswith('/') and '..' not in Path(x).parts and '\\' not in x for x in names)
        sk=[x for x in names if x.endswith('/SKILL.md')][0]
        assert b'version' in z.read(sk).lower() or f'v{VERSION}'.encode() in z.read(sk),sk
        if platform=='ChatGPT':
            data=json.loads(z.read('ai-message-writer/plugin.json'))
            assert data['version']==VERSION
            assert data['name']=='ai-message-writer'
            assert data['extensions']['com.openai']['interface']['websiteURL']=='https://github.com/Abdulrahman3M/AI-Message-Writer'
            assert 'ai-message-writer/assets/plugin-icon.png' in names
            assert 'ai-message-writer/skills/message-writer/assets/icon.png' in names
        if platform=='Claude-Code':assert sk=='.claude/skills/message-writer/SKILL.md'
        if platform=='Antigravity':assert sk=='.agents/skills/message-writer/SKILL.md'
        assert any(x.endswith('/config/functions.json') for x in names)
        assert any(x.endswith('/config/function-localizations.json') for x in names)
        assert any(x.endswith('/references/function-catalog.md') for x in names)
        assert all(not x.endswith('/.env') for x in names)
    return {'name':name,'bytes':dest.stat().st_size,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'entries':len(names)}

def build_all():
    assert json.loads((ROOT/'plugin.json').read_text())['version']==VERSION
    assert len(json.loads((BASE_SKILL/'config/functions.json').read_text())['functions'])==11
    validate();check()
    TARGET.mkdir(parents=True,exist_ok=True)
    results=[build(p) for p in ('ChatGPT','Claude-Code','Antigravity')]
    (TARGET/'SHA256SUMS.txt').write_text(''.join(x['sha256']+'  '+x['name']+'\n' for x in results),encoding='utf8')
    (TARGET/'BUILD-MANIFEST.json').write_text(json.dumps({'version':VERSION,'artifacts':results,'verification':'local structure and ZIP integrity only; no live host installation'},indent=2)+'\n',encoding='utf8')
    return results

if __name__=='__main__':print(json.dumps(build_all(),indent=2))
