    global op_double_asm
    section .text

; a -> xmm0
; b -> xmm1
op_double_asm: 
    
    divsd xmm0, xmm1
    ret
