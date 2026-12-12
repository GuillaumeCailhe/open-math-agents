"""Single-CPU modular Dodgson search for Shallit 2014 problem 9.

A nonzero residue proves the corresponding integer determinant nonzero.
A zero residue is ONLY a candidate and never reported as a counterexample.
"""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMBA_NUM_THREADS'):
 os.environ[k]='1'
from pathlib import Path
import sys,json,time,argparse,ctypes
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE/'vendor'))
import numpy as np
from numba import njit

def restrict_cpu():
 if os.name!='nt':return {'platform':os.name,'threads':1}
 from ctypes import wintypes
 k=ctypes.WinDLL('kernel32',use_last_error=True)
 k.GetCurrentProcess.restype=wintypes.HANDLE
 h=k.GetCurrentProcess()
 k.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD]
 assert k.SetPriorityClass(h,0x4000),ctypes.get_last_error()
 k.GetPriorityClass.argtypes=[wintypes.HANDLE];k.GetPriorityClass.restype=wintypes.DWORD
 assert k.GetPriorityClass(h)==0x4000
 proc=ctypes.c_size_t();system=ctypes.c_size_t()
 k.GetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.POINTER(ctypes.c_size_t),ctypes.POINTER(ctypes.c_size_t)]
 assert k.GetProcessAffinityMask(h,ctypes.byref(proc),ctypes.byref(system))
 bit=proc.value&-proc.value
 k.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t]
 assert k.SetProcessAffinityMask(h,bit)
 return {'priority':'BelowNormal','affinity_mask':bit,'numba_parallel':False,'threads':1}

def peak_memory():
 if os.name!='nt':return None
 from ctypes import wintypes
 class Counters(ctypes.Structure):
  _fields_=[('cb',wintypes.DWORD),('PageFaultCount',wintypes.DWORD)]+[(k,ctypes.c_size_t) for k in ('PeakWorkingSetSize','WorkingSetSize','QuotaPeakPagedPoolUsage','QuotaPagedPoolUsage','QuotaPeakNonPagedPoolUsage','QuotaNonPagedPoolUsage','PagefileUsage','PeakPagefileUsage')]
 k=ctypes.WinDLL('kernel32');k.GetCurrentProcess.restype=wintypes.HANDLE
 ps=ctypes.WinDLL('psapi');ps.GetProcessMemoryInfo.argtypes=[wintypes.HANDLE,ctypes.POINTER(Counters),wintypes.DWORD]
 c=Counters();c.cb=ctypes.sizeof(c)
 assert ps.GetProcessMemoryInfo(k.GetCurrentProcess(),ctypes.byref(c),c.cb)
 return c.PeakWorkingSetSize

def word(length):
 images={1:(1,2),2:(2,3),3:(1,4),4:(3,2)};s=[1]
 while len(s)<length:s=[v for x in s for v in images[x]]
 return s[:length]

def isprime32(p):
 if p<2:return False
 for q in (2,3,5,7,11,13,17,19,23,29,31,37):
  if p%q==0:return p==q
 d=p-1;s=0
 while d%2==0:d//=2;s+=1
 for a in (2,7,61):
  if a%p==0:continue
  x=pow(a,d,p)
  if x in (1,p-1):continue
  for _ in range(s-1):
   x=x*x%p
   if x==p-1:break
  else:return False
 return True

@njit(cache=True)
def modpow(a,b,p):
 out=1
 while b:
  if b&1:out=(out*a)%p
  a=(a*a)%p;b//=2
 return out

M61=2305843009213693951
@njit(cache=True)
def mul61(a,b):
 # Base 2^31 decomposition. Every intermediate is below 3*2^61 < 2^63.
 mask31=2147483647;mask30=1073741823;mod=2305843009213693951
 a0=a&mask31;a1=a>>31;b0=b&mask31;b1=b>>31
 lo=a0*b0;cross=a0*b1+a1*b0;hi=a1*b1
 r=(lo&mod)+(lo>>61)+((cross&mask30)<<31)+(cross>>30)+2*hi
 r=(r&mod)+(r>>61)
 if r>=mod:r-=mod
 return r

@njit(cache=True)
def pow61(a,b):
 out=1
 while b:
  if b&1:out=mul61(out,a)
  a=mul61(a,a);b//=2
 return out

@njit(cache=True)
def chunk61(pp,prev,order,count,p):
 prefix=np.empty(len(prev)+1,dtype=np.int64);cells=0
 for it in range(count):
  size=len(prev)-2
  if size<=0:break
  nxt=np.empty(size,dtype=np.int64);prefix[0]=1
  for i in range(size):prefix[i+1]=mul61(prefix[i],pp[i+2])
  inv=pow61(prefix[size],p-2);zero_count=0;zeros=np.empty(100,dtype=np.int64)
  for i in range(size-1,-1,-1):
   invden=mul61(inv,prefix[i]);inv=mul61(inv,pp[i+2])
   numer=mul61(prev[i],prev[i+2])-mul61(prev[i+1],prev[i+1])
   if numer<0:numer+=p
   nxt[i]=mul61(numer,invden)
   if nxt[i]==0:
    if zero_count<100:zeros[zero_count]=i
    zero_count+=1
  cells+=size;order+=1;pp=prev;prev=nxt
  if zero_count:return pp,prev,order,cells,zeros[:min(zero_count,100)],zero_count
 return pp,prev,order,cells,np.empty(0,dtype=np.int64),0

@njit(cache=True)
def chunk(pp,prev,order,count,p):
 prefix=np.empty(len(prev)+1,dtype=np.int64);cells=0
 for it in range(count):
  size=len(prev)-2
  if size<=0:break
  nxt=np.empty(size,dtype=np.int64)
  prefix[0]=1
  for i in range(size):prefix[i+1]=(prefix[i]*pp[i+2])%p
  # By construction all previous determinants have nonzero residues.
  inv=modpow(prefix[size],p-2,p)
  zero_count=0;zeros=np.empty(100,dtype=np.int64)
  for i in range(size-1,-1,-1):
   invden=(inv*prefix[i])%p;inv=(inv*pp[i+2])%p
   numer=(prev[i]*prev[i+2]-prev[i+1]*prev[i+1])%p
   nxt[i]=(numer*invden)%p
   if nxt[i]==0:
    if zero_count<100:zeros[zero_count]=i
    zero_count+=1
  cells+=size;order+=1
  pp=prev;prev=nxt
  if zero_count:return pp,prev,order,cells,zeros[:min(zero_count,100)],zero_count
 return pp,prev,order,cells,np.empty(0,dtype=np.int64),0

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--length',type=int,default=65536);ap.add_argument('--order',type=int,default=16384);ap.add_argument('--prime',type=int,default=2147483647);ap.add_argument('--tag',default='scan');a=ap.parse_args()
 assert a.prime>4, 'The initial word uses all symbols 1..4; prime must exceed 4'
 assert (2<=a.prime<=2147483647 and isprime32(a.prime)) or a.prime==M61
 assert 1<=a.order<=(a.length+1)//2
 settings=restrict_cpu();start=time.monotonic();s=word(a.length)
 pp=np.ones(a.length+2,dtype=np.int64);prev=np.array(s,dtype=np.int64);n=1;cells=a.length;zc=0;zeros=[]
 while n<a.order:
  runner=chunk61 if a.prime==M61 else chunk
  pp,prev,n,inc,z,zc=runner(pp,prev,n,min(256,a.order-n),a.prime);cells+=inc
  memory=peak_memory()
  (BASE/(a.tag+'-progress.json')).write_text(json.dumps({'order':n,'residues':cells,'seconds':round(time.monotonic()-start,2),'zero_candidates':zc,'peak_working_set_bytes':memory}))
  assert memory is None or memory<=300*1024*1024, 'Memory cap exceeded; stop rather than continue'
  print(json.dumps({'order':n,'residues':cells,'seconds':round(time.monotonic()-start,2),'zero_candidates':zc}),flush=True)
  if zc:zeros=[{'shift':int(k),'order':n} for k in z];break
 out={'task':'Shallit9','length':a.length,'requested_order':a.order,'modulus':a.prime,'completed_order':n,'all_nonzero_through_order':n-1 if zc else n,'integer_determinants_certified_nonzero':cells-zc,'modular_zero_count':zc,'modular_zero_candidates':zeros,'counterexample_found':False,'scope':'Only shifts k>=0 with k+2*order-2<length, not all shifts of the infinite word; a separate language-cover proof can extend this','settings':settings,'peak_working_set_bytes':peak_memory(),'seconds':time.monotonic()-start}
 (BASE/(a.tag+'.json')).write_text(json.dumps(out,indent=2))
 if zc:np.savez(BASE/(a.tag+'-checkpoint.npz'),previous=pp,current=prev)
 print(json.dumps(out,indent=2),flush=True)

if __name__=='__main__':main()
