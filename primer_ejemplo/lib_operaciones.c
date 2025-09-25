
extern int suma_int_asm(int a, int b, int c); 
extern float op_flotante_asm(float a, float b, float c); 
extern double op_double_asm(double a, double b); 


int suma_int(int a, int b, int c){
    return a+b+c; 
}

float op_flotante(float a, float b, float c){
    return a*b+c; 
}

double op_double(double a, double b){
    return a/b; 
}