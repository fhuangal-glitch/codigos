import ctypes

if __name__ == '__main__':
    lib = ctypes.CDLL('./lib_operaciones.so')
    lib.suma_int.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int]
    lib.suma_int.restype = ctypes.c_int

    lib.suma_int_asm.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int]
    lib.suma_int_asm.restype = ctypes.c_int

    lib.op_flotante.argtypes = [ctypes.c_float, ctypes.c_float, ctypes.c_float]
    lib.op_flotante.restype = ctypes.c_float

    lib.op_double.argtypes = [ctypes.c_double, ctypes.c_double, ctypes.c_double]
    lib.op_double.restype = ctypes.c_double

    a = 10
    b = 100
    c = 1000

    result = lib.suma_int(a, b, c)
    print(result)

    a = 10
    b = 100
    c = 1000

    result = lib.suma_int_asm(a, b, c)
    print(result)

