extern void sumar_unidad_asm(float *arreglo, int N); 

void sumar_unidad(float *arreglo, int N)
{
    for (int i = 0; i < N; ++i)
    {
        arreglo[i] = arreglo[i] + 1; 
    }
}