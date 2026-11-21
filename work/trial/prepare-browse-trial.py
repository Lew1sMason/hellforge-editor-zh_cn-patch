import csv
import json
from difflib import unified_diff
from pathlib import Path


trial = Path(__file__).resolve().parent
build = trial.parent / 'build/editor-0.4.2'
source = build / 'trial-source'


def read_csv(name):
    with (trial / name).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, strict=True))


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f'Expected one source occurrence of {old}')
    return text.replace(old, new)


def cpp(text):
    return 'u8' + json.dumps(text, ensure_ascii=True)


def original_cpp(text):
    escaped = ''.join(char if char.isascii() else ''.join(f'\\x{byte:02X}' for byte in char.encode())
                      for char in text)
    return f'"{escaped}"'


draft = read_csv('browse-draft.csv')
original = read_csv('browse-source.csv')
identity = lambda row: (row['id'], row['source'], row['locator'])
if len(draft) != 21 or list(map(identity, draft)) != list(map(identity, original)):
    raise ValueError('Unexpected rows or locators in the browse trial table')
labels = {row['id']: row['translation'] for row in draft}
if any(not label or '用户注' in label for label in labels.values()):
    raise ValueError('The trial still contains empty or annotated labels')

tabs = [cpp(row['translation']) for row in draft if row['id'].startswith('tab_')]
glyphs = sorted({ord(char) for label in labels.values() for char in label if ord(char) >= 0x2E80})
if len(tabs) != 7 or any(codepoint > 0xFFFF for codepoint in glyphs):
    raise ValueError('Unexpected tab list or glyph outside the atlas range')
glyph_pairs = ', '.join(f'0x{codepoint:04X}, 0x{codepoint:04X}' for codepoint in glyphs)

browse_path = 'native/editor/app_browse.cpp'
browse = (source / browse_path).read_text(encoding='utf-8')
localized = replace_once(browse, '    std::string label = VIEW_LABELS[v];',
                         '    static const char* const labels[] = {' + ', '.join(tabs) + '};\n'
                         '    std::string label = labels[v];')
for row in draft:
    key = row['id']
    if key.startswith('tab_') or key == 'apply':
        continue
    localized = replace_once(localized, original_cpp(row['source']), cpp(row['translation']))
localized = replace_once(localized, '"APPLY  " + std::to_string(pending) : "APPLY"',
                         cpp(labels['apply'] + '  ') + ' + std::to_string(pending) : ' + cpp(labels['apply']))

canvas_path = 'native/editor/canvas.cpp'
canvas = (source / canvas_path).read_text(encoding='utf-8')
hook = '    MergeFont(g_symbolFile, g_baked.symbols, SIZES[i], s, config.RasterizerMultiply, SYMBOL_RANGES);'
merge = '''
    const bool trialFace = face == TITLE ? (SIZES[i] == 12 || SIZES[i] == 15 || SIZES[i] == 22) : SIZES[i] == 13;
    if (trialFace)
    {
        // ImGui copies non-owned bytes into its atlas, so the system font is read once per process.
        static const auto chinese = FileBytes(WindowsFont("msyh.ttc"));
        static const ImWchar chineseRanges[] = {GLYPH_RANGES, 0};
        if (!chinese.empty())
        {
            config.MergeMode = true;
            config.FontDataOwnedByAtlas = false;
            config.RasterizerMultiply = 1.0f;
            io.Fonts->AddFontFromMemoryTTF(const_cast<unsigned char*>(chinese.data()),
                (int)chinese.size(), SIZES[i] * s * 1.2f, &config, chineseRanges);
        }
    }'''.replace('GLYPH_RANGES', glyph_pairs)
font = replace_once(canvas, hook, hook + merge)

with (trial / 'browse-trial.patch').open('w', encoding='ascii', newline='\n') as patch:
    for path, before, after in ((browse_path, browse, localized), (canvas_path, canvas, font)):
        patch.write(f'diff --git a/{path} b/{path}\n')
        patch.writelines(unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True),
                                      f'a/{path}', f'b/{path}', n=1))


limits = {'reset_item': 132, 'expand_all': 142, 'collapse_all': 142, 'reset_defaults': 196,
          'discard': 110, 'apply': 150, 'pick_hint': 680, 'footer_hint': 700, 'group_footer_hint': 700}
with (build / 'browse-trial-check-data.h').open('w', encoding='ascii', newline='\n') as out:
    for key, text in labels.items():
        size = 22 if key == 'title_editor' else 12 if key.startswith('col_') else 13 if key.endswith('_hint') else 15
        body = 'true' if size == 13 else 'false'
        if key in {'apply', 'tab_changes'}:
            text += '  99999'
        out.write(f'{{"{key}", {cpp(text)}, {size}, {body}, {limits.get(key, 0)}}},\n')
