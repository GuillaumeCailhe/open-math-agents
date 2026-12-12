"""Exact finite language and determinant probes for a possible recursive proof."""
from pathlib import Path
import json
from hankel_scan import word,restrict_cpu
BASE=Path(__file__).parent
IM={1:(1,2),2:(2,3),3:(1,4),4:(3,2)}

def valuation(a,p):
 a=abs(a);v=0
 while a and a%p==0:v+=1;a//=p
 return v

def main():
 restrict_cpu()
 # Exact bigram closure, not an empirical prefix assumption.
 pairs=set(IM.values())
 while True:
  new=pairs|{(IM[a][-1],IM[b][0]) for a,b in pairs}
  if new==pairs:break
  pairs=new
 s=word(25);assert pairs=={tuple(s[i:i+2]) for i in range(24)}
 # Exact 2-kernel output transformations with paths read least-significant bit first.
 E=(0,1,0,2);O=(1,2,3,1);states=[((1,2,3,4),())];seen={states[0][0]}
 for f,path in states:
  for b,t in enumerate((E,O)):
   g=tuple(f[x] for x in t)
   if g not in seen:states.append((g,path+(b,)));seen.add(g)
 assert len(states)==79
 constants=[]
 for f,path in states:
  if len(set(f))==1:
   r=sum(b<<i for i,b in enumerate(path));q=1<<len(path)
   constants.append({'residue':r,'stride':q,'value':f[0]})
 # Exact integer Desnanot-Jacobi table; zero denominator would stop the probe.
 L=512;S=word(L);pp=[1]*(L+2);prev=S;stats=[];witnesses={p:None for p in [2,3,5,7,11]}
 for n in range(2,129):
  nxt=[]
  for k in range(len(prev)-2):
   num=prev[k]*prev[k+2]-prev[k+1]**2;den=pp[k+2]
   assert den and num%den==0
   x=num//den;assert x!=0;nxt.append(x)
  for p in witnesses:
   values=[valuation(x,p) for x in nxt]
   vmax=max(values);k=values.index(vmax)
   if witnesses[p] is None or vmax>witnesses[p]['valuation']:
    witnesses[p]={'order':n,'shift':k,'valuation':vmax,'determinant':str(nxt[k])}
  if n in (2,4,8,16,32,64,128):
   stats.append({'order':n,'shifts':len(nxt),'largest_det_bits':max(abs(x).bit_length() for x in nxt),'max_valuations':{str(p):max(valuation(x,p) for x in nxt) for p in witnesses}})
  pp,prev=prev,nxt
 result={'legal_pairs':sorted(pairs),'pair_cover_prefix':s,'pair_cover_prefix_length':25,'kernel_size':len(states),'kernel_constants':constants,'valuation_samples':stats,'max_valuation_witnesses':witnesses,'integer_nonzero_cells':sum(L-2*n+2 for n in range(1,129)),'scope':'Finite exact data; auxiliary constant kernel sequences are singular and are not counterexamples to the original contiguous Hankel question'}
 (BASE/'structural-probe.json').write_text(json.dumps(result,indent=2))
 print(json.dumps({k:v for k,v in result.items() if k!='max_valuation_witnesses'},indent=2))
if __name__=='__main__':main()
