import ctypes
import math

if __name__ == '__main__':

    lib = ctypes.CDLL('./lib_operaciones.so')
    
    lib.suma_int.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int]
    lib.suma_int.restype = ctypes.c_int

    lib.suma_int_asm.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int]
    lib.suma_int_asm.restype = ctypes.c_int
    
    lib.op_flotante.argtypes = [ctypes.c_float, ctypes.c_float, ctypes.c_float]
    lib.op_flotante.restype = ctypes.c_float

    lib.op_flotante_asm.argtypes = [ctypes.c_float, ctypes.c_float, ctypes.c_float]
    lib.op_flotante_asm.restype = ctypes.c_float

    lib.op_double.argtypes = [ctypes.c_double, ctypes.c_double]
    lib.op_double.restype = ctypes.c_double

    lib.op_double_asm.argtypes = [ctypes.c_double, ctypes.c_double]
    lib.op_double_asm.restype = ctypes.c_double

    
    a = 10
    b = 100
    c = 1000
    resultado = lib.suma_int(a,b,c)
    print("Resultado suma int en C", resultado)

    resultado_asm = lib.suma_int_asm(a,b,c)
    print("Resultado suma int en ASM", resultado_asm)

    a = 3.5
    b = 4.9
    c = 2.9
    resultado_float = lib.op_flotante(a,b,c)
    print("Resultado float en C", resultado_float)

    resultado_float_asm = lib.op_flotante_asm(a,b,c)
    print("Resultado float en ASM", resultado_float_asm)


    a = math.pi
    b = math.e

    resultado_double = lib.op_double(a,b)
    print("Resultado double en C", resultado_double)
    resultado_double_asm = lib.op_double_asm(a,b)
    print("Resultado double en ASM", resultado_double_asm)