global tribonacciASM
section .text

tribonacciASM:
    push rbp
    mov rbp, rsp

    mov ecx, edi        ; ecx = N

    ; Casos base
    cmp ecx, 0
    je caso0
    cmp ecx, 1
    je caso0            ; T(1) = 0
    cmp ecx, 2
    je caso1            ; T(2) = 1
    jmp bcalc_loop

caso0:
    xor eax, eax        ; return 0
    pop rbp
    ret

caso1:
    mov eax, 1          ; return 1
    pop rbp
    ret

bcalc_loop:
    ; Inicializar t0=0, t1=0, t2=1
    xor r8, r8          ; t0 = 0
    xor r9, r9          ; t1 = 0
    mov r10, 1          ; t2 = 1

    mov r11d, 3         ; i = 3

biterar:
    cmp r11d, ecx
    ja bfin_loop

    ; tn = t0 + t1 + t2
    mov rax, r8
    add rax, r9
    add rax, r10

    ; Desplazar
    mov r8, r9
    mov r9, r10
    mov r10, rax

    inc r11d
    jmp biterar

bfin_loop:
    mov rax, r10        ; return T(N)
    pop rbp
    ret