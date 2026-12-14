# 806685d8 DrawRowItem. Both sites have the row in RSI and TextOpts at
# rbp+0xd0. Reuse the caller's shadow space and nonvolatile coordinates.
.intel_syntax noprefix
.text
start:
    jmp default_column
    .org 8
    jmp current_column
    .org 16
    jmp spacing
    .org 24
    jmp box
    .org 32
    jmp click
    .org 40
    jmp label
spacing:
    # Keep the original spaces through six directions. XMM6 is the packed
    # base-5 value, unchanged while ESI is consumed digit by digit.
    cvttsd2si eax, xmm6
    cmp eax, 15625
    jae append_arrow
    movzx eax, byte ptr [rbp-0x60]
    test al, 1
    jmp check_empty

.macro draw name, string, resume
\name:
    cmp byte ptr [rsi+0x2a4], 1
    jne 2f
    .if \string == 0x50
    mov dword ptr [rbp+0xe4], 0x43200000 # 160
    .else
    mov dword ptr [rbp+0xe4], 0x430c0000 # 140
    addss xmm10, [rip+extra]
    movaps xmm2, xmm10
    .endif
1:
    movss xmm2, [rbp+0xd0]
    xor r9d, r9d
    mov byte ptr [rsp+0x20], 1
    call measure
    lea rax, [rbp+0xd0]
    mov [rsp+0x20], rax
    mov rcx, [rip+canvas]
    lea rdx, [rbp+\string]
    .if \string == 0x50
    movss xmm2, [rip+default_right]
    addss xmm2, xmm6
    .else
    movaps xmm2, xmm10
    .endif
    movaps xmm3, xmm7
    ucomiss xmm0, [rax+0x14]
    jbe 2f
    movss xmm0, [rax]
    ucomiss xmm0, [rip+minimum]
    jbe 2f
    subss xmm0, [rip+step]
    movss [rax], xmm0
    jmp 1b
2:
    call text
    jmp \resume
.endm
draw default_column, 0x50, after_default
draw current_column, 0x70, after_current
minimum: .float 8
step: .float 1
.set measure, start+0x12c4b0-0x1f8000
.set text, start+0x12cbe0-0x1f8000
.set canvas, start+0x1a6460-0x1f8000
.set after_default, start+0x122f08-0x1f8000
.set after_current, start+0x1235e7-0x1f8000
.set append_arrow, start+0xcdb90-0x1f8000
.set check_empty, start+0xcdbdc-0x1f8000
.set default_right, start+0x1aafc4-0x1f8000

# Allow 36 extra units only on call rows. The edit buffer remains at its
# original position so that its cursor and selection stay together.
box:
    movss xmm12, [rip+width]
    cmp byte ptr [rsi+0x2a4], 1
    jne 1f
    addss xmm12, [rip+extra]
1:  jmp after_box
click:
    addss xmm0, [rip+width]
    mov rax, [rdi+8]
    mov rax, [rax]
    mov rcx, [rax+rsi+8]
    test rcx, rcx
    jz 1f
    cmp byte ptr [rcx+0x2a4], 1
    jne 1f
    addss xmm0, [rip+extra]
1:  jmp after_click
label:
    cmp byte ptr [rsi+0x2a4], 1
    jne 1f
    minss xmm0, [rip+wide]
    jmp after_label
1:  minss xmm0, [rip+normal]
    jmp after_label
wide: .float 160
extra: .float 36
.set width, start+0x1aafec-0x1f8000
.set normal, start+0x1aafbc-0x1f8000
.set after_box, start+0x1233e4-0x1f8000
.set after_click, start+0x122436-0x1f8000
.set after_label, start+0x122e06-0x1f8000
