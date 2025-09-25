# sudo apt install python3-pip
# sudo apt install numpy
# sudo apt install matplotlib 

import numpy as np
import ctypes
import time
import statistics

if __name__ == '__main__': 
    arr_float = np.random.rand(10).astype(np.float32)
    print(type(arr_float[0]))
    arr_float2 = np.copy(arr_float)
    
    lib = ctypes.CDLL('./lib_operacion_arreglo.so')
    lib.sumar_unidad.argtypes = [np.ctypeslib.ndpointer(dtype=np.float32), ctypes.c_int]
    lib.sumar_unidad_asm.argtypes = [np.ctypeslib.ndpointer(dtype=np.float32), ctypes.c_int]

    lista1 = []
    lista2 = []

    for _ in range(50):
        t1 = time.perf_counter()
        lib.sumar_unidad(arr_float, 10)
        t1_f = time.perf_counter()
        lista1.append(t1_f-t1)

        t2 = time.perf_counter()
        lib.sumar_unidad_asm(arr_float2, 10)
        t2_f = time.perf_counter()   
        lista2.append(t2_f-t2)

    print(statistics.median(lista1))
    print(statistics.median(lista2))