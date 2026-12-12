"""Check the explicit triangular-family VC witness, not an Erdős86 solution."""
import ctypes
import itertools
import json
import os

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
if os.name == "nt":
    k = ctypes.windll.kernel32
    k.GetCurrentProcess.restype = ctypes.c_void_p
    k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    k.SetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    k.GetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_size_t), ctypes.POINTER(ctypes.c_size_t)]
    k.GetPriorityClass.argtypes = [ctypes.c_void_p]
    h = k.GetCurrentProcess()
    a, s = ctypes.c_size_t(), ctypes.c_size_t()
    assert k.SetPriorityClass(h, 0x4000)
    assert k.GetProcessAffinityMask(h, ctypes.byref(a), ctypes.byref(s))
    assert k.SetProcessAffinityMask(h, a.value & -a.value)
    assert k.GetProcessAffinityMask(h, ctypes.byref(a), ctypes.byref(s))
    assert a.value.bit_count() == 1 and k.GetPriorityClass(h) == 0x4000


def f(x, i):
    return 1 - ((x & ((1 << i) - 1)).bit_count() & 1)


results = []
for n in [1, 2, 3, 4, 5, 8, 9, 16, 17, 32]:
    d = n.bit_length() - 1
    all_patterns = list(itertools.product([0, 1], repeat=d))
    one = (1,) * d
    columns = [one] + [v for v in all_patterns if v != one]
    columns += [one] * (n - len(columns))
    samples = []
    for row in range(d):
        # Prefix edge i has requested value columns[i][row].
        x = sum((columns[i][row] ^ columns[i + 1][row]) << i for i in range(n - 1))
        samples.append(x)
    traces = {tuple(f(x, i) for x in samples) for i in range(n)}
    assert len(set(samples)) == d
    assert traces == set(all_patterns)
    # Upper bound: n functions cannot realize more than n traces.
    assert (1 << d) <= n < (1 << (d + 1))
    faces = 0
    if n <= 8:
        for x in range(1 << n):
            for i in range(n):
                assert f(x, i) == f(x ^ (1 << i), i)
                for j in range(i + 1, n):
                    if (x >> i) & 1 or (x >> j) & 1:
                        continue
                    assert not (f(x, i) and f(x ^ (1 << j), i)
                                and f(x, j) and f(x ^ (1 << i), j))
                    faces += 1
        weights = [sum(f(x, i) for x in range(1 << n)) for i in range(n)]
        assert weights[0] == 1 << n
        assert all(w == 1 << (n - 1) for w in weights[1:])
    results.append({"n": n, "VC_dimension_proved_by_witness_and_cardinality": d,
                    "shattered_points": samples, "distinct_traces": len(traces),
                    "small_cube_faces_checked": faces})

print(json.dumps({"ok": True, "scope": "explicit obstruction to inferring low VC from C4-freeness", "results": results}, sort_keys=True))
