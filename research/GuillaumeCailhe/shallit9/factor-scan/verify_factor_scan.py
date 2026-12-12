"""Independent small exact checks, plus original scanner source comparison."""
import os
os.environ['PYTHONDONTWRITEBYTECODE']='1'
import sys,ast,json,time,hashlib,statistics,random
from pathlib import Path
sys.dont_write_bytecode=True
import factor_scan as f
import numpy as np
from numba import njit
BASE=Path(__file__).parent

def bareiss(a,k,n):
    if not n:return 1
    m=[[int(a[k+i+j]) for j in range(n)] for i in range(n)];last=1;sign=1
    for j in range(n-1):
        pivot=next((r for r in range(j,n) if m[r][j]),None)
        if pivot is None:return 0
        if pivot!=j:m[pivot],m[j]=m[j],m[pivot];sign=-sign
        p=m[j][j]
        for r in range(j+1,n):
            for c in range(j+1,n):
                q,remainder=divmod(p*m[r][c]-m[r][j]*m[j][c],last)
                assert remainder==0;m[r][c]=q
            m[r][j]=0
        last=p
    return sign*m[-1][-1]

def source_baseline():
    path=BASE.parent/'hankel_scan.py';source=path.read_text(encoding='utf-8-sig')
    tree=ast.parse(source)
    nodes=[]
    for node in tree.body:
        if isinstance(node,ast.FunctionDef) and node.name in ('modpow','chunk','mul61','pow61','chunk61'):
            for dec in node.decorator_list:
                for kw in dec.keywords:
                    if kw.arg=='cache':kw.value=ast.Constant(False)
            nodes.append(node)
    module=ast.fix_missing_locations(ast.Module(body=nodes,type_ignores=[]))
    ns={'np':np,'njit':njit,'M61':f.M61,'__name__':'original_baseline_no_cache'}
    exec(compile(module,str(BASE/'extracted_original_baseline.py'),'exec'),ns)
    return ns['chunk'],ns['chunk61'],hashlib.sha256(source.encode()).hexdigest()

def original_run(chunk,a,order,p):
    return chunk(np.ones(len(a)+2,np.int64),a.astype(np.int64),1,order-1,p)

def main():
    f.low_cpu();p=2147483629
    checks=0
    for size in (16,31,64,127,256):
        a=f.word(size);sa=f.suffix_array(a);lcp=f.lcp_array(a,sa)
        want=sorted(range(size),key=lambda k:bytes(a[k:]))
        assert sa.tolist()==want
        for i in range(1,size):
            x,y=int(sa[i-1]),int(sa[i]);h=0
            while x+h<size and y+h<size and a[x+h]==a[y+h]:h+=1
            assert lcp[i]==h
        checks+=size
    a=f.word(512);sa,lcp,b,o,_=f.prepare(a,64);factor_checks=0;det_checks=0
    for order in range(1,65):
        # Event buffers are truncated at the requested final row, as production.
        bb,oo=f.events(lcp,order)
        result=f.scan(a,sa,bb,oo,order,p,True);values,labels=result[:2]
        assert result[-1]==0 and result[-3]<=2
        valid=len(a)-2*order+2;byword={};byid={}
        for k in range(valid):
            word=bytes(a[k:k+2*order-1]);cid=int(labels[k])
            assert word not in byword or byword[word]==cid
            assert cid not in byid or byid[cid]==word
            byword[word]=cid;byid[cid]=word;factor_checks+=1
        if order<=16:
            for k in range(0,valid,17):
                assert int(values[labels[k]])==bareiss(a,k,order)%p;det_checks+=1
    chunk,chunk61,source_sha=source_baseline();a=f.word(100);original_run(chunk,a,4,p);original_run(chunk61,a,4,f.M61)
    rng=random.Random(8675309)
    for repeat in range(10000):
        x=rng.randrange(f.M61);y=rng.randrange(f.M61)
        assert f.mul61(x,y)==x*y%f.M61
    for x in (1,2,3,4,17,f.M61-1,f.M61-2):assert f.power_mod(x,f.M61-2,f.M61)==pow(x,f.M61-2,f.M61)
    lucas=4
    for repeat in range(59):lucas=(lucas*lucas-2)%f.M61
    assert lucas==0
    benches=[]
    for order,p in ((128,p),(512,p),(2048,p),(512,f.M61),(2048,f.M61)):
        a=f.word(f.cover_length(order));sa,lcp,b,o,prep=f.prepare(a,order)
        factor_times=[];original_times=[]
        for repeat in range(3):
            t=time.perf_counter();res=f.scan(a,sa,b,o,order,p,False);factor_times.append(time.perf_counter()-t)
            runner=chunk61 if p==f.M61 else chunk
            t=time.perf_counter();old=original_run(runner,a,order,p);original_times.append(time.perf_counter()-t)
            assert res[-1]==0 and old[-1]==0 and old[2]==order
            valid=len(a)-2*order+2
            assert np.array_equal(res[0][res[1][:valid]],old[1])
        ft=statistics.median(factor_times);bt=statistics.median(original_times)
        benches.append({'order':order,'modulus':p,'cover_length':len(a),'factor_seconds_median3':ft,
            'original_chunk_seconds_median3':bt,'preparation_seconds':prep,
            'scan_speedup':bt/ft,'total_speedup':bt/(ft+prep),
            'unique_residues':int(res[4]),'baseline_residues':len(a)*order-order*(order-1),
            'class_count':int(res[2]),'positions_relabelled':int(res[5]),'maximum_parent_steps':int(res[6]),
            'id_storage_capacity':4+len(b)})
        print(json.dumps(benches[-1]),flush=True)
    out={'suffixes_bruteforce_checked':checks,'factor_positions_exactly_checked':factor_checks,
        'independent_bareiss_cells':det_checks,'m61_products_checked':10000,'m61_inverse_checks':7,'m61_lucas_lehmer_pass':True,'original_source_sha256_utf8':source_sha,
        'original_source_extraction':'Only decorators cache=True changed to False; no source file executed/imported or modified.',
        'benchmarks':benches,'status':'PASS','scope':'Finite correctness and one-CPU warm benchmarks, no large campaign launched.'}
    (BASE/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2),flush=True)

if __name__=='__main__':main()
