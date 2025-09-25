import ctypes

def factorial_python(N):
    result = 1
    for i in range(1,N+1):
        result = result*i
    return result

    
if __name__ == '__main__':
    lib = ctypes.CDLL('./lib_factorial.so')
    lib.factorial_c.argtypes = [ctypes.c_ulonglong]
    lib.factorial_c.restype = ctypes.c_ulonglong

    N = 10
    resultado_python = factorial_python(N)
    resultado_c = lib.factorial_c(N)

    print("El resultado en Python es", resultado_python)
    print("El resultado en C es", resultado_c)