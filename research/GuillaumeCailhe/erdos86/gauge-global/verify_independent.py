"""Independent Python checks of Q4 orbit witnesses and selected full maxima.

Counts all C4-free graphs by deletion/contraction of square clauses, rather
than by gauge enumeration. Does not independently replay every orbit maximum.
"""
from pathlib import Path
from itertools import combinations
from functools import lru_cache
from collections import Counter
import random,json,time,os,ctypes
if os.name=='nt':
    from ctypes import wintypes
    win=ctypes.WinDLL('kernel32',use_last_error=True);win.GetCurrentProcess.restype=wintypes.HANDLE;h=win.GetCurrentProcess()
    win.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert win.SetPriorityClass(h,0x4000)
    pm=ctypes.c_size_t();sm=ctypes.c_size_t()
    win.GetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.POINTER(ctypes.c_size_t),ctypes.POINTER(ctypes.c_size_t)]
    assert win.GetProcessAffinityMask(h,ctypes.byref(pm),ctypes.byref(sm))
    win.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert win.SetProcessAffinityMask(h,pm.value&-pm.value)
R=Path(__file__).parent;start=time.monotonic()
def cube(n):
    es=[(v,v^(1<<i)) for v in range(1<<n) for i in range(n) if not v>>i&1];ix={frozenset(e):i for i,e in enumerate(es)}
    faces=[]
    for i,j in combinations(range(n),2):
        for v in range(1<<n):
            if v&((1<<i)|(1<<j)):continue
            x=v^(1<<i);y=v^(1<<j);z=x^(1<<j)
            ids=[ix[frozenset(e)] for e in [(v,x),(x,z),(z,y),(y,v)]]
            faces.append((sum(1<<e for e in ids),sum(1<<ids[s] for s in (0,2)),sum(1<<ids[s] for s in (1,3))))
    return es,ix,faces

def count_legal(n):
    es,ix,faces=cube(n);clauses=tuple(f for f,a,b in faces)
    def wrap(cs,available):
        cs=sorted(set(cs),key=int.bit_count)
        if cs and cs[0]==0:return 0
        minimal=[]
        for c in cs:
            if not any(a&c==a for a in minimal):minimal.append(c)
        active=0
        for c in minimal:active|=c
        free=(available&~active).bit_count()
        return (1<<free)*core(tuple(sorted(minimal)))
    @lru_cache(None)
    def core(cs):
        if not cs:return 1
        active=0;frequency=Counter()
        for c in cs:
            active|=c;t=c
            while t:
                bit=t&-t;frequency[bit]+=1;t-=bit
        unit=next((c for c in cs if c.bit_count()==1),None)
        bit=unit if unit is not None else max(frequency,key=frequency.get)
        # edge=0 satisfies every square containing it; edge=1 shortens them.
        zero=wrap(tuple(c for c in cs if not c&bit),active^bit)
        if unit is not None:return zero
        one=wrap(tuple(c&~bit for c in cs),active^bit)
        return zero+one
    result=wrap(clauses,(1<<len(es))-1)
    return result,core.cache_info()._asdict()

assert count_legal(3)[0]==2902
import gzip
raw=R/'q4-all-orbits-results.json'
p=json.loads(raw.read_bytes() if raw.exists() else gzip.decompress((R/'q4-all-orbits-results.json.gz').read_bytes()));rows=p['results'];assert len(rows)==131072 and p['all_Q4_orbits_checked']
es,ix,faces=cube(4);stars=[sum((v in e)<<i for i,e in enumerate(es)) for v in range(16)]
non_tree=[i for i in range(32) if i not in {ix[frozenset((v,v^(v&-v)))] for v in range(1,16)}]
assert non_tree==p['non_tree_edge_indices'] and [list(e) for e in es]==p['edge_order']
def canonical(mask):
    signs=[0]*16;cut=0
    for v in range(1,16):
        parent=v^(v&-v);signs[v]=signs[parent]^((mask>>ix[frozenset((parent,v))])&1)
        if signs[v]:cut^=stars[v]
    return mask^cut
assert len({r['CanonicalMask'] for r in rows})==131072
legal_total=sum(r['Legal'] for r in rows)
for r in rows:
    mask=r['Witness'];assert canonical(mask)==r['CanonicalMask']
    assert mask.bit_count()==r['MaxEdges'] and all(mask&f!=f for f,a,b in faces)
    degrees=[0]*16
    for i,(u,v) in enumerate(es):
        if mask>>i&1:degrees[u]+=1;degrees[v]+=1
    D=(sum(d*d for d in degrees)-8*mask.bit_count()+48)//2
    direct=sum((mask&f==0)-(mask&f in (a,b)) for f,a,b in faces)
    assert D==direct==r['MinD'] and D<=0

cuts=[0]*32768
for s in range(1,len(cuts)):
    bit=s&-s;cuts[s]=cuts[s^bit]^stars[bit.bit_length()]
def enumerate_orbit(seed):
    best=-1;low=99;high=-99;valid=0;ties=0
    for cut in cuts:
        mask=seed^cut
        if any(mask&f==f for f,a,b in faces):continue
        valid+=1;e=mask.bit_count()
        if e<best:continue
        d=sum((mask&f==0)-(mask&f in (a,b)) for f,a,b in faces)
        if e>best:best=e;low=high=d;ties=1
        else:low=min(low,d);high=max(high,d);ties+=1
    return valid,best,low,high,ties
byseed={r['CanonicalMask']:r for r in rows};rng=random.Random(861612)
selected=[rows[0],max(rows,key=lambda r:r['MaxEdges']),next(r for r in rows if r['MinD']==0 and r['MaxEdges']==22)]
selected+=rng.sample(rows,5)
for r in selected:
    result=enumerate_orbit(r['CanonicalMask'])
    assert result==tuple(r[k] for k in ('Legal','MaxEdges','MinD','MaxD','Maximizers')),(r,result)
count,stats=count_legal(4);assert count==legal_total
out={'status':'pass','all_witnesses_checked':len(rows),'selected_orbits_independently_exhausted':len(selected),
     'independent_C4free_graph_count':count,'deletion_contraction_cache':stats,
     'maxE_histogram':dict(sorted(Counter(r['MaxEdges'] for r in rows).items())),
     'minD_histogram':dict(sorted(Counter(r['MinD'] for r in rows).items())),
     'seconds':round(time.monotonic()-start,3),
     'scope':'All witness gauges checked; eight orbit maxima replayed independently; aggregate graph count independently matched. Full maxima rely on C# exhaustive run.'}
(R/'independent-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
