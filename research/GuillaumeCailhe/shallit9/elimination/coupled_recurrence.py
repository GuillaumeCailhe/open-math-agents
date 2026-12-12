"""Exact two-border reduction of Shallit Hankels; no nonvanishing theorem.

The algebraic identity holds even if every auxiliary square matrix is singular.
"""
from pathlib import Path
import json,time,os,ctypes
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
seq=[term(i) for i in range(512)]
differences=[[E[x-1] for x in seq]]
for _ in range(3):differences.append([b-a for a,b in zip(differences[-1],differences[-1][1:])])

def binary_hankel_det(values,k,n):
    basis={}
    for i in range(n):
        row=sum((values[k+i+j]&1)<<j for j in range(n))
        while row:
            lead=row.bit_length()-1
            if lead in basis:row^=basis[lead]
            else:basis[lead]=row;break
    return int(len(basis)==n)

def determinant(a):
    if not a:return 1
    a=[r[:] for r in a];n=len(a);old=1;sign=1
    for k in range(n-1):
        if a[k][k]==0:
            pivot=next((i for i in range(k+1,n) if a[i][k]),None)
            if pivot is None:return 0
            a[k],a[pivot]=a[pivot],a[k];sign=-sign
        value=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                num=value*a[i][j]-a[i][k]*a[k][j]
                assert num%old==0;a[i][j]=num//old
        for i in range(k+1,n):a[i][k]=0
        old=value
    return sign*a[-1][-1]

def coords(n):
    m=n//2
    return list(range(0,2*m,2))+list(range(1,2*m,2))+([2*m] if n%2 else [])

def paired_vector(v):
    n=len(v);m=n//2;q=[v[i] for i in coords(n)]
    for j in range(m):q[m+j]+=q[j]
    return q

def transform_square(a):
    n=len(a);m=n//2;indices=coords(n)
    out=[[a[i][j] for j in indices] for i in indices]
    for j in range(m):out[m+j]=[x+y for x,y in zip(out[m+j],out[j])]
    for j in range(m):
        for i in range(n):out[i][m+j]+=out[i][j]
    return out

def even_state(h,n):
    """Shift is 2h. Build the reduced matrix directly from E and indicator1."""
    m=n//2;M=[[0]*n for _ in range(n)];U=[]
    for i in range(m):
        for j in range(m):
            letter=seq[h+i+j];A=E[letter-1];X=int(letter==1)
            C=E[seq[h+i+j+1]-1]
            M[i][j]=A;M[i][m+j]=M[m+i][j]=-2*X
            M[m+i][m+j]=C-A-4*X
    U=[[1,0] for _ in range(m)]+[[0,1] for _ in range(m)]
    if n%2:
        last=2*m;U.append([1,0])
        for j in range(m):
            letter=seq[h+m+j]
            M[last][j]=M[j][last]=E[letter-1]
            M[last][m+j]=M[m+j][last]=-2*int(letter==1)
        M[last][last]=E[seq[h+2*m]-1]
    H=[[seq[2*h+i+j] for j in range(n)] for i in range(n)]
    assert transform_square(H)==update(M,U,5)
    return M,U

def update(M,U,s):
    return [[M[i][j]+s*(U[i][0]*U[j][1]+U[i][1]*U[j][0]+2*U[i][1]*U[j][1])
             for j in range(len(M))] for i in range(len(M))]

def state(k,n):
    if k%2==0:
        M,U=even_state(k//2,n);return M,U,1
    if n==1:return [[seq[k]]],[[0,0]],1
    m=n-1;core,U=even_state((k+1)//2,m)
    right=paired_vector([seq[k+n+i] for i in range(m)])
    left=paired_vector([seq[k+j] for j in range(m)])
    M=[core[i]+[right[i]] for i in range(m)]+[left+[seq[k+n-1]]]
    U=U+[[0,0]]
    original=[[seq[k+i+j] for j in range(n)] for i in range(n)]
    permuted=original[1:]+original[:1]
    indices=coords(m)+[m]
    # Apply the parity reordering and shears on the leading m-square only.
    out=[[permuted[i][j] for j in indices] for i in indices]
    half=m//2
    for j in range(half):out[half+j]=[x+y for x,y in zip(out[half+j],out[j])]
    for j in range(half):
        for i in range(n):out[i][half+j]+=out[i][j]
    assert out==update(M,U,5)
    return M,U,(-1)**(n-1)

def border(M,col,row):return [a+[b] for a,b in zip(M,col)]+[row+[0]]
def double_border(M,U):
    n=len(M)
    return [M[i]+U[i] for i in range(n)]+[[U[i][j] for i in range(n)]+[0,0] for j in range(2)]

def certificate(k,n):
    M,U,sign=state(k,n)
    u=[row[0] for row in U];v=[row[1] for row in U]
    d=determinant(M)
    b12=determinant(border(M,u,v));b21=determinant(border(M,v,u));b22=determinant(border(M,v,v))
    b2=determinant(double_border(M,U))
    predicted=sign*(d-5*(b12+b21+2*b22)-25*b2)
    actual=determinant([[seq[k+i+j] for j in range(n)] for i in range(n)])
    assert predicted==actual and actual!=0,(k,n,predicted,actual)
    if k%2==0 and n%2==0:
        h=k//2;m=n//2
        parity=(binary_hankel_det(differences[0],h,m)*binary_hankel_det(differences[1],h,m)
                +binary_hankel_det(differences[2],h,m-1)*binary_hankel_det(differences[3],h,m-1))%2
        assert parity==actual%2
    return {'shift':k,'order':n,'sign':sign,'det_M':str(d),'B12':str(b12),'B21':str(b21),'B22':str(b22),
            'B2':str(b2),'actual_determinant':str(actual)}

if __name__=='__main__':
    start=time.monotonic();rows=[certificate(k,n) for n in range(1,21) for k in range(64)]
    rows +=[certificate(k,n) for n in [24,31,32] for k in [0,1,2,7,13,31,64,127]]
    special=next(r for r in rows if r['shift']==2 and r['order']==2)
    assert special['det_M']=='0' and special['actual_determinant']=='-5'
    A=[[1,2],[2,2]];B=[[2,3],[3,3]];C=[[2,2],[2,1]]
    wrong=[[sum(A[i][s]*C[s][j]-B[i][s]*B[s][j] for s in range(2)) for j in range(2)] for i in range(2)]
    assert determinant(wrong)==7 and determinant([[seq[i+j] for j in range(4)] for i in range(4)])==2
    out={'status':'pass','exact_matrix_and_determinant_checks':len(rows),
         'parity_recurrence_bit_elimination_checks':sum(r['shift']%2==0 and r['order']%2==0 for r in rows),
         'singular_reduced_matrix_but_nonsingular_original':special,
         'commutative_formula_negative_control':{'shift':0,'order':4,'actual':2,'false_det_AC_minus_Bsquare':7},
         'seconds':round(time.monotonic()-start,3),
         'scope':'Exact general matrix identity; no closure or all-order nonvanishing claim.',
         'sample_certificates':[r for r in rows if r['shift'] in [0,1,2] and r['order'] in [1,2,3,4,8,16,20]]}
    (ROOT/'coupled-results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='sample_certificates'},indent=2))
