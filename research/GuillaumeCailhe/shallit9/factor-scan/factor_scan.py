"""Exact suffix-array factor classes for modular Hankel condensation.

Prototype: 31-bit primes and 2^61-1. Numba is read from the sibling research vendor;
no sibling files are imported or changed. No probabilistic factor hashes.
"""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMBA_NUM_THREADS'):
    os.environ[key]='1'
os.environ['PYTHONDONTWRITEBYTECODE']='1'
import sys,time,json,argparse,ctypes,hashlib
from pathlib import Path
BASE=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(BASE.parent/'vendor'))
import numpy as np
from numba import njit
M61=2305843009213693951

def low_cpu():
    if os.name!='nt':return
    from ctypes import wintypes
    w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
    w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
    w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)

def word(length):
    table=np.array([[1,2],[2,3],[1,4],[3,2]],np.uint8);a=np.array([1],np.uint8)
    while len(a)<length:a=table[a-1].ravel()
    return a[:length]

def cover_length(order):
    power=1
    while 2*order-2>power:power*=2
    return 25*power

def suffix_array(a):
    """Prefix doubling with exact integer pair keys, sentinel rank zero."""
    m=len(a);rank=a.astype(np.int64);stride=1
    while True:
        shifted=np.zeros(m,np.int64)
        shifted[:-stride]=rank[stride:]
        keys=rank*(m+1)+shifted
        sa=np.argsort(keys,kind='stable').astype(np.int32)
        ordered=keys[sa]
        different=np.empty(m,np.bool_);different[0]=True;different[1:]=ordered[1:]!=ordered[:-1]
        ranks=np.cumsum(different,dtype=np.int64)
        rank=np.empty(m,np.int64);rank[sa]=ranks
        if int(ranks[-1])==m:return sa
        stride*=2
        assert stride<m

@njit(cache=True)
def lcp_array(a,sa):
    m=len(a);rank=np.empty(m,np.int32)
    for i in range(m):rank[sa[i]]=i
    lcp=np.zeros(m,np.int32);height=0
    for i in range(m):
        r=rank[i]
        if r==0:height=0;continue
        j=sa[r-1]
        while i+height<m and j+height<m and a[i+height]==a[j+height]:height+=1
        lcp[r]=height
        if height:height-=1
    return lcp

def events(lcp,order):
    births=(lcp.astype(np.int64)+1)//2+1
    ids=np.flatnonzero((births>=2)&(births<=order)).astype(np.int32)
    # Sort first by row, then by boundary position within that row.
    perm=np.lexsort((ids,births[ids]));ids=ids[perm]
    counts=np.bincount(births[ids],minlength=order+1)
    offsets=np.empty(order+2,np.int64);offsets[0]=0
    np.cumsum(counts[:order+1],out=offsets[1:])
    return ids,offsets

@njit(cache=True)
def mul61(a,b):
    # Same exact backend as sibling hankel_scan.py, SHA256 recorded in README.
    mask31=2147483647;mask30=1073741823;mod=2305843009213693951
    a0=a&mask31;a1=a>>31;b0=b&mask31;b1=b>>31
    lo=a0*b0;cross=a0*b1+a1*b0;hi=a1*b1
    r=(lo&mod)+(lo>>61)+((cross&mask30)<<31)+(cross>>30)+2*hi
    r=(r&mod)+(r>>61)
    if r>=mod:r-=mod
    return r

@njit(cache=True,inline='always')
def multiply(a,b,p):
    if p==M61:return mul61(a,b)
    return a*b%p

@njit(cache=True)
def power_mod(a,b,p):
    out=1
    while b:
        if b&1:out=multiply(out,a,p)
        a=multiply(a,a,p);b//=2
    return out

@njit(cache=True)
def ancestor(cid,row,parent,birth):
    steps=0
    while birth[cid]>row:
        cid=parent[cid];steps+=1
    return cid,steps

@njit(cache=True)
def baseline_step(pp,prev,p):
    size=len(prev)-2;prefix=np.empty(size+1,np.int64);prefix[0]=1
    for k in range(size):prefix[k+1]=multiply(prefix[k],pp[k+2],p)
    inv=power_mod(prefix[size],p-2,p);nxt=np.empty(size,np.int64)
    for k in range(size-1,-1,-1):
        invden=multiply(inv,prefix[k],p);inv=multiply(inv,pp[k+2],p)
        numerator=(multiply(prev[k],prev[k+2],p)-multiply(prev[k+1],prev[k+1],p))%p
        nxt[k]=multiply(numerator,invden,p)
    return nxt

@njit(cache=True)
def baseline(a,order,p):
    pp=np.ones(len(a)+2,np.int64);prev=a.astype(np.int64);cells=len(a)
    for row in range(2,order+1):
        nxt=baseline_step(pp,prev,p)
        if np.any(nxt==0):return nxt,row,cells+len(nxt),True
        pp,prev=prev,nxt;cells+=len(nxt)
    return prev,order,cells,False

def initial_state(a,boundaries,validate=False):
    m=len(a);capacity=4+len(boundaries)
    labels=a.astype(np.int32)-1
    parent=np.arange(capacity,dtype=np.int32);birth=np.ones(capacity,np.int32)
    left=np.zeros(capacity,np.int32);right=np.zeros(capacity,np.int32)
    for i in range(m):right[a[i]-1]+=1
    run=0
    for c in range(4):
        size=right[c];left[c]=run;right[c]=run+size;run+=size
    count=4
    # Every activated SA boundary adds exactly one class. ID storage therefore
    # needs only the final class count, rather than the much larger cover size.
    pp=np.zeros(capacity,np.int64);prev=np.zeros(capacity,np.int64);current=np.zeros(capacity,np.int64)
    for c in range(4):prev[c]=c+1
    basepp=np.ones(m+2 if validate else 0,np.int64)
    baseprev=a.astype(np.int64) if validate else np.empty(0,np.int64)
    return dict(labels=labels,parent=parent,birth=birth,left=left,right=right,
        pp=pp,prev=prev,current=current,basepp=basepp,baseprev=baseprev,
        meta=np.array([1,4,4,0,0,m,0],np.int64))

@njit(cache=True)
def advance(a,sa,boundaries,offsets,meta,labels,parent,birth,left,right,pp,prev,current,basepp,baseprev,end_order,p,validate):
    m=len(a);capacity=len(parent)
    start_row,count,unique_cells,relabellings,max_steps,comparisons,oldzeros=meta
    assert oldzeros==0
    active=np.empty(capacity,np.int32);prefix=np.empty(capacity+1,np.int64);denoms=np.empty(capacity,np.int32)
    nums=np.empty(capacity,np.int64)
    for row in range(start_row+1,end_order+1):
        begin=offsets[row];end=offsets[row+1];pos=begin
        while pos<end:
            b=boundaries[pos];cid=labels[sa[b]];start=pos
            while pos<end and labels[sa[boundaries[pos]]]==cid:pos+=1
            # All cuts of this old class are handled together, so no same-row
            # parent chains are introduced. Choose the globally largest child.
            lo=left[cid];hi=right[cid];bestlo=lo;besthi=boundaries[start];oldlo=lo
            for j in range(start,pos):
                cut=boundaries[j]
                if cut-oldlo>besthi-bestlo:bestlo=oldlo;besthi=cut
                oldlo=cut
            if hi-oldlo>besthi-bestlo:bestlo=oldlo;besthi=hi
            oldlo=lo
            for j in range(start,pos+1):
                cut=hi if j==pos else boundaries[j]
                if oldlo!=bestlo:
                    new=count;count+=1;parent[new]=cid;birth[new]=row
                    left[new]=oldlo;right[new]=cut
                    for z in range(oldlo,cut):labels[sa[z]]=new
                    relabellings+=cut-oldlo
                oldlo=cut
            left[cid]=bestlo;right[cid]=besthi
        length=2*row-1;valid=m-length+1;size=0;prefix[0]=1
        for cid in range(count):
            k=sa[left[cid]]
            if k>=valid:continue
            active[size]=cid
            i0,s0=ancestor(labels[k],row-1,parent,birth)
            i1,s1=ancestor(labels[k+1],row-1,parent,birth)
            i2,s2=ancestor(labels[k+2],row-1,parent,birth)
            max_steps=max(max_steps,s0,s1,s2)
            nums[size]=(multiply(prev[i0],prev[i2],p)-multiply(prev[i1],prev[i1],p))%p
            if row==2:denom=1;denoms[size]=-1
            else:
                did,steps=ancestor(labels[k+2],row-2,parent,birth)
                max_steps=max(max_steps,steps);denom=pp[did];denoms[size]=did
                assert denom!=0
            prefix[size+1]=multiply(prefix[size],denom,p);size+=1
        inv=power_mod(prefix[size],p-2,p)
        zeros=0
        for j in range(size-1,-1,-1):
            denominator=1 if row==2 else pp[denoms[j]]
            invden=multiply(inv,prefix[j],p);inv=multiply(inv,denominator,p)
            value=multiply(nums[j],invden,p);current[active[j]]=value
            if value==0:zeros+=1
        unique_cells+=size
        if validate:
            basenext=baseline_step(basepp,baseprev,p)
            assert len(basenext)==valid
            for k in range(valid):assert basenext[k]==current[labels[k]]
            comparisons+=valid;basepp,baseprev=baseprev,basenext
        if zeros:
            meta[:]=np.array([row,count,unique_cells,relabellings,max_steps,comparisons,zeros],np.int64)
            return pp,prev,current,basepp,baseprev
        pp,prev,current=prev,current,pp
    meta[:]=np.array([end_order,count,unique_cells,relabellings,max_steps,comparisons,0],np.int64)
    return pp,prev,current,basepp,baseprev

def advance_state(a,sa,boundaries,offsets,state,end_order,p,validate=False):
    names=('labels','parent','birth','left','right','pp','prev','current','basepp','baseprev')
    arrays=advance(a,sa,boundaries,offsets,state['meta'],*(state[name] for name in names),end_order,p,validate)
    for name,array in zip(('pp','prev','current','basepp','baseprev'),arrays):state[name]=array
    row,count,cells,relabels,steps,comparisons,zeros=map(int,state['meta'])
    values=state['current'] if zeros else state['prev']
    return values,state['labels'],count,row,cells,relabels,steps,comparisons,zeros

def scan(a,sa,boundaries,offsets,order,p,validate=False):
    return advance_state(a,sa,boundaries,offsets,initial_state(a,boundaries,validate),order,p,validate)

def prepare(a,order):
    t=time.perf_counter();sa=suffix_array(a);lcp=lcp_array(a,sa)
    boundary,offset=events(lcp,order)
    return sa,lcp,boundary,offset,time.perf_counter()-t

def benchmark(order,validate=True,p=2147483629):
    a=word(cover_length(order))
    sa,lcp,b,o,prep=prepare(a,order)
    t=time.perf_counter();result=scan(a,sa,b,o,order,p,False);factor_seconds=time.perf_counter()-t
    t=time.perf_counter();base=baseline(a,order,p);base_seconds=time.perf_counter()-t
    values,labels,count,row,cells,relabels,steps,comparisons,zeros=result
    if validate:
        checked=scan(a,sa,b,o,order,p,True)
        assert checked[-1]==0;comparisons=checked[-2]
    assert zeros==0 and not base[-1] and row==order
    valid=len(a)-2*order+2
    assert np.array_equal(values[labels[:valid]],base[0])
    return {'order':order,'cover_length':len(a),'modulus':p,'classes_including_inactive':int(count),
        'unique_residues':int(cells),'baseline_residues':int(base[2]),'positions_relabelled':int(relabels),
        'maximum_parent_steps':int(steps),'all_row_residue_comparisons':int(comparisons),
        'preparation_seconds':prep,'factor_scan_seconds':factor_seconds,'baseline_seconds':base_seconds,
        'scan_speedup':base_seconds/factor_seconds,'total_speedup':base_seconds/(prep+factor_seconds),
        'final_full_row_sha256':hashlib.sha256(base[0].tobytes()).hexdigest(),
        'scope':'Finite exact modular comparison; prime zeros would require separate integer checks.'}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--order',type=int,default=128);ap.add_argument('--prime',type=int,default=2147483629);ap.add_argument('--no-validation',action='store_true');arg=ap.parse_args()
    low_cpu()
    # Compile all kernels separately from reported times.
    a=word(100);sa,lcp,b,o,_=prepare(a,4);scan(a,sa,b,o,4,2147483629,True);baseline(a,4,2147483629)
    out=benchmark(arg.order,not arg.no_validation,arg.prime)
    (BASE/f'benchmark-{arg.order}.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2),flush=True)
