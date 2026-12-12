"""Small independent integer and saved-adjacency checks (no big search)."""
import json
from pathlib import Path
from math import isqrt
import numpy as np
R=Path(__file__).parent

def root_bound(s):
    # Direct quadratic inequality from degree convexity and the two-path bound.
    low,high=0,s*(s-1)//2
    while low<high:
        e=(low+high+1)//2
        if 4*e*e-2*s*e-s*s*(s-1)<=0:low=e
        else:high=e-1
    return low

for s in range(10001):
    assert root_bound(s)==(0 if s==0 else (s+isqrt(s*s*(4*s-3)))//4)
trials=json.loads((R/'interpolation-results.json').read_text())
for row in trials['tests']:
    q,s,n,d,a=(row[k] for k in ['q','deleted','remaining','d','actual_added_degree'])
    assert q*s-2*root_bound(s)<=row['cut']<=(q-d+a+1)*n
    assert n>=d*d-d+1 if d else True
saved=json.loads((R/'cayley48-results.json').read_text())
A=np.zeros((48,48),dtype=np.int64)
for u,adj in enumerate(saved['adjacency']):A[u,adj]=1
assert np.array_equal(A,A.T) and not np.trace(A) and np.all(A.sum(axis=1)==7)
square=A@A; off=~np.eye(48,dtype=bool)
assert square[off].max()==1 and np.all(square.diagonal()==7)
D=np.zeros((48,48),dtype=np.int64)
for u,adj in enumerate(saved['deficiency_adjacency']):D[u,adj]=1
assert np.array_equal(D,(square==0).astype(np.int64))
assert np.array_equal(square,6*np.eye(48,dtype=np.int64)+np.ones((48,48),dtype=np.int64)-D)
assert np.array_equal(A@D,D@A)
assert np.all(np.diag(A@A@A)==6)
assert not np.array_equal(D@D,4*D+5*np.eye(48,dtype=np.int64)) # D is not a union of K6.
out={'scalar_reiman_checks':10001,'saved_cut_trials_checked':len(trials['tests']),
     'cayley48_full_matrix_check':True,'deficiency_identity_and_commutation':True,
     'scope':'Independent scalar quadratic test and saved full graph adjacency; no asymptotic extrapolation.'}
(R/'independent-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
