#include <cstdio>
#include "canvas.h"

int main(int argc, char** argv)
{
    if (argc != 2) {
        std::fputs("Usage: font-probe-test <Editor font folder>\n", stderr);
        return 2;
    }

    ImGui::CreateContext();
    ui::SetFontFolder(argv[1]);
    bool passed = true;
    for (float scale : {1.0f, 1.5f}) {
        ui::BuildFonts(scale);
        ImFontAtlas* atlas = ImGui::GetIO().Fonts;
        int completeFaces = 0;
        int partialFaces = 0;
        constexpr ImWchar expected[] = {0x4E2D, 0x6587, 0x9A8C, 0x8BC1};
        for (ImFont* face : atlas->Fonts) {
            int visible = 0;
            for (ImWchar codepoint : expected) {
                const ImFontGlyph* glyph = face->FindGlyphNoFallback(codepoint);
                if (glyph && glyph->Visible && glyph->AdvanceX > 0) {
                    ++visible;
                }
            }
            completeFaces += visible == 4;
            partialFaces += visible > 0 && visible < 4;
        }
        std::printf("scale %.2f: %d of %d faces cover all four glyphs, atlas %d x %d\n",
                    scale, completeFaces, atlas->Fonts.Size, atlas->TexWidth, atlas->TexHeight);
        passed = passed && atlas->IsBuilt() && completeFaces == 1 && partialFaces == 0;
    }
    ImGui::DestroyContext();
    return passed ? 0 : 1;
}
