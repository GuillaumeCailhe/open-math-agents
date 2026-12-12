"""Bounded exact checks for the directional packing note; no file writes."""
import itertools, json, os, time
if not __debug__:
    raise RuntimeError("Assertions must be enabled")
if os.name == 'nt':
    import ctypes
    from ctypes import wintypes
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel.GetCurrentProcess.argtypes = []
    kernel.GetCurrentProcess.restype = wintypes.HANDLE
    kernel.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    kernel.SetPriorityClass.restype = wintypes.BOOL
    kernel.SetProcessAffinityMask.argtypes = [wintypes.HANDLE, ctypes.c_size_t]
    kernel.SetProcessAffinityMask.restype = wintypes.BOOL
    handle = kernel.GetCurrentProcess()
    if not kernel.SetPriorityClass(handle, 0x4000):
        raise ctypes.WinError(ctypes.get_last_error())
    if not kernel.SetProcessAffinityMask(handle, 1):
        raise ctypes.WinError(ctypes.get_last_error())

def square(a,b,c,d):
    lhs=2*(a+b+c+d)
    rhs=4+abs(a-c)+abs(a-d)+abs(b-c)+abs(b-d)
    return lhs<=rhs

def main():
    start=time.perf_counter()
    legal=0
    for bits in itertools.product(range(2),repeat=4):
        ok=square(*bits)
        assert ok == (not all(bits))
        legal+=ok
    n=3
    edges=[(x,i) for x in range(1<<n) for i in range(n) if not (x>>i)&1]
    faces=[(x,i,j) for i in range(n) for j in range(i+1,n)
           for x in range(1<<n) if not (x>>i)&1 and not (x>>j)&1]
    count=0; pair_checks=0
    for mask in range(1<<len(edges)):
        keep={e for k,e in enumerate(edges) if (mask>>k)&1}
        def f(x,i):
            return (x & ~(1<<i),i) in keep
        if any(f(x,i) and f(x,j) and f(x^(1<<j),i) and f(x^(1<<i),j)
               for x,i,j in faces):
            continue
        count+=1
        weights=[sum(f(x,i) for x in range(1<<n)) for i in range(n)]
        for i in range(n):
            for j in range(i+1,n):
                distance=sum(f(x,i)!=f(x,j) for x in range(1<<n))
                assert distance>=weights[i]+weights[j]-(1<<n)
                pair_checks+=1
    assert count==2902
    shattered = 0
    for dim in range(2, 33):
        d = dim.bit_length()-1
        points=[]
        for k in range(d):
            x=0; last=0
            for i in range(1,dim):
                parity = 1-((((1<<d)-1)^i)>>k & 1)
                x |= (parity^last)<<(i-1)
                last=parity
            points.append(x)
        traces=set()
        for i in range(dim):
            trace=tuple(1-((x & ((1<<i)-1)).bit_count()&1) for x in points)
            traces.add(trace)
        assert len(traces)==1<<d
        shattered+=1
    return {"ok":True,"legal_square_patterns":legal,"rejected_full_square":True,
            "all_Q3_edge_sets":1<<len(edges),"C4_free_Q3":count,
            "direction_pair_checks":pair_checks,"triangular_shattering_dimensions":shattered,
            "seconds":time.perf_counter()-start,
            "scope":"finite algebra checks; all-dimension result rests on written proof"}
if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True))
