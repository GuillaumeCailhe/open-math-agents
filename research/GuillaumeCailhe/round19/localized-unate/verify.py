"""Small exact checks. Standard library only; no default file writes."""
import ctypes, itertools, json, os, time
if not __debug__:
    raise RuntimeError("Assertions must be enabled")
if os.name == "nt":
    from ctypes import wintypes
    kernel=ctypes.WinDLL("kernel32",use_last_error=True)
    kernel.GetCurrentProcess.argtypes=[]
    kernel.GetCurrentProcess.restype=wintypes.HANDLE
    kernel.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD]
    kernel.SetPriorityClass.restype=wintypes.BOOL
    kernel.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t]
    kernel.SetProcessAffinityMask.restype=wintypes.BOOL
    handle=kernel.GetCurrentProcess()
    if not kernel.SetPriorityClass(handle,0x4000):
        raise ctypes.WinError(ctypes.get_last_error())
    if not kernel.SetProcessAffinityMask(handle,1):
        raise ctypes.WinError(ctypes.get_last_error())

def unate(values, free, fixed=0):
    for j in free:
        diffs={values[x^(1<<j)]-values[x]
               for x in range(len(values))
               if not (x>>j)&1 and x & ~sum(1<<k for k in free)==fixed}
        if 1 in diffs and -1 in diffs:
            return False
    return True

def main():
    start=time.perf_counter()
    local=0
    for a,b,c,d in itertools.product(range(2),repeat=4):
        ok=abs(a-b)+abs(c-d)>=a+b+c+d-2
        assert ok == (not (a and b and c and d))
        local+=ok
    n=3; v=1<<n
    edges=[(x,i) for x in range(v) for i in range(n) if not (x>>i)&1]
    faces=[(x,i,j) for i in range(n) for j in range(i+1,n)
           for x in range(v) if not (x>>i)&1 and not (x>>j)&1]
    candidates={}
    approx_checks=0; fourier_checks=0
    for i in range(n):
        other=[j for j in range(n) if j!=i]
        allfunctions=[]
        for bits in itertools.product(range(2),repeat=4):
            values=tuple(bits[sum(((x>>j)&1)<<k for k,j in enumerate(other))]
                         for x in range(v))
            allfunctions.append(values)
            signs=[2*z-1 for z in values]
            coeff=[sum(signs[x]*(-1 if (x&a).bit_count()&1 else 1)
                       for x in range(v)) for a in range(v)]
            lhs=sum(sum(values[x]!=values[x^(1<<j)] for x in range(v)) for j in other)
            rhs=sum(a.bit_count()*q*q for a,q in enumerate(coeff))
            assert lhs*v==rhs
            assert sum(q*q for q in coeff)==v*v
            for degree in range(n):
                tail=sum(q*q for a,q in enumerate(coeff) if a.bit_count()>degree)
                assert lhs*v<=degree*v*v+(n-1-degree)*tail
                fourier_checks+=1
        good=[f for f in allfunctions if unate(f,other)]
        assert len(good)==14
        candidates[i]=good
        for f in allfunctions:
            for g in good:
                error=sum(a!=b for a,b in zip(f,g))
                for j in other:
                    inf_f=sum(f[x]!=f[x^(1<<j)] for x in range(v))
                    inf_g=sum(g[x]!=g[x^(1<<j)] for x in range(v))
                    assert inf_f<=inf_g+2*error
                    approx_checks+=1
    graphs=0; subset_checks=0; unate_checks=0; robust_checks=0
    for mask in range(1<<len(edges)):
        keep={e for k,e in enumerate(edges) if (mask>>k)&1}
        f=[tuple(int((x & ~(1<<i),i) in keep) for x in range(v)) for i in range(n)]
        if any(f[i][x] and f[j][x] and f[i][x^(1<<j)] and f[j][x^(1<<i)]
               for x,i,j in faces):
            continue
        graphs+=1
        weights=[sum(a) for a in f]
        for selection in range(1,1<<n):
            S=[i for i in range(n) if (selection>>i)&1]
            m=len(S)
            influence=sum(sum(f[i][x]!=f[i][x^(1<<j)] for x in range(v))
                          for i in S for j in S if j!=i)
            numerator=2*sum(weights[i] for i in S)-m*v
            assert influence>=(m-1)*numerator
            subset_checks+=1
            fibre_unate=True
            outside=[j for j in range(n) if j not in S]
            for i in S:
                free=[j for j in S if j!=i]
                fixedcoords=outside+[i]
                for bits in itertools.product(range(2),repeat=len(fixedcoords)):
                    fixed=sum(b<<j for b,j in zip(bits,fixedcoords))
                    if not unate(f[i],free,fixed):
                        fibre_unate=False
            if fibre_unate:
                if numerator>0:
                    assert numerator*numerator<=m*v*v
                unate_checks+=1
        errors=[min(sum(a!=b for a,b in zip(f[i],g)) for g in candidates[i])
                for i in range(n)]
        numerator=2*sum(weights)-n*v-2*sum(errors)
        if numerator>0:
            assert numerator*numerator*(n-1)<=n*n*v*v
        robust_checks+=1
    assert graphs==2902
    tournament_checks=0; shattering_checks=0
    for h in range(1,4):
        dim=h+(1<<h)
        incoming=[set() for _ in range(dim)]
        for i in range(dim):
            for j in range(i+1,dim):
                if i<h and j>=h:
                    forward=bool(((j-h)>>i)&1)
                else:
                    forward=True
                incoming[j if forward else i].add(i if forward else j)
        assert sum(map(len,incoming))==dim*(dim-1)//2
        # Each oriented pair supplies a literal making one parallel edge zero.
        for i in range(dim):
            for j in range(i+1,dim):
                assert (j in incoming[i]) != (i in incoming[j])
                tournament_checks+=1
        points=[((1<<dim)-1)^(1<<k) for k in range(h)]
        traces={tuple(int(all((x>>j)&1 for j in incoming[i])) for x in points)
                for i in range(h,dim)}
        assert len(traces)==1<<h
        shattering_checks+=1
    return {"ok":True,"legal_local_patterns":local,"full_square_rejected":True,
            "C4_free_Q3":graphs,"localized_subset_checks":subset_checks,
            "fibre_unate_subset_checks":unate_checks,
            "robust_graph_checks":robust_checks,"approximation_derivative_checks":approx_checks,
            "Fourier_tail_checks":fourier_checks,"tournament_pair_checks":tournament_checks,
            "tournament_shattering_examples":shattering_checks,
            "seconds":time.perf_counter()-start}
if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True))
