    global sumar_unidad_asm
    section .text

; *arreglo -> rdi
; N -> rsi
sumar_unidad_asm: 

    xor rcx, rcx

loop: 
    movss xmm0, [rdi+4*rcx]
    mov r8, 1
    cvtsi2ss xmm1, r8
    addss xmm0, xmm1
    movss [rdi+4*rcx], xmm0
    inc rcx
    cmp rcx, rsi
    jl loop
    ret 