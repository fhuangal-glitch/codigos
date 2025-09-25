    global op_flotante_asm
    section .text

; a -> xmm0
; b -> xmm1
; c -> xmm2
op_flotante_asm:
    
    mulss xmm0, xmm1    ; a*b
    addss xmm0, xmm2    ; a*b+c
    ret
    