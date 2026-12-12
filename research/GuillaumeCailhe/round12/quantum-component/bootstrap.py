"""Fetch the small official PyPI wheel, verify its digest, unpack locally only."""
from pathlib import Path
import urllib.request,json,hashlib,zipfile,ctypes,os,sys
BASE=Path(__file__).resolve().parent
def limit_cpu():
    if os.name=='nt':
        k=ctypes.windll.kernel32
        k.GetCurrentProcess.restype=ctypes.c_void_p
        k.GetProcessAffinityMask.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_size_t),ctypes.POINTER(ctypes.c_size_t)]
        k.SetProcessAffinityMask.argtypes=[ctypes.c_void_p,ctypes.c_size_t]
        k.SetPriorityClass.argtypes=[ctypes.c_void_p,ctypes.c_uint32]
        k.GetPriorityClass.argtypes=[ctypes.c_void_p]
        h=k.GetCurrentProcess()
        assert k.SetPriorityClass(h,0x4000) # BELOW_NORMAL_PRIORITY_CLASS
        available=ctypes.c_size_t(); system=ctypes.c_size_t()
        assert k.GetProcessAffinityMask(h,ctypes.byref(available),ctypes.byref(system))
        assert k.SetProcessAffinityMask(h,available.value & -available.value)
        assert k.GetProcessAffinityMask(h,ctypes.byref(available),ctypes.byref(system))
        assert available.value.bit_count()==1 and k.GetPriorityClass(h)==0x4000
        return {'priority_class':'0x4000','affinity_mask':available.value,'single_cpu':True}
limit_cpu()
if __name__=='__main__':
    meta=json.load(urllib.request.urlopen('https://pypi.org/pypi/kickmix/1.0.0/json'))
    wheel=next(x for x in meta['urls'] if x['filename'].endswith('cp312-cp312-win_amd64.whl'))
    assert wheel['size']<2_000_000
    data=urllib.request.urlopen(wheel['url']).read(2_000_001)
    assert len(data)==wheel['size']
    assert hashlib.sha256(data).hexdigest()==wheel['digests']['sha256']
    path=BASE/wheel['filename']; path.write_bytes(data)
    target=(BASE/'official-wheel').resolve()
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            assert (target/name).resolve().is_relative_to(target)
        z.extractall(target)
    evidence={'metadata_url':'https://pypi.org/pypi/kickmix/1.0.0/json',
              'filename':wheel['filename'],'size':len(data),'sha256':wheel['digests']['sha256'],
              'source_url':wheel['url'],'installation':'none; local wheel extraction only'}
    (BASE/'wheel-evidence.json').write_text(json.dumps(evidence,indent=2)+'\n')
    sys.path.insert(0,str(target))
    import kickmix
    print(json.dumps(evidence));print(kickmix.__file__);print(dir(kickmix))
