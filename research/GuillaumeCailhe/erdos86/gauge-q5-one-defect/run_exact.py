"""Exact 65536-candidate Q5 one-defect gauge optimization, integer only."""
from pathlib import Path
from itertools import combinations
import json,time,hashlib,os,ctypes
if os.name=='nt':
    from ctypes import wintypes
    w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
    w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
    a=ctypes.c_size_t();b=ctypes.c_size_t();w.GetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.POINTER(ctypes.c_size_t),ctypes.POINTER(ctypes.c_size_t)]
    assert w.GetProcessAffinityMask(h,ctypes.byref(a),ctypes.byref(b));w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,a.value&-a.value)
R=Path(__file__).parent;N=32;n=5
even=[v for v in range(N) if v.bit_count()%2==0];odd=[v for v in range(N) if v.bit_count()%2]
edges=[(v,v^(1<<i),-1 if ((v&((1<<i)-1)).bit_count()%2) else 1)
       for v in range(N) for i in range(n) if not v>>i&1]
edges=[(u,v,-s if (u,v)==(0,1) else s) for u,v,s in edges]
neighbors={v:[(u,s) for a,b,s in edges for u in ([b] if a==v else [a] if b==v else [])] for v in odd}
ix={frozenset((u,v)):i for i,(u,v,s) in enumerate(edges)};faces=[]
for i,j in combinations(range(n),2):
    for v in range(N):
        if v&((1<<i)|(1<<j)):continue
        x=v^(1<<i);y=v^(1<<j);z=x^(1<<j)
        ids=[ix[frozenset(p)] for p in [(v,x),(x,z),(z,y),(y,v)]]
        faces.append((sum(1<<e for e in ids),sum(1<<ids[t] for t in (0,2)),sum(1<<ids[t] for t in (1,3))))
best=-1;minD=999;maxD=-999;ties=0;witness=None;count=0;rows=[];start=time.monotonic()
for code in range(1<<15):
    spin=[0]*N;spin[0]=1
    for j,v in enumerate(even[1:]):spin[v]=1 if code>>j&1 else -1
    fields={v:sum(s*spin[u] for u,s in neighbors[v]) for v in odd}
    assert all(h%2 and h!=0 for h in fields.values())
    local=[]
    for center in (-1,1):
        for v in odd:spin[v]=-1 if fields[v]>0 else 1
        spin[1]=center
        if center==1:
            for leaf in (2,4,8,16):
                if spin[leaf+1]==1:spin[leaf]=1
        signed_sum=sum(spin[v]*fields[v] for v in odd)
        assert signed_sum%2==0;e=40-signed_sum//2;count+=1;local.append(e)
        mask=0;degrees=[0]*N
        for i,(u,v,s) in enumerate(edges):
            if s*spin[u]*spin[v]==-1:mask|=1<<i;degrees[u]+=1;degrees[v]+=1
        assert mask.bit_count()==e and all(mask&f!=f for f,a,b in faces)
        D=sum((mask&f==0)-(mask&f in (a,b)) for f,a,b in faces)
        assert sum(d*d for d in degrees)==10*e-160+2*D
        if e>best:best=e;minD=maxD=D;ties=1;witness=(code,center,mask,spin[:],degrees)
        elif e==best:
            ties+=1;maxD=max(maxD,D)
            if D<minD:minD=D;witness=(code,center,mask,spin[:],degrees)
    rows.append(local)
assert count==65536 and witness is not None
code,center,mask,spins,degrees=witness
out={'dimension':5,'anchor':{'vertex':0,'spin':1},'defect_edge':[0,1],
     'candidate_count':count,'outer_assignments':32768,'center_choices':2,
     'maximum_admissible_edges':best,'minimum_D_at_maximum':minD,'maximum_D_at_maximum':maxD,'maximizers':ties,
     'witness':{'outer_code':code,'center_spin':center,'retained_edge_mask_decimal':str(mask),
         'spins':spins,'degrees':degrees,'retained_edges':[[u,v] for i,(u,v,s) in enumerate(edges) if mask>>i&1]},
     'conditional_score_table_sha256':hashlib.sha256(bytes(x for row in rows for x in row)).hexdigest(),
     'seconds':round(time.monotonic()-start,3),
     'scope':'Complete optimization in one Q5 gauge orbit, using proved conditional elimination; no general Erdos86 conclusion.'}
(R/'conditional-scores.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
(R/'result.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='witness'},indent=2))
