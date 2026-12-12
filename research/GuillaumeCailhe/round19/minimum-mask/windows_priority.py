"""Checked Windows scheduling setup; a no-op on other platforms."""
import os

def configure():
    if os.name != 'nt':
        return {'platform': os.name, 'windows_scheduling': False}
    import ctypes
    from ctypes import wintypes
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel.GetCurrentProcess.restype = ctypes.c_void_p
    kernel.GetCurrentProcess.argtypes = []
    kernel.SetPriorityClass.argtypes = [ctypes.c_void_p, wintypes.DWORD]
    kernel.SetPriorityClass.restype = wintypes.BOOL
    kernel.SetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    kernel.SetProcessAffinityMask.restype = wintypes.BOOL
    handle = kernel.GetCurrentProcess()
    if not kernel.SetPriorityClass(handle, 0x4000):
        raise ctypes.WinError(ctypes.get_last_error())
    if not kernel.SetProcessAffinityMask(handle, 1):
        raise ctypes.WinError(ctypes.get_last_error())
    return {'platform': os.name, 'below_normal_set': True, 'affinity_mask_set': 1}
