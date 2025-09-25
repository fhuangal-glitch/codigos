unsigned long long factorial_c(unsigned long long n){
    unsigned long long p = 1; 
    for (unsigned long long i = 1; i <= n; i++){
        p *= i; 
    }
    return p; 
}