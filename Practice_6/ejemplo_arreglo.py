import numpy as np
import ctypes
import statistics
import time
if __name__ == '__main__':
    N = 10
    time_py = []
    time_c = []
    arr_float = np.random.rand(N).astype(np.float32)
    arr_float2 = np.random.rand(N).astype(np.float32)
    print(arr_float)
    print(arr_float2)

    

    for _ in range(50):
        lib = ctypes.CDLL('./lib_sumar_u.so')
        lib.sumar_unidad.argtypes = [np.ctypeslib.ndpointer(dtype=np.float32), ctypes.c_int]
        lib.sumar_uno_asm.argtypes = [np.ctypeslib.ndpointer(dtype=np.float32), ctypes.c_int]

        t1 = time.perf_counter()
        lib.sumar_unidad(arr_float, N)
        t1_f= time.perf_counter()
        time_c.append(t1-t1_f)

        print(f'Arreglo 1 sumado: {arr_float}')

        t2 = time.perf_counter()
        lib.sumar_uno_asm(arr_float2, N)
        t2_f= time.perf_counter()
        time_py.append(t2-t2_f)

        print(f'Arreglo 2 sumado: {arr_float2}')

        print(f'Mediana C: {statistics.median(time_c)}')
        print(f'Mediana C: {statistics.median(time_py)}')

        