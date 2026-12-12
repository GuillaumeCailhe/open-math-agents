"""Exact lower bounds on 2-kernel size/rank from finite witnesses.
A large lower bound only excludes small proposed recursions; it proves no
nonautomaticity or nonregularity. Orders are positive and data exact integers.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import numpy as np,json,time,ctypes
from ctypes import wintypes
if os.name=='nt':
 w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
 w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
 w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)
root=Path(__file__).parent;d=np.load(root/'adic-wall.npz');P=1000003

def ranks(rows,p=P):
 basis={};out=[]
 for a in rows:
  a=[int(x)%p for x in a]
  for i,b in sorted(basis.items()):
   if a[i]:
    q=a[i];a=[(x-q*y)%p for x,y in zip(a,b)]
  nz=next((i for i,x in enumerate(a) if x),None)
  if nz is not None:
   inv=pow(a[nz],p-2,p);basis[nz]=[x*inv%p for x in a]
  out.append(len(basis))
 return out

results={}
for label,array in [('v2',d['valuation']),('unit8',d['unitmod8'])]:
 for coords in ['shift','center']:
  rows=[];paths=[];summary=[]
  for e in range(6):
   t=2**e
   for r in range(t):
    for s in range(t):
     row=[]
     for n in range(1,8):
      for k in range(1,16):
       nn=t*n+s
       kk=t*k+r if coords=='shift' else t*(k+n)+r-nn+1
       row.append(int(array[nn,kk]))
     rows.append(row);paths.append((e,r,s))
   rr=ranks(rows)
   summary.append({'e':e,'functions':len(rows),'distinct_on_grid':len(set(map(tuple,rows))),'rank_mod_prime':rr[-1]})
  key=label+'_'+coords;results[key]=summary;print(key,summary,flush=True)
(root/'adic-kernel-probe.json').write_text(json.dumps({'prime':P,'grid':'n=1..7,k=1..15','results':results,'scope':'Exact finite distinguishing witnesses and modular ranks, not a proof that no finite recursion exists.'},indent=2)+'\n')
