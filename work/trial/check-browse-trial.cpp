#include <cfloat>
#include <cstdio>
#include <cstring>
#include <algorithm>
#include <iterator>
#include "canvas.h"
#include "imgui_internal.h"

struct TextCase {
    const char* id;
    const char* label;
    int size;
    bool body;
    float limit;
};

static const TextCase cases[] = {
#include "browse-trial-check-data.h"
};

int main(int argc, char** argv)
{
    if (argc != 2) return 2;
    ImGui::CreateContext();
    ui::SetFontFolder(argv[1]);
    bool passed = true;
    for (float scale : {0.9f, 1.0f, 1.5f}) {
        ui::BuildFonts(scale);
        ImFontAtlas* atlas = ImGui::GetIO().Fonts;
        if (!atlas->IsBuilt() || atlas->Fonts.Size != 16) return 1;
        ImFont* title = atlas->Fonts[14];
        float header = 62 + title->CalcTextSizeA(title->FontSize, FLT_MAX, 0, "HELLFORGE").x / scale + 8 + 24 + 8;
        for (const TextCase& item : cases) {
            constexpr int sizes[] = {12, 13, 15, 16, 19, 20, 22, 24};
            const auto* size = std::find(std::begin(sizes), std::end(sizes), item.size);
            if (size == std::end(sizes)) return 2;
            int sizeIndex = (int)(size - sizes);
            ImFont* font = atlas->Fonts[(item.body ? 0 : 8) + sizeIndex];
            for (const char* cursor = item.label; *cursor;) {
                unsigned codepoint = 0;
                cursor += ImTextCharFromUtf8(&codepoint, cursor, nullptr);
                if (codepoint == ' ') continue;
                const ImFontGlyph* glyph = font->FindGlyphNoFallback((ImWchar)codepoint);
                if (!glyph || !glyph->Visible) {
                    std::printf("%s at %.2f missing U+%04X\n", item.id, scale, codepoint);
                    passed = false;
                }
            }
            float width = font->CalcTextSizeA(font->FontSize, FLT_MAX, 0, item.label).x / scale;
            if (item.limit && width > item.limit) {
                std::printf("%s at %.2f width %.1f exceeds %.1f\n", item.id, scale, width, item.limit);
                passed = false;
            }
            if (!std::strcmp(item.id, "title_editor")) header += width;
            if (!std::strncmp(item.id, "tab_", 4)) header += width + 24;
        }
        std::printf("scale %.2f: header ends at %.1f / 1210, atlas %d x %d\n",
                    scale, header, atlas->TexWidth, atlas->TexHeight);
        passed = passed && header <= 1210;
    }
    ImGui::DestroyContext();
    return passed ? 0 : 1;
}
