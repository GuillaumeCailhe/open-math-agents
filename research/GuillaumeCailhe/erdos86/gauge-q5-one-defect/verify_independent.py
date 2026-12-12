"""Independent optimum check: enumerate all 2^20 reduced spin assignments.

Builds the signing and face clauses independently, tries all five affected
spins, and only eliminates the eleven vertices lying in no even-flux face.
"""
from pathlib import Path
from itertools import combinations
import json,time,hashlib,os,ctypes
if os.name=='nt':
    from ctypes import wintypes
    api=ctypes.WinDLL('kernel32');api.GetCurrentProcess.restype=wintypes.HANDLE;handle=api.GetCurrentProcess()
    api.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert api.SetPriorityClass(handle,0x4000)
    pm=ctypes.c_size_t();sm=ctypes.c_size_t();api.GetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.POINTER(ctypes.c_size_t),ctypes.POINTER(ctypes.c_size_t)]
    assert api.GetProcessAffinityMask(handle,ctypes.byref(pm),ctypes.byref(sm));api.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert api.SetProcessAffinityMask(handle,pm.value&-pm.value)
R=Path(__file__).parent;start=time.monotonic();N=32
J=[[0]*N for _ in range(N)];edges=[]
for direction in range(5):
    for u in range(N):
        v=u^(1<<direction)
        if u>v:continue
        sign=1
        for bit in range(direction):
            if u&(1<<bit):sign=-sign
        if {u,v}=={0,1}:sign=-sign
        J[u][v]=J[v][u]=sign;edges.append((u,v))
faces=[];even_faces=[]
for i,j in combinations(range(5),2):
    for u in range(N):
        if u&((1<<i)|(1<<j)):continue
        f=[u,u^(1<<i),u^(1<<i)^(1<<j),u^(1<<j)];flux=1
        for a,b in zip(f,f[1:]+f[:1]):flux*=J[a][b]
        faces.append(f)
        if flux==1:even_faces.append(f)
assert len(edges)==80 and len(faces)==80 and len(even_faces)==4
A=[v for v in range(N) if v.bit_count()%2==0];B=[v for v in range(N) if v not in A]
affected=sorted({v for f in even_faces for v in f if v in B});free=[v for v in B if v not in affected]
assert affected==[1,2,4,8,16] and len(free)==11
bindex={v:i for i,v in enumerate(affected)}
neighbors={b:[a for a in A if J[a][b]] for b in B}
scores=json.loads((R/'conditional-scores.json').read_text());claimed=json.loads((R/'result.json').read_text())
assert len(scores)==32768
assert hashlib.sha256(bytes(x for row in scores for x in row)).hexdigest()==claimed['conditional_score_table_sha256']
best=-1;low=999;high=-999;maximizers=0;cases=0;legal=0;best_example=None
for code in range(32768):
    spins=[0]*N;spins[0]=1
    for i,a in enumerate(A[1:]):spins[a]=2*((code>>i)&1)-1
    fields={b:sum(J[a][b]*spins[a] for a in neighbors[b]) for b in B}
    assert all(h&1 for h in fields.values())
    outside_energy=-sum(abs(fields[b]) for b in free)
    for b in free:spins[b]=-1 if fields[b]>0 else 1
    forbidden=[]
    for face in even_faces:
        mask=pattern=0;active=True
        for b in face:
            if b not in bindex:continue
            required={-J[a][b]*spins[a] for a in face if J[a][b] and a in A}
            if len(required)!=1:active=False;break
            value=next(iter(required));mask|=1<<bindex[b]
            if value==1:pattern|=1<<bindex[b]
        if active:forbidden.append((mask,pattern))
    conditional=[-1,-1];ways=[0,0]
    for bcode in range(32):
        cases+=1
        if any(bcode&mask==pattern for mask,pattern in forbidden):continue
        legal+=1
        for i,b in enumerate(affected):spins[b]=2*((bcode>>i)&1)-1
        energy=outside_energy+sum(spins[b]*fields[b] for b in affected)
        assert energy%2==0;e=40-energy//2;center=bcode&1
        if e>conditional[center]:conditional[center]=e;ways[center]=1
        elif e==conditional[center]:ways[center]+=1
        if e<best:continue
        degrees=[0]*N;retained=[]
        for a,b in edges:
            if J[a][b]*spins[a]*spins[b]==-1:degrees[a]+=1;degrees[b]+=1;retained.append((a,b))
        assert len(retained)==e
        D=(sum(d*d for d in degrees)-10*e+160)//2
        if e>best:best=e;low=high=D;maximizers=1;best_example=(spins[:],retained)
        else:
            maximizers+=1;high=max(high,D)
            if D<low:low=D;best_example=(spins[:],retained)
    assert conditional==scores[code] and ways==[1,1]
assert cases==1048576
assert (best,low,high,maximizers)==tuple(claimed[k] for k in ('maximum_admissible_edges','minimum_D_at_maximum','maximum_D_at_maximum','maximizers'))
# Independently inspect the published witness by full graph common-neighbor
# checks, its degrees, square D, and the signed-norm identity.
witness=claimed['witness'];spin=witness['spins'];assert len(spin)==N and spin[0]==1 and all(s in (-1,1) for s in spin)
G=[set() for _ in range(N)];kept=[]
for a,b in edges:
    if J[a][b]*spin[a]*spin[b]==-1:G[a].add(b);G[b].add(a);kept.append({a,b})
assert len(kept)==best and all(len(G[a]&G[b])<2 for a,b in combinations(range(N),2))
assert {frozenset(e) for e in witness['retained_edges']}=={frozenset(e) for e in kept}
assert len(witness['retained_edges'])==best
primary_order=sorted(edges,key=lambda edge:(edge[0],(edge[0]^edge[1]).bit_length()))
mask=sum(1<<i for i,(a,b) in enumerate(primary_order) if b in G[a])
assert str(mask)==witness['retained_edge_mask_decimal']
assert [len(g) for g in G]==witness['degrees']
D=0
for face in faces:
    bits=[int(b in G[a]) for a,b in zip(face,face[1:]+face[:1])]
    D+=int(sum(bits)==0)-int(bits in ([1,0,1,0],[0,1,0,1]))
norm=sum(sum(J[a][b]*spin[b] for b in range(N))**2 for a in range(N))
assert D==low and norm==160+8*low
out={'status':'pass','independent_assignments':cases,'admissible_reduced_assignments':legal,
     'all_conditional_center_optima_compared':65536,'each_conditional_center_optimum_unique':True,
     'maximum_edges':best,'minimum_D_at_maximum':low,'maximum_D_at_maximum':high,'maximizers':maximizers,
     'witness_common_neighbor_check':True,'witness_signed_norm_squared':norm,
     'witness_edge_list_and_mask_match':True,
     'even_flux_faces':even_faces,'affected_B_vertices':affected,
     'seconds':round(time.monotonic()-start,3),
     'source_sha256':{name:hashlib.sha256((R/name).read_bytes()).hexdigest() for name in ('run_exact.py','verify_independent.py')},
     'scope':'Complete optimum in one Q5 orbit by independent larger reduced enumeration. No all-orbit or asymptotic conclusion.'}
(R/'independent-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
