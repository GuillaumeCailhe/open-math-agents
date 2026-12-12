"""Independent stable-ID/transfer audit using collision-free synthetic values.

No determinant arithmetic is tested: exact factor bytes define the reference.
Original scanner modules are read-only, and Numba caches stay in this folder.
"""
import os,sys,json,time,hashlib,argparse,ast
from pathlib import Path
ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source',type=Path,help='Directory containing factor_scan.py and extend_checkpoint.py')
args=parser.parse_args()
SOURCE=args.source.resolve() if args.source else (ROOT.parent if (ROOT.parent/'factor_scan.py').is_file() else ROOT.parent/'factor-scan')
sources_at_import={name:(SOURCE/name).read_bytes() for name in ('factor_scan.py','extend_checkpoint.py')}
sys.dont_write_bytecode=True
os.environ['NUMBA_CACHE_DIR']=str(ROOT/'numba-cache')
sys.path.insert(0,str(SOURCE))
import factor_scan as f
import extend_checkpoint as e
f.low_cpu()
np=f.np

def partition(target,row):
    word=f.word(f.cover_length(target));sa,lcp,b,o,_=f.prepare(word,target)
    state=f.initial_state(word,b);state['prev'].fill(0)
    count,relabels=e.refine_only(word,sa,b,o,row,*(state[k] for k in ('labels','parent','birth','left','right')))
    return word,sa,state,count

def historical_ids(state,row):
    out=[]
    for cid in map(int,state['labels']):
        seen=set()
        while int(state['birth'][cid])>row:
            assert cid not in seen;seen.add(cid)
            older=int(state['parent'][cid]);assert state['birth'][older]<state['birth'][cid]
            cid=older
        out.append(cid)
    return out

def check_history(word,state,row):
    raw=bytes(word);tests=0;maximum_steps=0
    for h in range(1,row+1):
        ids=historical_ids(state,h);by_id={};by_word={};length=2*h-1;valid=len(raw)-length+1
        for pos,cid in enumerate(ids):
            key=raw[pos:pos+length] if pos<valid else ('inactive',pos)
            assert by_id.setdefault(cid,key)==key
            assert by_word.setdefault(key,cid)==cid
            tests+=1
    return tests

def one(oldtarget,row):
    newtarget=2*oldtarget
    oldword,oldsa,old,ocount=partition(oldtarget,row)
    newword,newsa,new,ncount=partition(newtarget,row)
    assert np.array_equal(oldword,newword[:len(oldword)]) and ocount==ncount
    history_tests=check_history(oldword,old,row)+check_history(newword,new,row)
    oldraw=bytes(oldword);newraw=bytes(newword)
    values={}
    for h in (row-1,row):
        length=2*h-1
        words=sorted({oldraw[k:k+length] for k in range(len(oldraw)-length+1)})
        assert set(words)=={newraw[k:k+length] for k in range(len(newraw)-length+1)}
        values[h]={s:h*100000+i+1 for i,s in enumerate(words)}
    # Unused historical slots deliberately contain poison, not zero.
    old['pp'].fill(-1);old['prev'].fill(-1)
    for h,buffer in [(row,old['prev']),(row-1,old['pp'])]:
        ids=historical_ids(old,h);length=2*h-1;assigned={}
        for pos in range(len(oldword)-length+1):
            cid=ids[pos];value=values[h][oldraw[pos:pos+length]]
            assert assigned.setdefault(cid,value)==value;buffer[cid]=value
    checked,active=e.transfer(old['labels'],old['parent'],old['birth'],old['pp'],old['prev'],len(oldword),row,
        *(new[k] for k in ('labels','parent','birth','left')),newsa,ncount,new['pp'],new['prev'])
    checks=0
    for h,buffer in [(row,new['prev']),(row-1,new['pp'])]:
        ids=historical_ids(new,h);length=2*h-1
        for pos in range(len(newword)-length+1):
            assert int(buffer[ids[pos]])==values[h][newraw[pos:pos+length]]
            checks+=1
    # These two boundary positions are intentionally absent from the transfer
    # loop, but their old-row-(R-1) classes were filled via other extensions.
    last_two_historical_ids=historical_ids(new,row-1)[len(newword)-2*row+2:len(newword)-2*row+4]
    assert all(new['pp'][i]>0 for i in last_two_historical_ids)
    newborn=[i for i in range(ncount) if int(new['birth'][i])==row]
    assert newborn # demonstrates that ancestor lookup is actually exercised
    return {'old_target':oldtarget,'row':row,'new_target':newtarget,'class_count':ncount,
            'all_history_position_checks':history_tests,'synthetic_row_value_checks':checks,
            'transfer_positions':checked,'active_current_classes':active,'newborn_ids_in_transfer_row':len(newborn),
            'two_extra_historical_boundary_positions_covered':True}

start=time.monotonic();rows=[one(32,r) for r in [2,3,8,15,16,31]]+[one(64,48)]
kernel_hashes={}
for filename,names in [('factor_scan.py',{'ancestor'}),('extend_checkpoint.py',{'refine_only','transfer'})]:
    before={n.name:ast.dump(n,include_attributes=False) for n in ast.parse(sources_at_import[filename]).body if isinstance(n,ast.FunctionDef) and n.name in names}
    after={n.name:ast.dump(n,include_attributes=False) for n in ast.parse((SOURCE/filename).read_bytes()).body if isinstance(n,ast.FunctionDef) and n.name in names}
    assert before==after,'Transfer kernels changed during this audit'
    kernel_hashes.update({name:hashlib.sha256(value.encode()).hexdigest() for name,value in before.items()})
out={'status':'pass','cases':rows,'seconds':round(time.monotonic()-start,3),
     'source_hashes_at_import':{name:hashlib.sha256(data).hexdigest() for name,data in sources_at_import.items()},
     'kernel_AST_sha256':kernel_hashes,'transfer_kernels_unchanged_during_test':True,
     'scope':'Stable/history IDs checked against actual factor bytes; transfer values are injective per-word row tags, not Hankel residues. No large scan replay.'}
(ROOT/'history-transfer-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
