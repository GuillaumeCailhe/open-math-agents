"""Chunked M61 factor scan, exact language coverage, resumable checkpoints."""
import os,sys,time,json,argparse,hashlib,ctypes
from pathlib import Path
sys.dont_write_bytecode=True
import factor_scan as f
import numpy as np
BASE=Path(__file__).parent

def memory():
    if os.name!='nt':return {'rss_bytes':None,'peak_rss_bytes':None}
    from ctypes import wintypes
    class Counters(ctypes.Structure):
        _fields_=[('cb',wintypes.DWORD),('PageFaultCount',wintypes.DWORD),
            ('PeakWorkingSetSize',ctypes.c_size_t),('WorkingSetSize',ctypes.c_size_t),
            ('QuotaPeakPagedPoolUsage',ctypes.c_size_t),('QuotaPagedPoolUsage',ctypes.c_size_t),
            ('QuotaPeakNonPagedPoolUsage',ctypes.c_size_t),('QuotaNonPagedPoolUsage',ctypes.c_size_t),
            ('PagefileUsage',ctypes.c_size_t),('PeakPagefileUsage',ctypes.c_size_t)]
    kernel=ctypes.WinDLL('kernel32');kernel.GetCurrentProcess.restype=wintypes.HANDLE
    psapi=ctypes.WinDLL('psapi');psapi.GetProcessMemoryInfo.argtypes=[wintypes.HANDLE,ctypes.POINTER(Counters),wintypes.DWORD]
    c=Counters();c.cb=ctypes.sizeof(c);assert psapi.GetProcessMemoryInfo(kernel.GetCurrentProcess(),ctypes.byref(c),c.cb)
    return {'rss_bytes':c.WorkingSetSize,'peak_rss_bytes':c.PeakWorkingSetSize}

def source_hashes():
    return {name:hashlib.sha256((BASE/name).read_bytes()).hexdigest() for name in ('factor_scan.py','campaign.py')}

def save_checkpoint(path,a,sa,lcp,b,o,state,metadata):
    temp=path.with_name(path.stem+'.tmp.npz')
    np.savez_compressed(temp,word=a,sa=sa,lcp=lcp,boundaries=b,offsets=o,
        metadata=np.array(json.dumps(metadata)),**state)
    os.replace(temp,path)
    with path.open('rb') as stream:digest=hashlib.file_digest(stream,'sha256').hexdigest()
    return {'path':path.name,'bytes':path.stat().st_size,'sha256':digest}

def load_checkpoint(path):
    with np.load(path,allow_pickle=False) as d:
        metadata=json.loads(str(d['metadata']))
        arrays={k:d[k].copy() for k in ('word','sa','lcp','boundaries','offsets')}
        state={k:d[k].copy() for k in ('labels','parent','birth','left','right','pp','prev','current','basepp','baseprev','meta')}
    assert metadata['source_hashes']==source_hashes(),'Source differs from checkpoint: review before resuming'
    assert int(state['meta'][-1])==0,'Modular zero needs independent check, not unsafe continuation'
    return arrays,state,metadata

def write_json(path,value):
    temp=path.with_suffix('.tmp.json');temp.write_text(json.dumps(value,indent=2)+'\n');os.replace(temp,path)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--order',type=int,default=65536)
    ap.add_argument('--milestone',type=int,default=32768);ap.add_argument('--chunk',type=int,default=256)
    ap.add_argument('--checkpoint-every',type=int,default=8192);ap.add_argument('--tag',default='m61-65536')
    ap.add_argument('--resume',type=Path);arg=ap.parse_args();f.low_cpu();start=time.monotonic()
    if arg.resume:
        arrays,state,meta=load_checkpoint(arg.resume)
        a,sa,lcp,b,o=(arrays[k] for k in ('word','sa','lcp','boundaries','offsets'))
        assert meta['target_order']==arg.order
        carried=meta['elapsed_seconds'];prep=meta['preparation_seconds']
        print(json.dumps({'phase':'resumed','row':int(state['meta'][0]),'checkpoint':str(arg.resume)}),flush=True)
    else:
        print(json.dumps({'phase':'preparing','target_order':arg.order,'cover_length':f.cover_length(arg.order)}),flush=True)
        a=f.word(f.cover_length(arg.order));sa,lcp,b,o,prep=f.prepare(a,arg.order)
        state=f.initial_state(a,b);carried=0
        meta={'version':1,'target_order':arg.order,'modulus':f.M61,'cover_length':len(a),
            'word_sha256':hashlib.sha256(a.tobytes()).hexdigest(),'source_hashes':source_hashes(),
            'preparation_seconds':prep,'coverage_proof':'The first25 letters contain all9 legal bigrams; images under mu^t cover every factor of length<=2^t+1, with 2^t>=2N-2.',
            'cpu':'one logical CPU, BelowNormal','memory_limit_bytes':512*1024*1024}
        assert set(zip(map(int,a[:24]),map(int,a[1:25])))=={(1,2),(1,4),(2,1),(2,2),(2,3),(3,1),(3,2),(4,1),(4,2)}
        # Verify actual live prime arithmetic before a long run; no old cache assumed.
        assert f.mul61(f.M61-1,f.M61-1)==1
    mem=memory();assert mem['peak_rss_bytes'] is None or mem['peak_rss_bytes']<=meta['memory_limit_bytes'],mem
    checkpoints=[]
    while int(state['meta'][0])<arg.order:
        row=int(state['meta'][0]);end=min(arg.order,((row//arg.chunk)+1)*arg.chunk,
            ((row//arg.checkpoint_every)+1)*arg.checkpoint_every)
        if row<arg.milestone<end:end=arg.milestone
        result=f.advance_state(a,sa,b,o,state,end,f.M61)
        row,count,cells,relabels,steps,comparisons,zeros=map(int,state['meta'])
        mem=memory();assert mem['peak_rss_bytes'] is None or mem['peak_rss_bytes']<=meta['memory_limit_bytes'],mem
        progress=dict(meta,completed_order=row,all_nonzero_through_order=row-1 if zeros else row,
            distinct_factor_residues=cells,classes_including_inactive=count,positions_relabelled=relabels,
            maximum_parent_steps=steps,modular_zero_classes=zeros,elapsed_seconds=carried+time.monotonic()-start,**mem)
        progress['residue_array_rows']=({'pp':row-2,'prev':row-1,'current':row} if zeros else
            {'pp':row-1,'prev':row,'current_spare':row-2})
        if zeros:
            valid=len(a)-2*row+2
            progress['zero_representatives']=[int(sa[state['left'][c]]) for c in range(count)
                if sa[state['left'][c]]<valid and state['current'][c]==0][:100]
        write_json(BASE/(arg.tag+'-progress.json'),progress)
        print(json.dumps({k:progress[k] for k in ('completed_order','distinct_factor_residues','elapsed_seconds','rss_bytes','peak_rss_bytes','modular_zero_classes')}),flush=True)
        if zeros or row in (arg.milestone,arg.order) or row%arg.checkpoint_every==0:
            checkpoint=save_checkpoint(BASE/(arg.tag+f'-row{row}.npz'),a,sa,lcp,b,o,state,progress)
            checkpoints.append(checkpoint);print(json.dumps({'phase':'checkpoint',**checkpoint}),flush=True)
            progress['checkpoints_created_this_process']=checkpoints
            write_json(BASE/(arg.tag+f'-row{row}.json'),progress)
        if zeros:break
    progress['elapsed_seconds']=carried+time.monotonic()-start
    progress['checkpoints_created_this_process']=checkpoints
    progress['counterexample_found']=False
    progress['scope']='All shifts certified for orders<=all_nonzero_through_order, via exact factor coverage and modular nonzero residues. A modular zero is only a candidate.'
    write_json(BASE/(arg.tag+'-result.json'),progress)

if __name__=='__main__':main()
