"""Cross-check published run-length encodings against the frozen target text."""
import hashlib,json,re
from pathlib import Path
BASE=Path(__file__).resolve().parent
source=json.loads((BASE/'target-source.json').read_text(encoding='utf-8'))
rles={
 'S85':'4H 4P 12H 6P 12H 3P 12H 3P 12H 3P 1H 2P 2H 2P 2H 2P 1H 1P 1H',
 'S100a':'6P 1H 1P 2H 5P 3H 1P 5H 1P 2H 4P 2H 2P 2H 1P 5H 1P 10H 1P 2H 1P 7H 11P 7H 2P 1H 1P 3H 6P 1H 1P 2H',
 'S100b':'3P 2H 2P 4H 2P 3H 1P 2H 1P 2H 1P 4H 8P 6H 2P 6H 9P 1H 1P 2H 1P 11H 2P 3H 1P 2H 1P 1H 2P 1H 1P 3H 6P 3H',
}
current=dict(re.findall(r'(S100a|S100b|S85) = ([HP]+)',source['statement']))
out={}
for name,rle in rles.items():
 seq=''.join(ch*int(n) for n,ch in re.findall(r'(\d+)([HP])',rle))
 assert seq==current[name],name
 cap=[sum(3 if i in [0,len(seq)-1] else 2 for i,s in enumerate(seq) if s=='H' and i%2==p) for p in range(2)]
 out[name]={'sequence':seq,'length':len(seq),'sha256':hashlib.sha256(seq.encode()).hexdigest(),
            'published_rle':rle,'published_contacts':{'S85':53,'S100a':48,'S100b':50}[name],
            'target_contacts':{'S85':54,'S100a':49,'S100b':51}[name],
            'elementary_parity_contact_upper':min(cap)}
out['S64-fixture']={'sequence':'HHHHHHHHHHHHPHPHPPHHPPHHPPHPPHHPPHHPPHPPHHPPHHPPHPHPHHHHHHHHHHHH',
 'relative_fold':'ggslsrrsllrsrrlrlrrllrrllrrlrrllrrllrrlrrllrrllrrlrlrrsrlssslsll',
 'published_contacts':42,
 'source':'https://www.cs.ubc.ca/labs/algorithms/Projects/REMC-HPPFP/README.txt'}
assert len(out['S64-fixture']['sequence'])==len(out['S64-fixture']['relative_fold'])==64
(BASE/'targets.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:{a:v[a] for a in ['length','sha256','elementary_parity_contact_upper']} for k,v in out.items() if 'length'in v}))
