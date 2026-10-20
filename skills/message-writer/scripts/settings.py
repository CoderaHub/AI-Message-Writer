"""Resolve optional local settings. Does not control ChatGPT session state."""
import argparse,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ENUMS={'tone':{'natural','professional','formal','warm','firm','simple','literal'},'length':{'preserve','concise'},'formatting':{'plain','preserve'}}
def validate(value):
    if not isinstance(value,dict): raise ValueError('Settings must be an object')
    allowed=set(json.loads((ROOT/'config/defaults.json').read_text()))
    if set(value)-allowed: raise ValueError('Unknown settings: '+', '.join(sorted(set(value)-allowed)))
    for key,val in value.items():
        if not isinstance(val,str) or not val.strip(): raise ValueError(key+' must be a nonblank string')
        if key in ENUMS and val not in ENUMS[key]: raise ValueError('Invalid '+key)
    if not value.get('target_language','').strip(): raise ValueError('target_language is required')
    return value
def resolve(preset=None,overrides=None):
    result=json.loads((ROOT/'config/defaults.json').read_text())
    if preset:
        if not isinstance(preset,str) or not preset or any(c not in 'abcdefghijklmnopqrstuvwxyz0123456789-' for c in preset): raise ValueError('Invalid preset name')
        result.update(json.loads((ROOT/'config/presets'/(preset+'.json')).read_text()))
    result.update(overrides or {})
    if result['target_language'].casefold() in {'arabic','العربية'} and result['target_dialect']=='standard': result['target_dialect']='MSA'
    return validate(result)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--preset');p.add_argument('--override',type=Path)
    a=p.parse_args()
    try: print(json.dumps(resolve(a.preset,json.loads(a.override.read_text()) if a.override else None),ensure_ascii=False,indent=2))
    except (ValueError,OSError) as e:p.exit(2,str(e)+'\n')
if __name__=='__main__':main()
