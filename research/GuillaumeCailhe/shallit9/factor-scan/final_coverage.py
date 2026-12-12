"""Standard-library final artifact/coverage checks; no determinant replay.
Verifies result, source/checkpoint hashes, NPZ scalar metadata, word bytes,
prime modulus, complete bigram cover, and the saved row-digest manifest.
"""
import argparse,ast,ctypes,hashlib,json,os,struct,zipfile
from pathlib import Path
BASE=Path(__file__).parent
P=2**61-1

def low_cpu():
    if os.name!='nt':return
    from ctypes import wintypes
    w=ctypes.WinDLL('kernel32');w.GetCurrentProcess.restype=wintypes.HANDLE;h=w.GetCurrentProcess()
    w.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];assert w.SetPriorityClass(h,0x4000)
    w.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];assert w.SetProcessAffinityMask(h,1)

def sha(path):
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()

def npy(archive,name):
    with archive.open(name+'.npy') as stream:
        assert stream.read(6)==b'\x93NUMPY'
        major,minor=stream.read(2)
        size=struct.unpack('<H' if major==1 else '<I',stream.read(2 if major==1 else 4))[0]
        assert size<1000000
        header=ast.literal_eval(stream.read(size).decode('utf-8' if major==3 else 'latin1'))
        assert not header['fortran_order']
        return header,stream.read()

def build(result_path,digest_path):
    r=json.loads(result_path.read_text());d=json.loads(digest_path.read_text())
    N=r['target_order'];assert N>=2
    assert r['completed_order']==r['all_nonzero_through_order']==N
    assert r['modulus']==P and r['modular_zero_classes']==0 and not r['counterexample_found']
    assert set(r['source_hashes'])=={'factor_scan.py','campaign.py'}
    for name,digest in r['source_hashes'].items():assert sha(BASE/name)==digest
    record=next(x for x in r['checkpoints_created_this_process'] if x['path'].endswith(f'-row{N}.npz'))
    assert Path(record['path']).name==record['path']
    checkpoint=BASE/record['path'];assert checkpoint.stat().st_size==record['bytes']
    assert sha(checkpoint)==record['sha256']
    with zipfile.ZipFile(checkpoint) as archive:
        h,raw=npy(archive,'metadata');assert h['shape']==() and h['descr'][1]=='U'
        meta=json.loads(raw.decode('utf-32-le' if h['descr'][0]=='<' else 'utf-32-be'))
        assert meta['completed_order']==meta['all_nonzero_through_order']==N
        assert meta['modulus']==P and meta['modular_zero_classes']==0 and meta['source_hashes']==r['source_hashes']
        h,raw=npy(archive,'meta');assert h['shape']==(7,) and h['descr'][1:]=='i8'
        stats=struct.unpack(('<' if h['descr'][0]=='<' else '>')+'7q',raw)
        assert stats[0]==N and stats[1]==r['classes_including_inactive'] and stats[2]==r['distinct_factor_residues'] and stats[-1]==0
        assert stats[3]==r['positions_relabelled'] and stats[4]==r['maximum_parent_steps']<=2
        assert meta['classes_including_inactive']==stats[1] and meta['distinct_factor_residues']==stats[2]
        h,wordbytes=npy(archive,'word');assert h['descr']=='|u1' and h['shape']==(r['cover_length'],)
        assert hashlib.sha256(wordbytes).hexdigest()==r['word_sha256']
        h,raw=npy(archive,'birth');assert h['descr'][1:]=='i4'
        fmt=('<' if h['descr'][0]=='<' else '>')+'i'
        oldclass=sum(x[0]<=N-1 for x in struct.iter_unpack(fmt,raw[:4*stats[1]]))
    images={1:(1,2),2:(2,3),3:(1,4),4:(3,2)}
    pairs=set(images.values())
    while True:
        new=pairs|{(images[x][-1],images[y][0]) for x,y in pairs}
        if new==pairs:break
        pairs=new
    s=bytearray([1])
    while len(s)<r['cover_length']:
        t=bytearray(2*len(s))
        for j,x in enumerate(s):t[2*j],t[2*j+1]=images[x]
        s=t
    s=s[:r['cover_length']]
    assert bytes(s)==wordbytes
    assert len(pairs)==9 and pairs==set(zip(s[:24],s[1:25]))
    L=1
    while 2*N-1>L+1:L*=2
    assert r['cover_length']>=25*L
    lucas=4
    for repeat in range(59):lucas=(lucas*lucas-2)%P
    assert lucas==0 and all(61%q for q in range(2,8))
    assert d['completed_order']==N and d['modulus']==P and d['cover_length']==r['cover_length']
    rows={x['order']:x for x in d['factor_row_digests']};assert set(rows)=={N-1,N}
    assert rows[N]['distinct_factors']==stats[1]-(2*N-2)
    assert rows[N-1]['distinct_factors']==oldclass-(2*N-4)
    for row in rows.values():assert len(row['sha256'])==64;int(row['sha256'],16)
    return {'problem':'Shallit9','status':'finite_order_all_shifts_certified',
        'orders_inclusive':[1,N],'shifts':'all integers k>=0','completed_order':N,
        'modulus':str(P),'modulus_display':'2^61-1','prime_check':'Lucas-Lehmer, exponent61 prime',
        'legal_bigrams':[''.join(map(str,x)) for x in sorted(pairs)],'pair_cover_prefix':list(s[:25]),
        'block_length':L,'required_prefix_length':25*L,'actual_prefix_length':r['cover_length'],
        'proof':'Every factor of length<=2^t+1 lies inside mu^t(xy) for a legal bigramxy. All legal bigrams occur in prefix25. The exact factor-class modular scan covers this whole image and reports no zero through the completed order.',
        'distinct_factor_residues':r['distinct_factor_residues'],'factor_row_digests':d['factor_row_digests'],
        'source_raw_sha256':r['source_hashes'],'scan_result':result_path.name,'scan_result_sha256':sha(result_path),
        'checkpoint':record,'digest_manifest':digest_path.name,'digest_manifest_sha256':sha(digest_path),
        'coverage_checker_sha256':sha(Path(__file__)),'elapsed_seconds':r['elapsed_seconds'],
        'peak_rss_bytes':r['peak_rss_bytes'],'counterexample_found':False,'infinite_order_problem_solved':False,
        'residues_recomputed_by_this_checker':False,
        'scope':'Lightweight coverage/artifact verification binds the recorded finite scan; it does not replay its billions of residue operations or prove the infinite statement.'}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--result',type=Path,default=BASE/'m61-65536-result.json')
    ap.add_argument('--digests',type=Path,default=BASE/'m61-row65536-lex-digests.json')
    ap.add_argument('--output',type=Path,default=BASE/'m61-65536-coverage.json');arg=ap.parse_args();low_cpu()
    out=build(arg.result,arg.digests);arg.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
