# HellForge Editor 806685d8 Win64, inside the focused field keyboard handler.
# Reuse its ImGui context, edit buffer, backspace, commit and cancel logic.
.intel_syntax noprefix
.text
start:
    mov r15, [rbp+32]
    mov r12, [rbp+40]
    mov rbx, [rax+8]
    cmp byte ptr [rbx+0x2a4], 1
    je directions
    jmp numeric
directions:
    mov rbx, rax
    lea rsi, [rip+keys]
next:
    movzx ecx, byte ptr [rsi]
    test ecx, ecx
    jz done
    add ecx, 512
    xor edx, edx
    call pressed
    add rsi, 2
    test al, al
    jz next
    # Same libc++ string layout as call-preview.h. Never grow beyond 10 bytes.
    lea rcx, [rbx+16]
    movzx eax, byte ptr [rcx]
    shr eax, 1
    lea rdx, [rcx+1]
    jnc short_buffer
    mov rax, [rcx+8]
    mov rdx, [rcx+16]
short_buffer:
    cmp byte ptr [rbx+40], 0
    je append
    xor eax, eax
    mov byte ptr [rbx+40], 0
append:
    cmp rax, 10
    jae done
    movzx r8d, byte ptr [rsi-1]
    mov word ptr [rdx+rax], r8w
    inc eax
    test byte ptr [rcx], 1
    jnz long_size
    add eax, eax
    mov [rcx], al
    jmp done
long_size:
    mov [rcx+8], rax
done:
    jmp backspace
# Suppress confirm-and-move only for call sequences, including held keys.
navigation:
    mov rax, [rip+active_edit]
    mov rax, [rax+8]
    cmp byte ptr [rax+0x2a4], 1
    je cancel
    mov ecx, 515
    jmp move_up
keys:
    .byte 1,76, 2,82, 3,85, 4,68, 37,68, 45,76, 51,82, 54,85, 0
.set numeric, start+0x119f3c-0x180b36
.set pressed, start+0x23510-0x180b36
.set backspace, start+0x11a04a-0x180b36
.set active_edit, start+0x1a6160-0x180b36
.set cancel, start+0x11a406-0x180b36
.set move_up, start+0x11a3b4-0x180b36
