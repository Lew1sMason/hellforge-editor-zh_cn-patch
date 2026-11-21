import argparse
import csv
import json
import re
from collections import Counter
from difflib import unified_diff
from pathlib import Path


trial = Path(__file__).resolve().parent
build = trial.parent / 'build/editor-0.4.2'
arguments = argparse.ArgumentParser()
mode = arguments.add_mutually_exclusive_group()
mode.add_argument('--inspection', action='store_true')
mode.add_argument('--views', action='store_true')
options = arguments.parse_args()
variant = 'views' if options.views else 'inspection' if options.inspection else 'detail'
source = build / f'{variant}-source'
out = build / f'browse-{variant}'


def rows(name):
    data = (trial / name).read_bytes()
    if not data.startswith(b'\xef\xbb\xbf') or data.count(b'\r\n') != data.count(b'\n'):
        raise ValueError(f'{name} must use UTF-8 BOM and CRLF')
    return list(csv.DictReader(data.decode('utf-8-sig').splitlines(), strict=True))


def replace(text, old, new, expected=1):
    if text.count(old) != expected:
        raise ValueError(f'Expected {expected} occurrences of {old}')
    return text.replace(old, new)


def cpp(text):
    return 'u8' + json.dumps(text, ensure_ascii=True)


original = rows('browse-detail-source.csv')
draft = rows('browse-detail-draft.csv')
identity = lambda row: tuple(row[k] for k in ('id', 'kind', 'source', 'locator'))
kinds = Counter(row['kind'] for row in draft)
if (kinds != {'nav_group': 8, 'nav': 25, 'filter': 15, 'header': 6, 'field': 26, 'ui': 6}
        or list(map(identity, draft)) != list(map(identity, original))):
    raise ValueError('The browse details do not match the source inventory')
if any(not row['translation'].strip() or (row['source'] == row['translation'] and not row['note'].strip())
       for row in draft):
    raise ValueError('Each entry needs text; intentional English needs a note')
lookup = {row['id']: row for row in draft}
for key in ('fields_suffix', 'parts_suffix', 'edited_suffix'):
    if not re.fullmatch(r' [^\s\d][^\d]*', lookup[key]['translation']):
        raise ValueError(f'{key} must keep one leading space and no number')
if not lookup['search_box']['translation'].endswith('   Ctrl+F'):
    raise ValueError('The search prompt must preserve its shortcut')


browse_path = 'native/editor/app_browse.cpp'
browse = (source / browse_path).read_text(encoding='utf-8')
tables = '''
struct BrowseLabel { const char* source; const char* translated; };

template <size_t N>
static const char* BrowseText(const std::string& text, const BrowseLabel (&labels)[N])
{
    for (const BrowseLabel& label : labels)
        if (text == label.source) return label.translated;
    return text.c_str();
}
'''
for kind, name in (('nav_group', 'NAV_GROUPS'), ('nav', 'NAV_LABELS'),
                   ('filter', 'FILTER_LABELS'), ('header', 'FIELD_GROUPS')):
    entries = [f'    {{{cpp(row["source"])}, {cpp(row["translation"])}}},'
               for row in draft if row['kind'] == kind and row['translation'] != row['source']]
    tables += f'\nstatic const BrowseLabel {name}[] = {{\n' + '\n'.join(entries) + '\n};\n'

tables += '''
struct BrowseField { BrowseLabel label; const char* key; };
static const BrowseField PROJECTILE_FIELDS[] = {
'''
tables += '\n'.join(f'    {{{{{cpp(row["source"])}, {cpp(row["translation"])}}}, {cpp(row["locator"])}}},'
                    for row in draft if row['kind'] == 'field')
tables += '''
};

static std::string BrowseRowText(const Item& item, float max)
{
    const Row& row = *item.row;
    if (row.category == "weapons" && row.target == "AR-59 Suppressor")
        for (const BrowseField& field : PROJECTILE_FIELDS)
            if (row.key == field.key && row.label == field.label.source)
                return item.prefix.empty() ? field.label.translated
                    : std::string(BrowseText(item.prefix, FIELD_GROUPS)) + SEP + field.label.translated;
    return RowLabel(item, max);
}
'''
localized = replace(browse, '/* ---- BROWSE ---- */', '/* ---- BROWSE ---- */\n' + tables)
localized = replace(localized, 'g_cv.Text(item.label, 22,', 'g_cv.Text(BrowseText(item.label, NAV_LABELS), 22,')
localized = replace(localized, 'g_cv.Text(g_cats[i].label, 18,',
                    'g_cv.Text(BrowseText(g_cats[i].label, NAV_GROUPS), 18,')
localized = replace(localized, 'std::string label = shortLabels.count(g) ? shortLabels.at(g) : g;',
                    'std::string label = BrowseText(g, FILTER_LABELS);\n'
                    '    if (label == g && shortLabels.count(g)) label = shortLabels.at(g);')
localized = replace(localized, 'g_cv.Text(object->subtitle, tx,',
                    'g_cv.Text(BrowseText(object->subtitle, FILTER_LABELS), tx,')
localized = replace(localized, 'object->subtitle + "   "',
                    'std::string(BrowseText(object->subtitle, FILTER_LABELS)) + "   "')
localized = replace(localized, 'std::string upper = item.title;\n        for (char& c : upper)',
                    'std::string upper = BrowseText(item.title, FIELD_GROUPS);\n'
                    '        if (upper == item.title) for (char& c : upper)')
localized = replace(localized, 'g_cv.Text(item.title, x + indent',
                    'g_cv.Text(BrowseText(item.title, FIELD_GROUPS), x + indent')
localized = replace(localized, 'g_cv.Text(RowLabel(item, labelMax),',
                    'g_cv.Text(BrowseRowText(item, labelMax),')
for row in draft:
    if row['kind'] == 'ui':
        localized = replace(localized, json.dumps(row['source']), cpp(row['translation']),
                            expected=4 if row['id'] == 'fields_suffix' else 1)

canvas_path = 'native/editor/canvas.cpp'
canvas = (source / canvas_path).read_text(encoding='utf-8')
existing = rows('browse-draft.csv')
glyphs = sorted({ord(char) for row in draft + existing for char in row['translation'] if ord(char) >= 0x2E80})
if any(point > 0xFFFF for point in glyphs):
    raise ValueError('A glyph falls outside the atlas range')
pairs = [f'0x{point:04X}, 0x{point:04X}' for point in glyphs]
ranges = '        static const ImWchar chineseRanges[] = {\n'
ranges += ''.join('            ' + ', '.join(pairs[i:i + 6]) + ',\n' for i in range(0, len(pairs), 6))
ranges += '            0};'
range_match = re.search(r'        static const ImWchar chineseRanges\[\] = \{[^{}]+\};', canvas)
if not range_match:
    raise ValueError('The accepted trial font ranges were not found')
font = replace(canvas, range_match.group(), ranges)
font = replace(font,
               'face == TITLE ? (SIZES[i] == 12 || SIZES[i] == 15 || SIZES[i] == 22) : SIZES[i] == 13',
               'face == TITLE ? (SIZES[i] <= 15 || SIZES[i] == 22) : SIZES[i] <= 15')

patch_name = 'browse-views-detail.patch' if options.views else f'browse-{variant}.patch'
with (trial / patch_name).open('w', encoding='ascii', newline='\n') as patch:
    for path, before, after in ((browse_path, browse, localized), (canvas_path, canvas, font)):
        patch.write(f'diff --git a/{path} b/{path}\n')
        patch.writelines(unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True),
                                      f'a/{path}', f'b/{path}', n=1))

out.mkdir(exist_ok=True)
layouts = {'nav_group': [(13, False, 180)], 'nav': [(15, True, 144)],
           'filter': [(12, False, 120), (12, True, 120), (13, True, 140)],
           'header': [(13, False, 220), (15, True, 220)], 'field': [(15, True, 230)],
           'ui': [(13, True, 260)]}
with (out / 'browse-trial-check-data.h').open('w', encoding='ascii', newline='\n') as data:
    data.write((build / 'browse-trial-check-data.h').read_text(encoding='ascii'))
    for row in draft:
        for size, body, limit in layouts[row['kind']]:
            text = row['translation']
            if row['id'].endswith('_suffix'):
                text = '9999' + text
            data.write(f'{{"{row["id"]}", {cpp(text)}, {size}, {str(body).lower()}, {limit}}},\n')
            if row['id'].endswith('_suffix'):
                data.write(f'{{"{row["id"]}", {cpp(text)}, 12, true, {limit}}},\n')
