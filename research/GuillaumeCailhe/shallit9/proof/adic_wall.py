"""Exact integer condensation to study 2-adic number-wall state closure.
This is a structural diagnostic, not an extension of the finite modular scan.
"""
import os,time,json,ctypes
from pathlib import Path
from ctypes import wintypes
import numpy as np
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
if os.name=='nt':
 w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
 w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
 w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)
root=Path(__file__).parent
images={1:(1,2),2:(2,3),3:(1,4),4:(3,2)};a=[1]
while len(a)<2048:a=[y for x in a for y in images[x]]
K=1024;M=256;vals=np.zeros((M+1,K),np.int16);units=np.ones((M+1,K),np.int8)
other={p:np.zeros((M+1,K),np.int16) for p in (3,5,7)}
prev=[1]*(len(a)+1);cur=a;start=time.monotonic();record=[]
for n in range(1,M+1):
 for k,d in enumerate(cur[:K]):
  assert d!=0,(k,n)
  v=(abs(d)&-abs(d)).bit_length()-1
  vals[n,k]=v;units[n,k]=(d>>v)%8
  for p,tab in other.items():
   z=d;w=0
   while z%p==0:z//=p;w+=1
   tab[n,k]=w
 if n%32==0:
  row={'n':n,'maxv2':int(vals[n].max()),'maxbits':max(abs(d).bit_length() for d in cur),'seconds':time.monotonic()-start};record.append(row);print(row,flush=True)
 if n==M:break
 nxt=[]
 for k in range(len(cur)-2):
  numerator=cur[k]*cur[k+2]-cur[k+1]**2
  q,r=divmod(numerator,prev[k+2]);assert r==0
  nxt.append(q)
 prev,cur=cur,nxt
np.savez_compressed(root/'adic-wall.npz',valuation=vals,unitmod8=units,**{'v'+str(p):tab for p,tab in other.items()})
(root/'adic-generation.json').write_text(json.dumps(record,indent=2)+'\n')
