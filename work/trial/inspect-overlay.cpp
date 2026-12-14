#define main UpstreamOverlayTest
#include "test/overlay_test.cpp"
#undef main
#include <vector>
#include <map>
#include <tuple>
#include <imm.h>
#include "editor-0.5.0-beta/call-preview.h"

static bool suppressHostIme;

static LRESULT CALLBACK InspectionWindow(HWND window, UINT message, WPARAM key, LPARAM param)
{
    if (message == WM_DESTROY) {
        PostQuitMessage(0);
        return 0;
    }
    if (suppressHostIme && message == WM_IME_CHAR) return 0;
    return DefWindowProcW(window, message, key, param);
}

struct FrameCheck {
    uint64_t rgbHash = 14695981039346656037ULL;
    unsigned contrastingPixels = 0;
};

static int EquipmentLive(HfMod* mod, HfRef ref, const HfField* field, HfLiveValue* out)
{
    int applies = GetLive(mod, ref, field, out);
    if (!strcmp(field->component, "StratagemCode"))
        out->base.number = out->now.number = 1; // One simulated up arrow; the default 600 is not a code.
    if (ref == 0x708EA298C82093D0ull && !strcmp(field->component, "WeaponDataComponentData") &&
        field->offset == 356) { // AR-59 Suppressor: weapon.ergonomics
        out->base.number = 60;
        out->now.number = 72;
        out->mod = "skyeshade.vanilla-plus";
    }
    if (ref == 0x05E4E5C2DB6E44A2ull && !strcmp(field->component, "LoadoutEntryComponentData") &&
        field->offset >= 12 && field->offset <= 28) // P-2 Peacemaker: empty armory trait slots
        out->base.number = out->now.number = 0;
    if ((ref == 107 || ref == 136) && !strcmp(field->component, "StratagemDefinition") && field->offset == 80)
        out->base.number = out->now.number = ref == 107 ? 3 : 4294967295.0; // Simulate limited and unlimited uses.
    if (ref == 119 && !strcmp(field->component, "StratagemDefinition") && field->offset == 200)
        out->base.number = out->now.number = 0; // MD-6: its own cooldown pool
    return applies;
}

// Keep applied values in the interactive preview only. The SDK mock otherwise
// returns its original sample on every read, even after a successful F9.
using PreviewKey = std::tuple<HfRef, std::string, uint16_t>;
static std::map<PreviewKey, HfValue> previewValues;

static int PreviewSet(HfMod* mod, HfRef ref, const HfField* field, const HfValue* value, uint32_t flags)
{
    int result = SetLive(mod, ref, field, value, flags);
    if (!result) return result;
    PreviewKey key{ref, field->component, field->offset};
    if (value) previewValues[key] = *value;
    else previewValues.erase(key);
    return result;
}

static int PreviewGet(HfMod* mod, HfRef ref, const HfField* field, HfLiveValue* out)
{
    int result = EquipmentLive(mod, ref, field, out);
    auto saved = previewValues.find({ref, field->component, field->offset});
    if (saved != previewValues.end()) out->now = saved->second;
    return result;
}

static int EquipmentStat(HfMod* mod, const HfStat* stat, HfLiveValue* out)
{
    int applies = GetStat(mod, stat, out);
    if (stat->resource == 0x70564BCA8BDD43D1ull && stat->record == 51 && stat->offset == 162128)
        out->base.number = out->now.number = 337; // P-2 Peacemaker: its original projectile
    return applies;
}

static bool ControlKey(HWND window, int key)
{
    BYTE keyboard[256];
    if (!GetKeyboardState(keyboard)) return false;
    const BYTE previous = keyboard[VK_CONTROL];
    keyboard[VK_CONTROL] |= 0x80;
    if (!SetKeyboardState(keyboard)) return false;
    Key(window, key);
    keyboard[VK_CONTROL] = previous;
    if (!SetKeyboardState(keyboard)) return false;
    SendMessageW(window, WM_KEYUP, VK_CONTROL, 0xC0000000);
    return true;
}

static bool EquipmentInput(HWND window, unsigned frame)
{
    switch (frame) {
    case 20: case 56: case 76: case 80: case 84: case 96:
    case 116: case 119: case 122: case 125: case 128:
    case 136: case 138: case 140: case 142: case 144: case 146: case 156: case 176: case 196: case 216:
    case 318: case 321:
    case 336: case 338: case 340: case 342: case 344: case 346: case 396:
    case 476: case 496: case 516: case 536:
    case 578: case 596: case 658: case 676: case 696: case 716: case 736: case 756:
    case 776: case 796: case 816: case 836:
        Key(window, VK_F6);
        break;
    case 25: Type(window, "AR-59"); break;
    case 149: Type(window, "Orbital Railcannon Strike"); break;
    case 162: case 480: Type(window, "A/MG-43"); break;
    case 500: Type(window, "Eagle Strafing Run"); break;
    case 520: Type(window, "FX-12"); break;
    case 540: Type(window, "MD-6"); break;
    case 582: Type(window, "GR-8"); break;
    case 600: Type(window, "B-1 Supply Pack"); break;
    case 662: Type(window, "LIFT-182"); break;
    case 680: Type(window, "FAF-14"); break;
    case 700: Type(window, "EXO-45"); break;
    case 720: Type(window, "TD-110"); break;
    case 740: Type(window, "GATER Oil Rig"); break;
    case 760: Type(window, "Resupply"); break;
    case 780: Type(window, "Armed Resupply Pods"); break;
    case 800: Type(window, "Helldiver"); break;
    case 820: Type(window, "Adreno-Defibrillator"); break;
    case 840: Type(window, "G-10 Incendiary"); break;
    case 182: Type(window, "M-105"); break;
    case 202: case 401: Type(window, "P-34"); break;
    case 222: case 350: Type(window, "P-2 Peacemaker"); break;
    case 378:
        for (const wchar_t* p = L"\u4ef2\u88c1\u8005"; *p; ++p) SendMessageW(window, WM_CHAR, *p, 0);
        break;
    case 638:
        for (const wchar_t* p = L"\u8865\u7ed9\u80cc\u5305"; *p; ++p) SendMessageW(window, WM_CHAR, *p, 0);
        break;
    case 421: Type(window, "GP-20"); break;
    case 444: Type(window, "Orbital Gas Strike"); break;
    case 438: case 576: case 656: Key(window, VK_ESCAPE); break;
    case 39: case 67: case 103: case 151: case 167: case 187: case 207: case 227: case 260: case 280:
    case 352: case 366: case 385: case 403: case 419: case 441: case 458:
    case 482: case 502: case 522: case 542: case 566:
    case 584: case 602: case 621: case 664: case 682: case 702: case 722: case 742: case 762:
    case 782: case 802: case 822: case 842:
        Key(window, VK_RETURN); break;
    case 43: case 69: case 153: case 169: case 209: case 229: case 354: case 405:
    case 189: case 484: case 504: case 524: case 544: case 586: case 604: case 666: case 684:
    case 704: case 724: case 744: case 764: case 784: case 804: case 824: case 844:
        Key(window, VK_RIGHT); break;
    case 47: case 71: case 154: case 171: case 211: case 231: case 356: case 360: case 407:
    case 191: case 486: case 506: case 526: case 546: case 588: case 606: case 668: case 686:
    case 706: case 726: case 746: case 766: case 786: case 806: case 826: case 846:
        return ControlKey(window, frame == 356 ? VK_UP : VK_DOWN);
    case 59: case 148: case 159: case 179: case 199: case 219: case 348: case 399:
    case 478: case 498: case 518: case 538: case 580: case 598: case 660: case 678:
    case 698: case 718: case 738: case 758: case 778: case 798: case 818: case 838:
        Key(window, VK_DELETE); break;
    case 233: case 235: case 237: case 239: case 241: case 243: case 285: case 301: case 303:
    case 488: case 490: case 492: case 494: case 618: case 670: case 672:
        Key(window, VK_NEXT); break;
    case 358: Key(window, VK_PRIOR); break;
    case 245: case 247: case 278: case 362: case 409: case 411: case 413: case 415: case 417:
    case 556: case 558: case 560: case 562:
        Key(window, VK_DOWN); break;
    case 62: {
        wchar_t query[128];
        DWORD length = GetEnvironmentVariableW(L"HF_INSPECTION_SECONDARY_QUERY", query, sizeof query / sizeof *query);
        if (!length || length >= sizeof query / sizeof *query) return false;
        for (DWORD i = 0; i < length; ++i) SendMessageW(window, WM_CHAR, query[i], 0);
        break;
    }
    }
    return true;
}

static bool CatalogueSearchInput(HWND window, unsigned frame, unsigned pageCount, bool spawning, bool effects, bool ime)
{
    const wchar_t* const entityQueries[] = {
        L"\u963f\u5c14\u6cd5\u6307\u6325\u5b98", // Alpha Commander
        L"\u6218\u4e89\u7eb5\u6b65\u8005 \u7a81\u51fb\u7eb5\u6b65\u8005", // War Strider's entity page
        L"\u65b0\u6708\u76d1\u89c6\u8005 illuminate", // Crescent Overseer's entity page
        L"\u5f02\u754c\u5c16\u5854\u6838\u5fc3", // Exospire Core
        L"\u751f\u547d\u5305\u67b6", // Health Pack Rack
    };
    const wchar_t* const spawningQueries[] = {
        L"D3 \u666e\u901a",
        L"\u5f3a\u5316\u4fa6\u5bdf\u7eb5\u6b65\u8005 \u672a\u547d\u540d\u5b9e\u4f53",
        L"\u673a\u5668\u4eba \u7cfb\u5217 1 \u7b2c 0 \u884c",
        L"\u5730\u72f1\u706b\u70b8\u5f39 templates",
    };
    const wchar_t* const effectQueries[] = {
        L"\u9178\u6db2\u98de\u6e85",
        L"B-100 \u4fbf\u643a\u5f0f\u5730\u72f1\u706b\u70b8\u5f39 \u884c\u4e3a",
        L"\u6295\u5c04\u7269 106",
        L"\u4f24\u5bb3\u7c7b\u578b 107",
        L"\u554a\u5582", // IME-only sample absent from the catalogue.
    };
    const wchar_t* const* search = spawning ? spawningQueries : effects ? effectQueries : entityQueries;
    const unsigned pageFrames = spawning ? 50 : 20;
    if (frame < 20 || frame >= 20 + pageFrames * pageCount) return true;
    const unsigned step = frame - 20;
    const unsigned page = step / pageFrames;
    const unsigned input = step % pageFrames;
    const bool glyphSample = ime && page + 1 == pageCount;
    if (spawning && page == 2 && input >= 13 && input <= 37 && (input - 13) % 3 == 0)
        Key(window, VK_DOWN);
    switch (input) {
    case 0:
        Key(window, VK_F6);
        break;
    case 2: Key(window, VK_DELETE); break;
    case 4:
        if (ime)
        {
            HIMC context = ImmGetContext(window);
            if (!context) return false;
            ImmReleaseContext(window, context);
            SendMessageW(window, WM_IME_STARTCOMPOSITION, 0, 0);
            Key(window, VK_ESCAPE);
        }
        for (const wchar_t* p = search[page]; *p; ++p)
            SendMessageW(window, ime && *p >= 128 ? WM_IME_CHAR : WM_CHAR, *p, 0);
        if (ime) SendMessageW(window, WM_IME_ENDCOMPOSITION, 0, 0);
        break;
    case 7: if (!glyphSample) Key(window, VK_RETURN); break;
    case 9: if (!glyphSample) Key(window, VK_RIGHT); break;
    case 11: return glyphSample || ControlKey(window, VK_DOWN);
    }
    return true;
}

static bool SaveFrame(const char* path, ID3D11Device* device, ID3D11DeviceContext* context,
                      ID3D11Texture2D* target, FrameCheck* check = nullptr)
{
    D3D11_TEXTURE2D_DESC image;
    target->GetDesc(&image);
    image.Usage = D3D11_USAGE_STAGING;
    image.BindFlags = 0;
    image.CPUAccessFlags = D3D11_CPU_ACCESS_READ;
    image.MiscFlags = 0;
    ID3D11Texture2D* staging = nullptr;
    if (FAILED(device->CreateTexture2D(&image, nullptr, &staging))) return false;
    context->CopyResource(staging, target);
    D3D11_MAPPED_SUBRESOURCE mapped;
    if (FAILED(context->Map(staging, 0, D3D11_MAP_READ, 0, &mapped))) {
        staging->Release();
        return false;
    }
    const DWORD rowBytes = image.Width * 4;
    const DWORD imageBytes = rowBytes * image.Height;
    BITMAPINFOHEADER info = {sizeof info, (LONG)image.Width, -(LONG)image.Height, 1, 32, BI_RGB};
    BITMAPFILEHEADER file = {0x4D42, (DWORD)(sizeof file + sizeof info + imageBytes), 0, 0,
                            (DWORD)(sizeof file + sizeof info)};
    FILE* output = fopen(path, "wb");
    bool ok = output != nullptr;
    if (output) {
        const auto* first = static_cast<const unsigned char*>(mapped.pData);
        ok = fwrite(&file, sizeof file, 1, output) == 1 && fwrite(&info, sizeof info, 1, output) == 1;
        std::vector<unsigned char> row(rowBytes);
        for (UINT y = 0; ok && y < image.Height; ++y) {
            const auto* source = static_cast<const unsigned char*>(mapped.pData) + y * mapped.RowPitch;
            for (UINT x = 0; x < rowBytes; x += 4) {
                row[x] = source[x + 2];
                row[x + 1] = source[x + 1];
                row[x + 2] = source[x];
                row[x + 3] = 255;
                if (check) {
                    const unsigned rgb = (unsigned)source[x] << 16 | (unsigned)source[x + 1] << 8 | source[x + 2];
                    check->rgbHash = (check->rgbHash ^ rgb) * 1099511628211ULL;
                    if (memcmp(source + x, first, 3) != 0) ++check->contrastingPixels;
                }
            }
            ok = fwrite(row.data(), 1, rowBytes, output) == rowBytes;
        }
        ok = fclose(output) == 0 && ok;
    }
    context->Unmap(staging, 0);
    staging->Release();
    return ok;
}

int main(int argc, char** argv)
{
    const bool calls = argc == 5 && strcmp(argv[4], "--call-preview") == 0;
    const bool equipment = argc == 5 && strcmp(argv[4], "--equipment") == 0;
    const bool entityNames = argc == 5 && strcmp(argv[4], "--entity-names") == 0;
    const bool factionNames = entityNames || (argc == 5 && strcmp(argv[4], "--faction-names") == 0);
    const bool spawning = argc == 5 && strcmp(argv[4], "--spawning") == 0;
    const bool ime = argc == 5 && strcmp(argv[4], "--effects-ime") == 0;
    const bool effects = ime || (argc == 5 && strcmp(argv[4], "--effects") == 0);
    const bool catalogueSearch = factionNames || spawning || effects;
    const bool sweep = equipment || catalogueSearch || (argc == 5 && strcmp(argv[4], "--sweep") == 0);
    if ((argc != 4 && !sweep && !calls) || strlen(argv[2]) >= sizeof g_folder ||
        (sweep && strlen(argv[3]) >= sizeof g_logsFolder)) {
        fputs("Usage: inspect-overlay.exe <editor.dll> <test catalogue folder> <initial.bmp> [--call-preview]\n"
              "       inspect-overlay.exe <editor.dll> <isolated catalogue folder> <output directory> --sweep|--equipment|--faction-names|--entity-names|--spawning|--effects\n", stderr);
        return 2;
    }
    setvbuf(stdout, nullptr, _IONBF, 0);
    SetProcessDPIAware();
    if (MH_Initialize() != MH_OK) {
        fputs("Could not initialize the test hook provider.\n", stderr);
        return 1;
    }
    snprintf(g_folder, sizeof g_folder, "%s", argv[2]);
    g_api.version = HF_MOD_SDK_VERSION;
    g_api.size = sizeof g_api;
    g_api.log = Log;
    g_api.build_id = Build;
    g_api.on = On;
    g_api.hook = Hook;
    g_api.mod_folder = ModFolder;
    g_api.set_live = calls ? PreviewSet : SetLive;
    g_api.get_live = calls ? PreviewGet : equipment ? EquipmentLive : GetLive;
    g_api.record = Record;
    g_api.get_stat = equipment ? EquipmentStat : GetStat;
    g_api.session = Session;
    g_api.content = Content;
    if (sweep) {
        g_api.mods = Mods;
        g_modsView = !equipment;
        snprintf(g_logsFolder, sizeof g_logsFolder, "%s", argv[3]);
        g_api.logs_folder = LogsFolder;
    }
    g_mod.api = &g_api;

    const HINSTANCE instance = GetModuleHandleW(nullptr);
    WNDCLASSEXW type = {sizeof type, 0, InspectionWindow, 0, 0, instance, nullptr, LoadCursor(nullptr, IDC_ARROW),
        nullptr, nullptr, L"HellForgeEditorInspection", nullptr};
    if (!RegisterClassExW(&type)) return 1;
    constexpr DWORD style = WS_OVERLAPPED | WS_CAPTION | WS_SYSMENU | WS_MINIMIZEBOX;
    RECT work = {0, 0, 1600, 900};
    SystemParametersInfoW(SPI_GETWORKAREA, 0, &work, 0);
    const LONG availableWidth = work.right - work.left - 70;
    const LONG availableHeight = work.bottom - work.top - 85;
    const UINT width = sweep ? 1600 : availableWidth < 640 ? 640 : availableWidth < 1600 ? (UINT)availableWidth : 1600;
    const UINT height = sweep ? 900 : availableHeight < 480 ? 480 : availableHeight < 900 ? (UINT)availableHeight : 900;
    RECT rect = {0, 0, (LONG)width, (LONG)height};
    AdjustWindowRect(&rect, style, FALSE);
    HWND window = CreateWindowExW(sweep ? WS_EX_NOACTIVATE : 0, type.lpszClassName,
        L"HellForge Editor - Inspection (F8 / Alt+F4)", style, work.left + 20, work.top + 16,
        rect.right - rect.left, rect.bottom - rect.top, nullptr, nullptr, instance, nullptr);
    if (!window) {
        fprintf(stderr, "Could not create the inspection window (Win32 %lu).\n", GetLastError());
        return 1;
    }

    if (ime)
    {
        suppressHostIme = true;
        ImmAssociateContext(window, NULL);
    }
    ID3D11Device* device = nullptr;
    ID3D11DeviceContext* context = nullptr;
    IDXGIFactory2* factory = nullptr;
    IDXGISwapChain1* chain = nullptr;
    DXGI_SWAP_CHAIN_DESC1 display = {};
    display.Width = width;
    display.Height = height;
    display.Format = DXGI_FORMAT_R8G8B8A8_UNORM;
    display.SampleDesc.Count = 1;
    display.BufferUsage = DXGI_USAGE_RENDER_TARGET_OUTPUT;
    display.BufferCount = 1;
    display.SwapEffect = DXGI_SWAP_EFFECT_SEQUENTIAL;
    const HRESULT gpu = D3D11CreateDevice(nullptr, D3D_DRIVER_TYPE_HARDWARE, nullptr, 0, nullptr, 0,
                                          D3D11_SDK_VERSION, &device, nullptr, &context);
    if (FAILED(gpu) || FAILED(CreateDXGIFactory1(IID_PPV_ARGS(&factory))) ||
        FAILED(factory->CreateSwapChainForHwnd(device, window, &display, nullptr, nullptr, &chain))) {
        fprintf(stderr, "Could not start the Direct3D 11 inspection renderer (device 0x%08lx).\n", (unsigned long)gpu);
        return 1;
    }
    factory->MakeWindowAssociation(window, DXGI_MWA_NO_ALT_ENTER);
    HMODULE editor = LoadLibraryA(argv[1]);
    using Init = int (*)(const HfApi*, HfMod*);
    Init init = editor ? (Init)(void*)GetProcAddress(editor, "hellforge_mod_init") : nullptr;
    if (!init || init(&g_api, &g_mod) || !g_ready) {
        fputs("Could not initialize the Editor DLL.\n", stderr);
        return 1;
    }
    if (calls && !call_preview::bind(editor)) { fputs("Unexpected call preview DLL.\n", stderr); return 1; }
    g_ready(&g_mod, HF_EVENT_ENTITIES_READY, nullptr);
    if (!sweep) {
        ShowWindow(window, SW_SHOW);
        UpdateWindow(window);
    }

    ID3D11Texture2D* target = nullptr;
    ID3D11RenderTargetView* view = nullptr;
    if (FAILED(chain->GetBuffer(0, IID_PPV_ARGS(&target))) ||
        FAILED(device->CreateRenderTargetView(target, nullptr, &view))) return 1;
    const float clear[4] = {0.032f, 0.037f, 0.05f, 1.0f};
    const char* const tabs[] = {"01-browse", "02-search", "03-changes", "04-mods", "05-presets", "06-logs", "07-settings"};
    const char* const entities[] = {"01-terminid", "02-automaton", "03-illuminate", "04-structure", "05-other-entity"};
    const char* const spawningPages[] = {"01-difficulty", "02-roster", "03-composition", "04-demolition"};
    const char* const effectPages[] = {"01-status", "02-explosion", "03-projectile", "04-damage-type", "05-search-glyphs"};
    const char* const samples[] = {"01-search", "02-primary", "03-secondary", "04-mods", "05-presets", "06-changes",
                                   "07-offensive", "08-defensive", "09-support", "10-projectile-explosion",
                                   "11-armory", "12-armor-penetration-picker", "13-melee", "14-underbarrel",
                                   "15-armory-change", "16-projectile-picker", "17-donor-projectile", "18-explosion-warning",
                                   "19-explosion-warnings", "20-borrowed-explosion", "21-sentry-fields",
                                   "22-eagle-fields", "23-shield-fields", "24-minefield-fields", "25-stratagem-pool-picker",
                                   "26-recoilless-fields", "27-supply-pack", "28-hellpod-picker", "29-hellpod-chinese-filter",
                                   "30-warp-pack", "31-spear-fields", "32-patriot-fields", "33-maelstrom-fields",
                                   "34-gater-fields", "35-resupply-fields", "36-booster-fields", "37-helldiver-fields",
                                   "38-armor-perk-detail", "39-throwable-fields"};
    const char* const* pages = equipment ? samples : spawning ? spawningPages : effects ? effectPages :
        factionNames ? entities : tabs;
    const unsigned pageCount = equipment ? sizeof samples / sizeof *samples :
        spawning ? sizeof spawningPages / sizeof *spawningPages :
        effects ? sizeof effectPages / sizeof *effectPages - (ime ? 0 : 1) :
        entityNames ? sizeof entities / sizeof *entities : factionNames ? 3 : sizeof tabs / sizeof *tabs;
    std::vector<uint64_t> pageHashes(pageCount);
    unsigned captured = 0;
    unsigned frame = 0;
    MSG message;
    while (IsWindow(window)) {
        while (PeekMessageW(&message, nullptr, 0, 0, PM_REMOVE)) {
            if (calls && message.hwnd == window && call_preview::consume(message)) continue;
            TranslateMessage(&message);
            DispatchMessageW(&message);
        }
        if (!IsWindow(window)) break;
        if (!sweep && IsIconic(window)) { Sleep(80); continue; }
        if (frame == 8) Key(window, VK_F8);
        if (calls) {
            switch (frame) {
            case 20: Key(window, VK_F6); break;
            case 24: Type(window, "Eagle 500kg Bomb"); break;
            case 27: Key(window, VK_RETURN); break;
            case 29: Key(window, VK_RIGHT); break;
            case 31: ControlKey(window, VK_DOWN); break;
            }
        }
        if ((equipment && !EquipmentInput(window, frame)) ||
            (catalogueSearch && !CatalogueSearchInput(window, frame, pageCount, spawning, effects, ime))) {
            fputs("Could not send the scripted search or Ctrl+Down to the inspection window.\n", stderr);
            return 1;
        }
        context->OMSetRenderTargets(1, &view, nullptr);
        context->ClearRenderTargetView(view, clear);
        const HRESULT shown = chain->Present(1, 0);
        if (FAILED(shown)) {
            fprintf(stderr, "Present failed (0x%08lx).\n", (unsigned long)shown);
            return 1;
        }
        const unsigned extraFrames = equipment ? 20 * ((captured >= 10) + (captured >= 15) + (captured >= 17)) : 0;
        const unsigned captureFrame = spawning ? 65 + captured * 50 :
            35 + captured * (equipment || catalogueSearch ? 20 : 8) + extraFrames;
        if (sweep && frame == captureFrame) {
            char path[MAX_PATH];
            const int length = snprintf(path, sizeof path, "%s\\%s.bmp", argv[3], pages[captured]);
            FrameCheck check;
            if (length < 0 || length >= (int)sizeof path || !g_drawing ||
                !SaveFrame(path, device, context, target, &check) || check.contrastingPixels < 1024) {
                fprintf(stderr, "Screenshot sweep failed for %s: missing or blank frame.\n", pages[captured]);
                break;
            }
            bool repeated = false;
            for (unsigned page = 0; page < captured; ++page)
                if (pageHashes[page] == check.rgbHash) repeated = true;
            if (repeated) {
                fprintf(stderr, "Screenshot sweep failed for %s: repeated frame.\n", pages[captured]);
                break;
            }
            printf("Captured %s: %u x %u, %u non-background pixels.\n", pages[captured], width, height,
                   check.contrastingPixels);
            pageHashes[captured++] = check.rgbHash;
            if (captured == pageCount) break;
            if (!equipment && !catalogueSearch) Key(window, VK_F6);
        } else if (!sweep && frame == 35) {
            if (g_drawing && SaveFrame(argv[3], device, context, target))
                printf("Inspection ready: %u x %u, screenshot saved.\n", width, height);
            else
                fputs("Inspection window opened, but the Editor screenshot is unavailable.\n", stderr);
        }
        ++frame;
        Sleep(shown == DXGI_STATUS_OCCLUDED ? 80 : 8);
    }
    view->Release();
    target->Release();
    chain->Release();
    factory->Release();
    context->Release();
    device->Release();
    if (sweep) {
        if (captured != pageCount) {
            fprintf(stderr, "Screenshot sweep incomplete: saved %u of %u pages.\n", captured, pageCount);
            return 1;
        }
        printf("Screenshot sweep passed: %u distinct rendered pages.\n", captured);
    }
    return 0;
}
