#pragma once
#include <string>
#include <wincrypt.h>

// Preview only. This build exposes no SDK callback for the active text editor.
// Accept exactly the R3 module and use the same libc++ layout as that module.
namespace call_preview {
struct Edit {
    bool on;
    const unsigned char* row;
    std::string buffer;
    bool fresh;
};
static_assert(offsetof(Edit, buffer) == 16 && offsetof(Edit, fresh) == 40);
static Edit* edit;

static bool bind(HMODULE module) {
    char path[MAX_PATH];
    DWORD length = GetModuleFileNameA(module, path, MAX_PATH);
    if (!length || length >= MAX_PATH) return false;
    FILE* f = fopen(path, "rb");
    if (!f) return false;
    constexpr size_t dllSize = 2006528;
    std::vector<BYTE> data(dllSize + 1);
    size_t size = fread(data.data(), 1, data.size(), f);
    fclose(f);
    BYTE digest[32];
    DWORD bytes = sizeof digest;
    if (size != dllSize || !CryptHashCertificate2(L"SHA256",0,nullptr,data.data(),(DWORD)size,digest,&bytes))
        return false;
    const BYTE expected[] = {0xdc,0x5e,0x0f,0x95,0x79,0x50,0xcd,0xf0,0x02,0x92,0x4d,0xc8,0x18,0x56,0xce,0xa6,
                             0x1f,0x8e,0xc6,0x1b,0x38,0x85,0x10,0xe2,0x3b,0x8f,0x71,0x15,0xf6,0xad,0x0f,0x51};
    if (bytes != sizeof expected || memcmp(digest,expected,bytes)) return false;
    edit = reinterpret_cast<Edit*>(reinterpret_cast<BYTE*>(module) + 0x1ea568);
    return true;
}

static bool consume(const MSG& msg) {
    if (!edit || !edit->on || !edit->row || edit->row[0x2a4] != 1)
        return false;
    // No free-form numeric text in a call sequence. Keep control keys native.
    if (msg.message == WM_CHAR) return msg.wParam >= 32;
    if (msg.message != WM_KEYDOWN) return false;
    char direction;
    switch (msg.wParam) {
    case VK_UP: case 'U': direction='U'; break;
    case VK_RIGHT: case 'R': direction='R'; break;
    case VK_DOWN: case 'D': direction='D'; break;
    case VK_LEFT: case 'L': direction='L'; break;
    default: return false;
    }
    if (msg.lParam & (1L << 30)) return true;
    if (edit->fresh) {
        edit->buffer.clear();
        edit->fresh = false;
    }
    // The native parser accepts ASCII and UTF-8 arrows. Ten ASCII directions
    // fit in the inline buffer, so the host never reallocates DLL storage.
    if (edit->buffer.size() < 10) edit->buffer.push_back(direction);
    return true;
}
}
