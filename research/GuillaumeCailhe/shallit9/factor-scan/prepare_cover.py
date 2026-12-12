"""Memory-conscious exact preparation for a future larger covering word.
Does not compute any determinants or modify the frozen campaign sources.
"""
import sys,time,json,hashlib,argparse
from pathlib import Path
sys.dont_write_bytecode=True
import factor_scan as f
import campaign
import numpy as np
BASE=Path(__file__).parent

def suffix_array32(a):
    m=len(a);assert m<2**31
    rank=a.astype(np.int32);stride=1
    while True:
        shifted=np.zeros(m,np.int32);shifted[:-stride]=rank[stride:]
        keys=rank.astype(np.int64)*(m+1)+shifted
        sa=np.argsort(keys,kind='stable').astype(np.int32)
        ordered=keys[sa];del keys,shifted
        different=np.empty(m,np.bool_);different[0]=True;different[1:]=ordered[1:]!=ordered[:-1]
        del ordered
        ranks=np.cumsum(different,dtype=np.int32);del different
        newrank=np.empty(m,np.int32);newrank[sa]=ranks
        total=int(ranks[-1]);del ranks
        rank=newrank
        mem=campaign.memory();assert mem['peak_rss_bytes'] is None or mem['peak_rss_bytes']<=512*1024*1024,mem
        if total==m:return sa
        stride*=2;assert stride<m

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--order',type=int,default=131072);arg=ap.parse_args();f.low_cpu()
    checks=0
    for size in (31,127,512,4096):
        a=f.word(size);assert np.array_equal(suffix_array32(a),f.suffix_array(a));checks+=size
    start=time.monotonic();a=f.word(f.cover_length(arg.order));sa=suffix_array32(a)
    lcp=f.lcp_array(a,sa);b,o=f.events(lcp,arg.order);elapsed=time.monotonic()-start
    metadata={'target_order':arg.order,'cover_length':len(a),'preparation_seconds':elapsed,
        'exact_suffixes_compared_with_original':checks,'source_hashes':campaign.source_hashes(),
        'preparer_source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'word_sha256':hashlib.sha256(a.tobytes()).hexdigest(),'class_capacity':4+len(b),
        'scope':'Only exact cover preparation, no new determinant order certified.',**campaign.memory()}
    path=BASE/f'prepared-{arg.order}.npz';tmp=path.with_name(path.stem+'.tmp.npz')
    np.savez_compressed(tmp,word=a,sa=sa,lcp=lcp,boundaries=b,offsets=o,metadata=np.array(json.dumps(metadata)))
    tmp.replace(path)
    with path.open('rb') as stream:digest=hashlib.file_digest(stream,'sha256').hexdigest()
    metadata['archive']={'path':path.name,'bytes':path.stat().st_size,'sha256':digest}
    metadata['including_save_seconds']=time.monotonic()-start
    campaign.write_json(path.with_suffix('.json'),metadata);print(json.dumps(metadata,indent=2),flush=True)

if __name__=='__main__':main()
