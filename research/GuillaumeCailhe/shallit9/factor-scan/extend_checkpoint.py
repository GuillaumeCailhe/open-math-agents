"""Transfer a certified checkpoint to a larger exact factor cover.

Only the partition is rebuilt through the old row, not its determinants.
The old cover already contains every needed factor; equality is read through
the new suffix-array labels at the same old-prefix positions.
"""
import sys,time,json,hashlib,argparse
from pathlib import Path
sys.dont_write_bytecode=True
import numpy as np
import factor_scan as f
from numba import njit
import campaign
BASE=Path(__file__).parent

@njit(cache=True)
def refine_only(a,sa,boundaries,offsets,end,labels,parent,birth,left,right):
    count=4;relabels=0
    for row in range(2,end+1):
        pos=offsets[row];stop=offsets[row+1]
        while pos<stop:
            cid=labels[sa[boundaries[pos]]];start=pos
            while pos<stop and labels[sa[boundaries[pos]]]==cid:pos+=1
            lo=left[cid];hi=right[cid];bestlo=lo;besthi=boundaries[start];oldlo=lo
            for j in range(start,pos):
                cut=boundaries[j]
                if cut-oldlo>besthi-bestlo:bestlo=oldlo;besthi=cut
                oldlo=cut
            if hi-oldlo>besthi-bestlo:bestlo=oldlo;besthi=hi
            oldlo=lo
            for j in range(start,pos+1):
                cut=hi if j==pos else boundaries[j]
                if oldlo!=bestlo:
                    new=count;count+=1;parent[new]=cid;birth[new]=row
                    left[new]=oldlo;right[new]=cut
                    for z in range(oldlo,cut):labels[sa[z]]=new
                    relabels+=cut-oldlo
                oldlo=cut
            left[cid]=bestlo;right[cid]=besthi
    return count,relabels

@njit(cache=True)
def transfer(oldlabels,oldparent,oldbirth,oldpp,oldprev,oldlength,row,
             newlabels,parent,birth,left,sa,count,pp,prev):
    checked=0
    for pos in range(oldlength-2*row+2):
        cid=newlabels[pos];value=oldprev[oldlabels[pos]]
        assert value!=0
        if prev[cid]:assert prev[cid]==value
        else:prev[cid]=value
        oldid,_=f.ancestor(oldlabels[pos],row-1,oldparent,oldbirth)
        newid,_=f.ancestor(cid,row-1,parent,birth)
        value=oldpp[oldid];assert value!=0
        if pp[newid]:assert pp[newid]==value
        else:pp[newid]=value
        checked+=1
    active=0
    for cid in range(count):
        pos=sa[left[cid]]
        if pos<len(newlabels)-2*row+2:assert prev[cid]!=0;active+=1
        if pos<len(newlabels)-2*row+4:
            historical,_=f.ancestor(cid,row-1,parent,birth)
            assert pp[historical]!=0
    return checked,active

def extend(path,new_order,prepared=None):
    start=time.monotonic()
    # Read only tiny metadata before the larger SA preparation, bounding peak
    # memory rather than holding the entire old checkpoint simultaneously.
    with np.load(path,allow_pickle=False) as d:
        oldmeta=json.loads(str(d['metadata']));oldstats=d['meta'].copy()
    assert oldmeta['source_hashes']==campaign.source_hashes()
    assert oldmeta['modulus']==f.M61,'Only certified M61 campaign checkpoints are supported'
    row=int(oldstats[0]);assert oldstats[-1]==0 and row>=2
    assert new_order>oldmeta['target_order'] and new_order>=row
    cached=None
    if prepared is None:
        a=f.word(f.cover_length(new_order));sa,lcp,b,o,prep=f.prepare(a,new_order)
    else:
        sidecar=json.loads(prepared.with_suffix('.json').read_text())
        with prepared.open('rb') as stream:digest=hashlib.file_digest(stream,'sha256').hexdigest()
        assert sidecar['archive']['sha256']==digest
        with np.load(prepared,allow_pickle=False) as d:
            cached=json.loads(str(d['metadata']))
            assert cached['target_order']==new_order and cached['source_hashes']==campaign.source_hashes()
            a,sa,lcp,b,o=(d[k].copy() for k in ('word','sa','lcp','boundaries','offsets'))
        assert len(a)==f.cover_length(new_order)
        assert hashlib.sha256(a.tobytes()).hexdigest()==cached['word_sha256']
        prep=cached['preparation_seconds']
        cached={'path':prepared.name,'sha256':digest,'preparer_source_sha256':cached['preparer_source_sha256'],
            'preparation_seconds':prep}
    assert campaign.memory()['peak_rss_bytes']<=512*1024*1024
    state=f.initial_state(a,b)
    # The four row-one seed values are not row-R data. Clear them before
    # using nonzero residues as the transfer's assigned-value sentinel.
    state['prev'].fill(0)
    count,relabels=refine_only(a,sa,b,o,row,*(state[k] for k in ('labels','parent','birth','left','right')))
    assert count==oldstats[1],'Both covers must contain the whole old-row language'
    with np.load(path,allow_pickle=False) as d:
        oldword=d['word'];assert np.array_equal(oldword,a[:len(oldword)])
        checked,active=transfer(d['labels'],d['parent'],d['birth'],d['pp'],d['prev'],len(oldword),row,
            *(state[k] for k in ('labels','parent','birth','left')),sa,count,state['pp'],state['prev'])
    state['meta'][:]=oldstats;state['meta'][1]=count;state['meta'][3]+=relabels
    elapsed=time.monotonic()-start
    with path.open('rb') as stream:oldhash=hashlib.file_digest(stream,'sha256').hexdigest()
    metadata=dict(oldmeta,target_order=new_order,cover_length=len(a),word_sha256=hashlib.sha256(a.tobytes()).hexdigest(),
        preparation_seconds=oldmeta.get('preparation_seconds',0)+prep,
        elapsed_seconds=oldmeta.get('elapsed_seconds',0)+elapsed,
        residue_array_rows={'pp':row-1,'prev':row,'current_spare':'uninitialised output buffer'},
        extension={'old_checkpoint':path.name,'old_checkpoint_sha256':oldhash,'old_target':oldmeta['target_order'],
            'old_row':row,'positions_transferred_and_consistency_checked':checked,'active_classes_transferred':active,
            'new_partition_relabellings':int(relabels),'seconds':elapsed,
            'extension_source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
        **campaign.memory())
    if cached is not None:metadata['extension']['prepared_cache']=cached
    assert metadata['peak_rss_bytes']<=512*1024*1024
    return a,sa,lcp,b,o,state,metadata

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('checkpoint',type=Path);ap.add_argument('--order',type=int,required=True)
    ap.add_argument('--output',type=Path,required=True);ap.add_argument('--prepared',type=Path);arg=ap.parse_args();f.low_cpu()
    a,sa,lcp,b,o,state,metadata=extend(arg.checkpoint,arg.order,arg.prepared)
    result=campaign.save_checkpoint(arg.output,a,sa,lcp,b,o,state,metadata)
    campaign.write_json(arg.output.with_suffix('.json'),dict(metadata,checkpoint=result))
    print(json.dumps(result),flush=True)
