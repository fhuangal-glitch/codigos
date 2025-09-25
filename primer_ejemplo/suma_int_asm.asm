    global suma_int_asm
    section .text 
; a -> RDI
; b -> RSI
; c -> RDX
suma_int_asm: 
    
    add edi, esi
    add edi, edx
    mov eax, edi
    ret

