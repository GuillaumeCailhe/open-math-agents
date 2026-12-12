"""Opt-in official-kickmix adapter for one exact GF12 representation.

Only the uncontrolled primitive is replaced. Official controlled-add and
measurement-uncompute methods remain responsible for quantum controls.
Gates are generated/reviewed by evaluate.py; no global monkey patching.
"""
import json
from pathlib import Path
import kickmix as km

GATES=json.loads((Path(__file__).with_name('optimized-gates.json')).read_text())

def _emit(builder,lhs,rhs,target):
    wires=list(lhs)+list(rhs)+list(target)
    for op,*args in GATES:
        if op=='CX':builder.cx(*(wires[i] for i in args))
        else:builder.ccx(*(wires[i] for i in args))

def ixor_gf12_mul(builder,lhs,rhs,*,target,field=None,control=True):
    """target ^= lhs*rhs; factors restored, arbitrary accumulator allowed.

    For degree/modulus other than12/0x1053, defer to the official generator.
    Register disjointness is checked explicitly for the optimized path.
    """
    if field is None:field=km.GF2Field(len(target))
    if field.degree!=12 or field.modulus!=0x1053:
        return builder.ixor_gf2_mul(lhs,rhs,target=target,field=field,control=control)
    if any(len(reg)!=12 for reg in (lhs,rhs,target)):
        raise ValueError('three twelve-qubit registers required')
    wires=list(lhs)+list(rhs)+list(target)
    if any(not isinstance(q,km.q) for q in wires):raise TypeError('quantum registers required')
    if len(set(map(str,wires)))!=36:raise ValueError('registers must be pairwise disjoint')
    if isinstance(control,bool):
        if control:_emit(builder,lhs,rhs,target)
    elif isinstance(control,km.b):
        builder.push_condition(control)
        _emit(builder,lhs,rhs,target)
        builder.pop_condition()
    elif isinstance(control,km.q):
        if str(control) in set(map(str,wires)):raise ValueError('quantum control must be disjoint')
        temp=builder.alloc_qubits(12)
        builder.reset(temp)
        _emit(builder,lhs,rhs,temp)
        builder.gf2_iadd(temp,target=target,field=field,control=control)
        builder.del_gf2_mul(lhs,rhs,target=temp,field=field)
        builder.free(temp)
    else:raise TypeError('control must be bool, kickmix.b or kickmix.q')
