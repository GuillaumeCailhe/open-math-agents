"""Compare actual native scorer against independent exact pairwise scoring."""
import argparse,ast,ctypes,hashlib,json,os,random,sys,time
from pathlib import Path
BASE=Path(__file__).resolve().parent;sys.dont_write_bytecode=True
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMBA_NUM_THREADS']:os.environ[k]='1'
p=argparse.ArgumentParser();p.add_argument('--numba-path');a=p.parse_args()
if a.numba_path:sys.path.insert(0,a.numba_path)
import numpy as np
from numba import njit
from verify_fold import verify,relative_coordinates
if os.name=='nt':
 from ctypes import wintypes
 w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
 w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
 w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)
source=(BASE/'search_hp.py').read_text(encoding='utf-8');tree=ast.parse(source)
node=next(v for v in tree.body if isinstance(v,ast.FunctionDef) and v.name=='exact_score');node.decorator_list=[]
ns={'np':np,'DX':np.array([1,0,-1,0],np.int32),'DY':np.array([0,1,0,-1],np.int32)}
exec(compile(ast.Module(body=[node],type_ignores=[]),'score-under-test','exec'),ns);score=njit(ns['exact_score'])
start=time.perf_counter();rng=random.Random(11011);n=9
seqs=['H'*n,'P'*n,'HPHPHPHPH','PHPHPHPHP']+[''.join(rng.choice('HP') for _ in range(n)) for _ in range(12)]
grid=np.zeros((2*n+3,2*n+3),np.int16);walks=checks=0
def visit(coords,used):
 global walks,checks
 if len(coords)==n:
  walks+=1;x=np.array([p[0] for p in coords],np.int32);y=np.array([p[1] for p in coords],np.int32)
  for seq in seqs:
   expected=verify(seq,coords)['contacts'];hp=np.array([v=='H' for v in seq],np.bool_)
   assert score(x,y,hp,grid,n+1)==expected;assert not grid.any();checks+=1
  return
 x,y=coords[-1]
 for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
  pt=x+dx,y+dy
  if pt not in used:visit(coords+[pt],used|{pt})
visit([(0,0),(1,0)],{(0,0),(1,0)});assert walks==1479
targets=json.loads((BASE/'targets.json').read_text(encoding='utf-8'));f=targets['S64-fixture']
coords=relative_coordinates(f['relative_fold']);nn=len(coords)
assert score(np.array([a for a,b in coords],np.int32),np.array([b for a,b in coords],np.int32),np.array([v=='H' for v in f['sequence']],np.bool_),np.zeros((2*nn+3,2*nn+3),np.int16),nn+1)==42
rejections=0
for bad in [[(0,0),(2,0)],[(0,0),(1,0),(0,0)],[(0.1,0),(1.1,0)]]:
 try:verify('H'*len(bad),bad)
 except (AssertionError,TypeError):rejections+=1
assert rejections==3
certificates=[]
for path in sorted(BASE.glob('*-best.json')):
 d=json.loads(path.read_text(encoding='utf-8'));r=verify(targets[d['target']]['sequence'],d['coordinates'])
 assert r['contacts']==d['contacts'];certificates.append({'file':path.name,'contacts':r['contacts']})
out={'status':'PASS','fixed_first_bond_SAWs_n9':walks,'native_vs_pairwise_scores':checks,
 'invalid_certificates_rejected':rejections,'external_S64_contacts':42,'certificates':certificates,
 'seconds':time.perf_counter()-start,'scorer_source_sha256':hashlib.sha256(source.encode()).hexdigest()}
(BASE/'score-checks.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps(out))
