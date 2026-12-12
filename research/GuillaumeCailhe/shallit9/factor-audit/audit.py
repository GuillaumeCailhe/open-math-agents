"""Independent partition/ancestry fuzzing. No source or cache writes in live folder."""
import os,sys,types,hashlib,json,random,itertools
from pathlib import Path
sys.dont_write_bytecode=True
BASE=Path(__file__).resolve().parent
SRC=BASE.parent/'factor-scan'/'factor_scan.py'
source=SRC.read_text()
f=types.ModuleType('factor_scan_audit');f.__file__=str(SRC)
exec(compile(source.replace('cache=True','cache=False'),str(BASE/'uncached_source.py'),'exec'),f.__dict__)
np=f.np
f.low_cpu()
rng=random.Random(147920)
counts={'words':0,'suffixes':0,'partition_positions':0,'synthetic_recurrences':0,'determinants':0,'expiry_classes':0}

def detmod(a,k,n,p):
    A=[[int(a[k+i+j])%p for j in range(n)] for i in range(n)];d=1
    for j in range(n):
        pivot=next((i for i in range(j,n) if A[i][j]),None)
        if pivot is None:return 0
        if pivot!=j:A[pivot],A[j]=A[j],A[pivot];d=-d
        v=A[j][j];d=d*v%p;v=pow(v,-1,p)
        for i in range(j+1,n):
            ratio=A[i][j]*v%p
            for c in range(j,n):A[i][c]=(A[i][c]-ratio*A[j][c])%p
    return d%p

def check(a):
    a=np.array(a,np.uint8);m=len(a);N=(m+1)//2;p=f.M61
    sa,lcp,b,o,_=f.prepare(a,N)
    assert sa.tolist()==sorted(range(m),key=lambda k:tuple(a[k:]))
    for i in range(1,m):
        u,v=map(int,(sa[i-1],sa[i]));h=0
        while u+h<m and v+h<m and a[u+h]==a[v+h]:h+=1
        assert h==lcp[i]
    counts['suffixes']+=m
    s=f.initial_state(a,b);older=s['labels'].copy()
    # Synthetic nonzero row values let partition and denominator ancestry be
    # checked well past the real determinants' first zero in periodic words.
    for row in range(2,N+1):
        before=s['labels'].copy();count=int(s['meta'][1])
        s['prev'][:count]=[rng.randrange(1,1000000) for _ in range(count)]
        s['pp'][:count]=[rng.randrange(1,1000000) for _ in range(count)]
        pv=s['prev'].copy();pp=s['pp'].copy()
        result=f.advance_state(a,sa,b,o,s,row,p)
        values=s['current'] if result[-1] else s['prev']
        valid=m-2*row+2;byfactor={};byid={}
        for k in range(valid):
            cid=int(s['labels'][k]);factor=tuple(a[k:k+2*row-1])
            assert byfactor.setdefault(factor,cid)==cid
            assert byid.setdefault(cid,factor)==factor
            # Look up prior values with SAVED position labels, no ancestor code.
            numerator=(int(pv[before[k]])*int(pv[before[k+2]])-int(pv[before[k+1]])**2)%p
            denominator=1 if row==2 else int(pp[older[k+2]])
            expected=numerator*pow(denominator,-1,p)%p
            assert int(values[cid])==expected,(row,k,cid)
            counts['synthetic_recurrences']+=1
        for cid in range(int(s['meta'][1])):
            lo,hi=map(int,(s['left'][cid],s['right'][cid]))
            assert lo<hi
            positions=[int(v) for v in sa[lo:hi]]
            assert all(int(s['labels'][k])==cid for k in positions)
            validity=[k<valid for k in positions]
            assert len(set(validity))==1 # no expired suffix can hide valid factor
            if not validity[0]:counts['expiry_classes']+=1
        counts['partition_positions']+=valid;older=before
        if result[-1]:
            # Synthetic experiments deliberately continue past structural zeros.
            # Next iteration overwrites pp/prev with fresh nonzero fake values;
            # this is NOT a legal continuation of actual Hankel determinants.
            s['pp'],s['prev'],s['current']=s['prev'],s['current'],s['pp']
            s['meta'][-1]=0
    # Real arithmetic checked against independent modular Gaussian elimination,
    # including the first zero row (the production scanner must stop there).
    s=f.initial_state(a,b)
    for row in range(2,min(N,8)+1):
        out=f.advance_state(a,sa,b,o,s,row,p)
        values=s['current'] if out[-1] else s['prev']
        for k in range(m-2*row+2):
            assert int(values[s['labels'][k]])==detmod(a,k,row,p)
            counts['determinants']+=1
        if out[-1]:break
    counts['words']+=1

# All four symbols deliberately present: the production initializer is specific
# to alphabet 1..4 with all symbols present, not a general arbitrary alphabet API.
for tail in itertools.product((1,2),repeat=7):check((1,2,3,4)+tail)
for period in ((1,2,3,4),(4,3,2,1),(1,1,2,2,3,3,4,4),(1,2,1,2,3,4)):
    for length in (17,31,64,127):check((period*((length+len(period)-1)//len(period)))[:length])
for repeat in range(100):
    length=rng.randrange(12,100);a=[1,2,3,4]+[rng.randrange(1,5) for _ in range(length-4)]
    rng.shuffle(a);check(a)
for length in (25,64,129,256):check(f.word(length))
sys.modules['factor_scan']=f
camp=types.ModuleType('campaign_audit');camp.__file__=str(SRC.parent/'campaign.py')
exec(compile((SRC.parent/'campaign.py').read_text(),str(BASE/'campaign_in_memory.py'),'exec'),camp.__dict__)
a=f.word(800);sa,lcp,b,o,_=f.prepare(a,64);state=f.initial_state(a,b)
for row in (2,3,7,19,33):f.advance_state(a,sa,b,o,state,row,f.M61)
metadata={'source_hashes':camp.source_hashes(),'target_order':64,'modulus':f.M61}
receipt=camp.save_checkpoint(BASE/'independent-checkpoint.npz',a,sa,lcp,b,o,state,metadata)
arrays,restored,loaded=camp.load_checkpoint(BASE/'independent-checkpoint.npz')
for key in state:assert np.array_equal(state[key],restored[key])
f.advance_state(a,sa,b,o,restored,64,f.M61)
fresh=f.initial_state(a,b);f.advance_state(a,sa,b,o,fresh,64,f.M61)
for key in fresh:assert np.array_equal(fresh[key],restored[key])
out={'status':'PASS','source_sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),
     'instrumentation':'Only Numba cache=True replaced by cache=False in memory; no live files written.',
     'counts':counts,'checkpoint_roundtrip_then_all_state_equal_to_fresh':True,
     'scope':'Finite, bug-oriented independent tests; not an infinite-order theorem.'}
(BASE/'audit-result.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
