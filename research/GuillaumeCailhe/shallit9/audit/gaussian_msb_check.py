"""Independent Python-bigint Gaussian checks at very large shifts.

Sequence generation is a MSB automaton; no substitution-prefix generator is used.
The tested implementation is imported solely for its compiled chunk61 routine.
"""
import os,sys,json,random,time,hashlib,argparse,ast
from pathlib import Path
ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--scanner',type=Path,help='Path to hankel_scan.py; default ../hankel_scan.py relative to this file')
args=parser.parse_args()
SOURCE=args.scanner.resolve() if args.scanner else ROOT.parent/'hankel_scan.py'
if args.scanner is None and not SOURCE.is_file():SOURCE=ROOT.parent/'third-target'/'hankel_scan.py'
assert SOURCE.is_file(), 'Provide --scanner path/to/hankel_scan.py'
sys.dont_write_bytecode=True
os.environ['NUMBA_CACHE_DIR']=str(ROOT/'numba-cache')
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMBA_NUM_THREADS'):os.environ[key]='1'
import importlib.util
spec=importlib.util.spec_from_file_location('hankel_scan',SOURCE)
tested=importlib.util.module_from_spec(spec);sys.modules['hankel_scan']=tested
spec.loader.exec_module(tested)
tested.restrict_cpu()
P=2**61-1
E=(1,2,1,3);O=(2,3,4,2)

def term(index):
    state=1
    for bit in format(index,'b'):
        state=(O if bit=='1' else E)[state-1]
    return state

def gaussian(matrix):
    a=[[int(x)%P for x in row] for row in matrix];n=len(a);out=1
    for col in range(n):
        pivot=next((r for r in range(col,n) if a[r][col]),None)
        if pivot is None:return 0
        if pivot!=col:a[col],a[pivot]=a[pivot],a[col];out=-out
        v=a[col][col];out=out*v%P;inverse=pow(v,-1,P)
        for r in range(col+1,n):
            factor=a[r][col]*inverse%P
            if factor:
                for c in range(col+1,n):a[r][c]=(a[r][c]-factor*a[col][c])%P
            a[r][col]=0
    return out%P

assert gaussian([[0,1],[1,0]])==P-1
assert gaussian([[1,2],[2,4]])==0
assert gaussian([[P-1,0],[0,P-2]])==2
start=time.monotonic();rng=random.Random(912612)
shifts=[0,1,2,2**16-1,2**31-1,2**31+1,2**61-1,2**64+37,2**127-1,2**127+12345]
shifts += [rng.getrandbits(128) for _ in range(6)]
orders=[1,2,3,4,7,8,13,16,31,32,47,64]
rows=[]
for k in shifts:
    window=[term(k+i) for i in range(127)]
    pp=tested.np.ones(129,dtype=tested.np.int64)
    prev=tested.np.array(window,dtype=tested.np.int64)
    residues={1:int(prev[0])}
    for n in range(2,65):
        pp,prev,done,cells,zeros,zc=tested.chunk61(pp,prev,n-1,1,P)
        assert done==n and not zc,(k,n,zc)
        residues[n]=int(prev[0])
    for n in orders:
        actual=gaussian([[window[i+j] for j in range(n)] for i in range(n)])
        assert actual==residues[n] and actual!=0,(k,n,actual,residues[n])
        rows.append({'shift':str(k),'order':n,'gaussian_residue':actual})
function_hashes={node.name:hashlib.sha256(ast.dump(node,include_attributes=False).encode()).hexdigest()
    for node in ast.parse(SOURCE.read_text()).body if isinstance(node,ast.FunctionDef) and node.name in ('chunk61','mul61','pow61')}
out={'status':'pass','source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
     'backend_function_ast_sha256':function_hashes,
     'modulus':P,'independent_algorithm':'Gaussian elimination with Python arbitrary-precision integers and pow(v,-1,p)',
     'sequence_generator':'MSB automaton E=(1,2,1,3), O=(2,3,4,2), initial state 1',
     'maximum_shift_bits':max(k.bit_length() for k in shifts),
     'gaussian_hankel_comparisons':len(rows),'native_condensation_windows':len(shifts),
     'native_orders_per_window':64,'controls':3,'seconds':round(time.monotonic()-start,3),
     'scope':'Finite independent checks; does not certify the full long scan or all orders.', 'checks':rows}
(ROOT/'gaussian-msb-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='checks'},indent=2))
