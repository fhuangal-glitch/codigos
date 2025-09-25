import ctypes
import time

def factorial(N):
    result = 1
    for i in range(1, N+1):
        result = result*i
    return result

if __name__ == '__main__':
    lib = ctypes.CDLL('./lib_factorial.so')
    lib.factorial_c.argtypes = [ctypes.c_ulonglong]
    lib.factorial_c.restype = ctypes.c_ulonglong

    N = 20

    resultado_c = lib.factorial_c(N)
    resultado_py = factorial(N)

    print(f'El resultado en Python es {resultado_py}')
    print(f'El resultado en C es {resultado_c}')