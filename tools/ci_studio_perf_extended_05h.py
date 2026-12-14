"""Desempenho/memoria estendidos (HF-FIRST-05H Fase M).

Mede tempo de instanciacao do Studio (3 repeticoes), pico de alocacoes Python
(tracemalloc) em aberturas repetidas e working set do processo no Windows
(quando disponivel). Sem rede, sem IA, sem render.
Saida: <RAIZ>/.workspace/benchmarks/hf05h/perf-extended.json
"""

import ctypes
import json
import os
import sys
import time
import tracemalloc

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
MAIN_ROOT = os.path.realpath(os.path.join(ROOT, '..', '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

os.environ.setdefault('STUDIO_AI_POLICY', 'stub-only')
os.environ.setdefault('STUDIO_AI_BUDGET_CALLS', '0')
os.environ.setdefault('STUDIO_AI_LIMITS_FILE',
                      os.path.join(ROOT, '.workspace', 'tmp', 'hf05h', 'ai-limits-perf.json'))

import studio_queue  # noqa: E402
import video_studio  # noqa: E402


def _working_set_bytes():
    try:
        class Counters(ctypes.Structure):
            _fields_ = [('cb', ctypes.c_ulong), ('PageFaultCount', ctypes.c_ulong),
                        ('PeakWorkingSetSize', ctypes.c_size_t), ('WorkingSetSize', ctypes.c_size_t),
                        ('QuotaPeakPagedPoolUsage', ctypes.c_size_t), ('QuotaPagedPoolUsage', ctypes.c_size_t),
                        ('QuotaPeakNonPagedPoolUsage', ctypes.c_size_t), ('QuotaNonPagedPoolUsage', ctypes.c_size_t),
                        ('PagefileUsage', ctypes.c_size_t), ('PeakPagefileUsage', ctypes.c_size_t)]
        counters = Counters()
        counters.cb = ctypes.sizeof(counters)
        kernel32 = ctypes.windll.kernel32
        kernel32.GetCurrentProcess.restype = ctypes.c_void_p
        handle = kernel32.GetCurrentProcess()
        ok = False
        for lib_name in ('psapi', 'kernel32'):
            lib = getattr(ctypes.windll, lib_name)
            fn = getattr(lib, 'K32GetProcessMemoryInfo', None) or getattr(lib, 'GetProcessMemoryInfo', None)
            if fn is not None:
                fn.argtypes = [ctypes.c_void_p, ctypes.POINTER(Counters), ctypes.c_ulong]
                fn.restype = ctypes.c_int
                ok = bool(fn(handle, ctypes.byref(counters), counters.cb))
                break
        return int(counters.WorkingSetSize) if ok else None
    except Exception:
        return None


def main():
    instantiation_ms = []
    studios = []
    try:
        for _ in range(3):
            t0 = time.perf_counter()
            studio = video_studio.Studio(ROOT, 0, auto_start_queue=False)
            instantiation_ms.append((time.perf_counter() - t0) * 1000.0)
            studios.append(studio)
        studio = studios[0]
        studio.queue = studio_queue.StudioQueue(
            studio, auto_start=False,
            db_path=os.path.join(ROOT, '.workspace', 'tmp', 'perf-extended-05h.sqlite'))
        wid = 'hf05h-perf-mem'
        import shutil
        shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)
        # cria via projeto existente do catalogo, se disponivel
        projects = studio.list_projects()
        project_path = None
        for proj in projects:
            if (proj.get('path') or '').endswith('.project.json'):
                project_path = proj['path']
                try:
                    opened = studio.create_work({'id': wid, 'name': 'Perf memoria 05H',
                                                 'project': project_path, 'template': 'blank'})
                    break
                except Exception:
                    project_path = None
        tracemalloc.start()
        t0 = time.perf_counter()
        opens = 0
        if project_path:
            for _ in range(5):
                studio.open_work(wid)
                opens += 1
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        _current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        t0 = time.perf_counter()
        readiness = studio.check_readiness()
        readiness_ms = (time.perf_counter() - t0) * 1000.0
        out = {
            'studioInstantiationMs': [round(v, 2) for v in instantiation_ms],
            'openWorkReps': opens,
            'openWorkTotalMs': round(elapsed_ms, 2),
            'tracemallocPeakBytes': peak,
            'workingSetBytes': _working_set_bytes(),
            'readinessMs': round(readiness_ms, 2),
            'readinessReady': bool(readiness.get('ready')),
        }
        dest_dir = os.path.join(MAIN_ROOT, '.workspace', 'benchmarks', 'hf05h')
        os.makedirs(dest_dir, exist_ok=True)
        dest = os.path.join(dest_dir, 'perf-extended.json')
        with open(dest, 'w', encoding='utf-8') as fh:
            json.dump(out, fh, ensure_ascii=False, indent=1)
        print('perf-extended:', dest)
        print(json.dumps(out, ensure_ascii=False))
        return 0
    finally:
        for st in studios:
            try:
                st.close()
            except Exception:
                pass
        import shutil
        shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', 'hf05h-perf-mem'),
                      ignore_errors=True)


if __name__ == '__main__':
    raise SystemExit(main())
