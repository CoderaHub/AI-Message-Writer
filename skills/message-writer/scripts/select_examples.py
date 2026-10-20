"""Select worked cases by exact target and optional tag without loading all prose."""
import argparse,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def select(target=None,tag=None,limit=5):
    if not isinstance(limit,int) or not 1<=limit<=100:raise ValueError('limit must be 1..100')
    rows=json.loads((ROOT/'examples/worked.json').read_text(encoding='utf-8'))
    return [r for r in rows if (not target or r['target']==target) and (not tag or tag in r['tags'])][:limit]
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--target');p.add_argument('--tag');p.add_argument('--limit',type=int,default=5)
    a=p.parse_args()
    try:print(json.dumps(select(a.target,a.tag,a.limit),ensure_ascii=False,indent=2))
    except ValueError as e:p.exit(2,str(e)+'\n')
if __name__=='__main__':main()
