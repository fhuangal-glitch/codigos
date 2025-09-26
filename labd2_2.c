#include <stdio.h>
#include <stdlib.h>
#include <sys/time.h>
#include <time.h>
// Prototipos
unsigned long long tribonacciC(unsigned int N);
extern unsigned long long tribonacciASM(unsigned int N);
// Función auxiliar para medir microsegundos
//static long diffMicros(struct timeval *t1, struct timeval *t2) {
//    return (t2->tv_sec - t1->tv_sec) * 1000000L + (t2->tv_usec - t1->tv_usec);
//}


unsigned long long tribonacciC(unsigned int N) {
    // Casos base
    if (N == 0) return 0;
    if (N == 1) return 0;
    if (N == 2) return 1;

    unsigned long long t0 = 0, t1 = 0, t2 = 1;
    unsigned long long tn = 0;

    for (unsigned int i = 3; i <= N; i++) {
        tn = t0 + t1 + t2;
        // Desplazamiento
        t0 = t1;
        t1 = t2;
        t2 = tn;
    }

    return tn;
}


int main(int argc, char *argv[]) {
    if (argc != 2) {
        fprintf(stderr, "Uso: %s N\n", argv[0]);
        return EXIT_FAILURE;
}
    unsigned int N = (unsigned int) atoi(argv[1]);
    struct timespec ti, tf;
    double elapsed_c, elapsed_asm;
    unsigned long long resC, resASM;
    //long tC, tASM;
// Llamada en C
    clock_gettime(CLOCK_REALTIME, &ti);
    resC = tribonacciC(N);
    clock_gettime(CLOCK_REALTIME, &tf);
    elapsed_c = (tf.tv_sec - ti.tv_sec) * 1e9 + (tf.tv_nsec - ti.tv_nsec);
    printf("Tribonacci N = %u\n", N);
    printf("Resultado C : %llu\n", resC);
    printf("el tiempo en nanosegundos que toma la función en C es %lf\n", elapsed_c);
// Llamada en ASM
    clock_gettime(CLOCK_REALTIME, &ti);
    resASM = tribonacciASM(N);
    clock_gettime(CLOCK_REALTIME, &tf);
    elapsed_asm = (tf.tv_sec - ti.tv_sec) * 1e9 + (tf.tv_nsec - ti.tv_nsec);
    printf("Resultado ASM : %llu\n", resASM);
    printf("el tiempo en nanosegundos que toma la función en ASM es %lf\n", elapsed_asm);
    return EXIT_SUCCESS;
}