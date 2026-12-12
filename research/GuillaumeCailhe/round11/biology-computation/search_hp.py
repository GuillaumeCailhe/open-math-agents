"""Seeded HP search using pull, pivot and reptation proposals.
Pull-move geometry: Lesh--Mitzenmacher--Whitesides (2003); own implementation.
"""
import argparse,ctypes,hashlib,json,math,os,sys,time
from pathlib import Path
BASE=Path(__file__).resolve().parent;sys.dont_write_bytecode=True
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMBA_NUM_THREADS']:os.environ[key]='1'
os.environ['NUMBA_CACHE_DIR']=str(BASE/'numba-cache')
p=argparse.ArgumentParser();p.add_argument('target');p.add_argument('--steps',type=int,default=2000000)
p.add_argument('--seed',type=int,default=11001);p.add_argument('--replicas',type=int,default=10)
p.add_argument('--min-temp',type=float,default=.15);p.add_argument('--max-temp',type=float,default=1.5)
p.add_argument('--numba-path');p.add_argument('--resume');p.add_argument('--tag',default='baseline');args=p.parse_args()
if args.numba_path:sys.path.insert(0,args.numba_path)
import numpy as np
from numba import njit
from verify_fold import verify

def restrict_cpu():
 if os.name!='nt':return
 from ctypes import wintypes
 w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
 w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
 w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)

DX=np.array([1,0,-1,0],dtype=np.int32);DY=np.array([0,1,0,-1],dtype=np.int32)

@njit(cache=True)
def exact_score(x,y,hp,grid,offset):
 n=len(x)
 for i in range(n-1):
  if abs(x[i+1]-x[i])+abs(y[i+1]-y[i])!=1:return -1
 for i in range(n):
  a=x[i]+offset;b=y[i]+offset
  if a<1 or b<1 or a>=grid.shape[0]-1 or b>=grid.shape[1]-1:
   for j in range(i):grid[x[j]+offset,y[j]+offset]=0
   return -1
  if grid[a,b]!=0:
   for j in range(i):grid[x[j]+offset,y[j]+offset]=0
   return -1
  grid[a,b]=i+1
 score=0
 for i in range(n):
  if hp[i]:
   for d in range(4):
    j=grid[x[i]+offset+DX[d],y[i]+offset+DY[d]]-1
    if j>i+1 and hp[j]:score+=1
 for i in range(n):grid[x[i]+offset,y[i]+offset]=0
 return score

@njit(cache=True)
def seed_rng(seed):np.random.seed(seed)

@njit(cache=True)
def chunk(xs,ys,occs,scores,hp,temps,order,scratch,bestx,besty,bestscore,steps,stats):
 reps,n=xs.shape;offset=n+1;cx=np.empty(n,np.int32);cy=np.empty(n,np.int32)
 for step in range(steps):
  r=np.random.randint(reps);x=xs[r];y=ys[r];occ=occs[r];cx[:]=x;cy[:]=y
  mode=np.random.random();valid=True;kind=0
  if mode<.80:
   d=1 if np.random.random()<.5 else -1;t=np.random.randint(n-1);i=t if d==1 else n-1-t;a=i+d
   if t==0:
    z=np.random.randint(4);lx=x[a]+DX[z];ly=y[a]+DY[z]
    if occ[lx+offset,ly+offset]:valid=False
    else:cx[i]=lx;cy[i]=ly
   else:
    sign=1 if np.random.random()<.5 else -1;px=-(y[a]-y[i])*sign;py=(x[a]-x[i])*sign
    lx=x[a]+px;ly=y[a]+py;cxx=x[i]+px;cyy=y[i]+py;prev=i-d;occupied=occ[cxx+offset,cyy+offset]
    if occ[lx+offset,ly+offset] or (occupied and occupied!=prev+1):valid=False
    else:
     cx[i]=lx;cy[i]=ly
     if occupied!=prev+1:
      cx[prev]=cxx;cy[prev]=cyy;j=i-2*d
      while j>=0 and j<n:
       if abs(x[j]-cx[j+d])+abs(y[j]-cy[j+d])==1:break
       cx[j]=x[j+2*d];cy[j]=y[j+2*d];j-=d
  elif mode<.95:
   kind=1;pivot=np.random.randint(n);side=np.random.randint(2);code=np.random.randint(1,8)
   lo=pivot+1 if side==0 else 0;hi=n if side==0 else pivot
   for j in range(lo,hi):
    vx=x[j]-x[pivot];vy=y[j]-y[pivot]
    if code>=4:vx=-vx
    for rotation in range(code%4):vx,vy=-vy,vx
    cx[j]=x[pivot]+vx;cy[j]=y[pivot]+vy
  else:
   kind=2;z=np.random.randint(4)
   if np.random.random()<.5:
    for j in range(n-1):cx[j]=x[j+1];cy[j]=y[j+1]
    cx[n-1]=x[n-1]+DX[z];cy[n-1]=y[n-1]+DY[z]
   else:
    for j in range(1,n):cx[j]=x[j-1];cy[j]=y[j-1]
    cx[0]=x[0]+DX[z];cy[0]=y[0]+DY[z]
  stats[kind,0]+=1
  if valid:
   ox=cx[0];oy=cy[0]
   for j in range(n):cx[j]-=ox;cy[j]-=oy
   score=exact_score(cx,cy,hp,scratch,offset)
   if score>=0:
    stats[kind,1]+=1;delta=score-scores[r]
    if delta>=0 or np.random.random()<math.exp(delta/temps[r]):
     stats[kind,2]+=1
     for j in range(n):occ[x[j]+offset,y[j]+offset]=0
     x[:]=cx;y[:]=cy;scores[r]=score
     for j in range(n):occ[x[j]+offset,y[j]+offset]=j+1
     if score>bestscore:bestscore=score;bestx[:]=x;besty[:]=y
  if (step+1)%500==0 and reps>1:
   t=np.random.randint(reps-1);a=order[t];b=order[t+1];exponent=(1/temps[a]-1/temps[b])*(scores[b]-scores[a]);stats[3,0]+=1
   if exponent>=0 or np.random.random()<math.exp(exponent):
    temps[a],temps[b]=temps[b],temps[a];order[t],order[t+1]=b,a;stats[3,2]+=1
 return bestscore

def main():
 restrict_cpu();t0=time.perf_counter();targets=json.loads((BASE/'targets.json').read_text(encoding='utf-8'))
 target=targets[args.target];seq=target['sequence'];n=len(seq);hp=np.array([ch=='H' for ch in seq],dtype=np.bool_);reps=args.replicas;w=2*n+3
 xs=np.tile(np.arange(n,dtype=np.int32),(reps,1));ys=np.zeros((reps,n),dtype=np.int32)
 if args.resume:
  cert=json.loads(Path(args.resume).read_text(encoding='utf-8'));assert cert['target']==args.target
  coords=np.array(cert['coordinates'],dtype=np.int32);verified=verify(seq,coords);assert verified['contacts']==cert['contacts']
  xs[:]=coords[:,0];ys[:]=coords[:,1]
 occs=np.zeros((reps,w,w),dtype=np.int16);scratch=np.zeros((w,w),dtype=np.int16);scores=np.empty(reps,np.int32)
 for r in range(reps):
  scores[r]=exact_score(xs[r],ys[r],hp,scratch,n+1);assert scores[r]>=0
  for j in range(n):occs[r,xs[r,j]+n+1,ys[r,j]+n+1]=j+1
 temps=np.geomspace(args.min_temp,args.max_temp,reps);order=np.arange(reps,dtype=np.int32)
 bestx=xs[0].copy();besty=ys[0].copy();bestscore=int(scores[0]);initial=bestscore;stats=np.zeros((4,3),dtype=np.int64)
 prefix=f'{args.target}-{args.tag}-seed{args.seed}'
 chunk(xs,ys,occs,scores,hp,temps,order,scratch,bestx,besty,bestscore,0,stats);seed_rng(args.seed)
 compile_seconds=time.perf_counter()-t0;started=time.perf_counter();done=0;history=[{'step':0,'contacts':bestscore}]
 while done<args.steps:
  amount=min(100000,args.steps-done)
  score=int(chunk(xs,ys,occs,scores,hp,temps,order,scratch,bestx,besty,bestscore,amount,stats));done+=amount
  if score>bestscore:
   bestscore=score;history.append({'step':done,'contacts':bestscore});print(json.dumps({'steps':done,'contacts':bestscore}),flush=True)
   coords=list(zip(map(int,bestx),map(int,besty)));check=verify(seq,coords);assert check['contacts']==bestscore
   cert={'target':args.target,'contacts':bestscore,'coordinates':coords,'moves':check['moves'],'sequence_sha256':check['sequence_sha256'],'seed':args.seed,'observed_by_step':done}
   (BASE/(prefix+'-best.json')).write_text(json.dumps(cert,indent=2)+'\n',encoding='utf-8')
 elapsed=time.perf_counter()-started
 result={'target':args.target,'initial_contacts':initial,'best_contacts':bestscore,'steps':done,'seed':args.seed,'replicas':reps,
 'min_temp':args.min_temp,'max_temp':args.max_temp,'search_seconds':elapsed,'startup_compile_seconds':compile_seconds,'history':history,
 'stats_rows_pull_pivot_reptation_exchange':stats.tolist(),'published_contacts':target['published_contacts'],'target_contacts':target['target_contacts'],
 'target_beaten':bestscore>=target['target_contacts'],'numpy':np.__version__,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
 (BASE/(prefix+'-result.json')).write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result),flush=True)

if __name__=='__main__':main()
