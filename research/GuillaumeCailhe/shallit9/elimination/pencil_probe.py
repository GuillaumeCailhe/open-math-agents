"""Find and exactly bracket real singularities of the output-weight pencil.
Floating eigenvalues only propose rational brackets; Bareiss certifies signs.
"""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
import json,math,time,ctypes
from pathlib import Path
import numpy as np
from scipy.linalg import eigvals
if os.name=='nt':
    from ctypes import wintypes
    win=ctypes.WinDLL('kernel32',use_last_error=True)
    win.GetCurrentProcess.restype=wintypes.HANDLE;handle=win.GetCurrentProcess()
    win.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert win.SetPriorityClass(handle,0x4000)
    pm=ctypes.c_size_t();sm=ctypes.c_size_t()
    win.GetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.POINTER(ctypes.c_size_t),ctypes.POINTER(ctypes.c_size_t)]
    assert win.GetProcessAffinityMask(handle,ctypes.byref(pm),ctypes.byref(sm))
    win.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t]
    assert win.SetProcessAffinityMask(handle,pm.value&-pm.value)
ROOT=Path(__file__).parent
E=(1,2,1,3);O=(2,3,4,2)
def term(i):
    x=1
    for bit in format(i,'b'):x=(O if bit=='1' else E)[x-1]
    return x
word=[term(i) for i in range(200)]
base=(1,2,1,2);weight=(0,0,1,1)
def det(a):
    a=[r[:] for r in a];n=len(a);sign=1;old=1
    for k in range(n-1):
        if not a[k][k]:
            r=next((r for r in range(k+1,n) if a[r][k]),None)
            if r is None:return 0
            a[k],a[r]=a[r],a[k];sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                v=a[i][j]*pivot-a[i][k]*a[k][j]
                assert v%old==0;a[i][j]=v//old
        for i in range(k+1,n):a[i][k]=0
        old=pivot
    return sign*a[-1][-1]
def scaled_det(k,n,p,q):
    return det([[q*base[word[k+i+j]-1]+p*weight[word[k+i+j]-1] for j in range(n)] for i in range(n)])

start=time.monotonic();proposals=[];matrices=0
for n in range(2,25):
    for k in range(128):
        A=np.array([[base[word[k+i+j]-1] for j in range(n)] for i in range(n)],float)
        B=np.array([[weight[word[k+i+j]-1] for j in range(n)] for i in range(n)],float)
        values=eigvals(A,-B);matrices+=1
        for v in values:
            if math.isfinite(v.real) and abs(v.imag)<1e-8 and 1.001<v.real<2.999:
                proposals.append((abs(v.real-2),k,n,float(v.real)))
proposals.sort();certs=[]
seen=set()
for distance,k,n,value in proposals:
    key=(k,n,round(value,4))
    if key in seen:continue
    seen.add(key)
    denominator=1000000;left=math.floor(value*denominator)-2;right=left+5
    lo=scaled_det(k,n,left,denominator);hi=scaled_det(k,n,right,denominator)
    if lo*hi>=0:continue
    original=scaled_det(k,n,2,1);assert original!=0
    certs.append({'shift':k,'order':n,'weight_outputs':['1','2','1+t','2+t'],
        'left_numerator':left,'right_numerator':right,'denominator':denominator,
        'determinant_left_scaled':str(lo),'determinant_right_scaled':str(hi),
        'determinant_at_t2':str(original),'sign_change_exact':True})
    if len(certs)==5:break
out={'matrices_proposed_numerically':matrices,'real_root_proposals_in_1_3':len(proposals),
     'exact_certified_brackets':certs,'seconds':round(time.monotonic()-start,3),
     'scope':'Exact existence of positive real singular weights near 2, not integer singularity at t=2.'}
(ROOT/'pencil-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
