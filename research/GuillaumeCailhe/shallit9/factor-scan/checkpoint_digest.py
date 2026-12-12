"""Cover-independent digests of the last two certified factor rows.
No determinant is computed: existing residues are ordered by the actual
lexicographic factor order in the saved suffix array.
"""
import sys,json,hashlib,argparse
from pathlib import Path
sys.dont_write_bytecode=True
import factor_scan as f
import numpy as np
from numba import njit

@njit(cache=True)
def lexicographic_values(sa,labels,parent,birth,values,current_row,target_row,count):
    out=np.empty(count,np.int64);last=-1;size=0
    valid=len(labels)-2*target_row+2
    for i in range(len(sa)):
        k=sa[i]
        if k>=valid:continue
        cid,_=f.ancestor(labels[k],target_row,parent,birth)
        if cid!=last:
            assert values[cid]>0
            out[size]=values[cid];size+=1;last=cid
    return out[:size]

def digest(path):
    with np.load(path,allow_pickle=False) as d:
        metadata=json.loads(str(d['metadata']));stats=d['meta'];assert stats[-1]==0
        row=int(stats[0]);assert row>=2,'A two-row digest needs completed order >=2'
        count=int(stats[1]);sa=d['sa'];labels=d['labels'];parent=d['parent'];birth=d['birth']
        result=[]
        for name,target in (('pp',row-1),('prev',row)):
            vector=lexicographic_values(sa,labels,parent,birth,d[name],row,target,count)
            result.append({'order':target,'distinct_factors':len(vector),
                'residue_vector_format':'signed64 little endian, lexicographic order of distinct factors',
                'sha256':hashlib.sha256(vector.astype('<i8',copy=False).tobytes()).hexdigest()})
    return {'checkpoint':path.name,'modulus':metadata['modulus'],'completed_order':row,
        'cover_length':len(labels),'factor_row_digests':result,
        'scope':'Checksums of saved rows only; neither a fresh scan nor an all-orders proof.'}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('checkpoint',type=Path);ap.add_argument('--output',type=Path)
    arg=ap.parse_args();f.low_cpu();out=digest(arg.checkpoint)
    if arg.output:arg.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
