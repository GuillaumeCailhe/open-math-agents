"""Exact small certificate for a finite-ring corollary; not a new LTS lambda record."""
import ctypes
import json
import os
from fractions import Fraction as F
from math import comb
if not __debug__:
    raise RuntimeError("Assertions required")
if os.name == 'nt':
    k = ctypes.WinDLL('kernel32', use_last_error=True)
    k.GetCurrentProcess.restype = ctypes.c_void_p
    k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    k.SetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    h = k.GetCurrentProcess()
    if not k.SetPriorityClass(h, 0x4000) or not k.SetProcessAffinityMask(h, 1):
        raise ctypes.WinError(ctypes.get_last_error())

def action(c):
    out = [F(0)] * (len(c) + 3)
    for j, a in enumerate(c):
        out[0] += a/F(2*(j+3))
        out[1] += a/F(j+2)
        out[2] += a/F(2*(j+1))
        for r in range(j+1):
            out[r+3] -= a*F(2*(-1)**r*comb(j,r), (r+1)*(r+2)*(r+3))
    return out

def inner(a,b):
    return sum((x*y/F(i+j+1) for i,x in enumerate(a) for j,y in enumerate(b)),F(0))

g=action([F(1),F(3)])
assert g == [F(13,24), F(3,2), F(5,4), F(-4,3), F(1,4)]
L=inner(g,action(g))/inner(g,g)
assert L == F(8696591,15212670)
# Exact square norm: s=x+y has density s on [0,1] and 2-s on [1,2].
trace_square=F(1,24)+(F(1,2)-F(1,4)+F(1,24))
assert trace_square == F(1,3)
theta_square_upper=trace_square/L**2-1
assert 0 < theta_square_upper < F(1,49)
assert L**2-F(49,150) == F(31754368507,231425328528900)
# Independent structural self-test: monomial moments must be symmetric.
for i in range(9):
    for j in range(9):
        a=[F(0)]*i+[F(1)];b=[F(0)]*j+[F(1)]
        assert inner(a,action(b)) == inner(b,action(a))
print(json.dumps({'ok':True,'g_coefficients':[str(x) for x in g],
 'rayleigh_lower':str(L),'trace_T_squared':str(trace_square),
 'theta_squared_upper':str(theta_square_upper),'relative_error_base_upper':'1/7',
 'scope':'uniform K=1 cyclic NK; relative error < 7^(-N) for N>=2; written spectral proof required'},sort_keys=True))
