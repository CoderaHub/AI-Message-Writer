"""Opt-in exact literal check. No automatic foreign-word freezing or semantic claims."""
import argparse,json
from pathlib import Path
def verify(source,output,literals):
    if not isinstance(literals,list) or not all(isinstance(x,str) and x for x in literals): raise ValueError('literals must be a list of nonempty strings')
    return {'missing_from_source':[x for x in literals if x not in source], 'missing_from_output':[x for x in literals if x not in output]}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--literals',type=Path,required=True)
    a=p.parse_args()
    try:r=verify(a.source.read_text(encoding='utf-8'),a.output.read_text(encoding='utf-8'),json.loads(a.literals.read_text(encoding='utf-8')))
    except (ValueError,OSError) as e:p.exit(2,str(e)+'\n')
    print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(1 if any(r.values()) else 0)
if __name__=='__main__':main()
