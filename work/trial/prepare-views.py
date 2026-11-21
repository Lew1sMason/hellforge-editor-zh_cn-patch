import csv
import json
import re
from collections import Counter, defaultdict
from difflib import unified_diff
from pathlib import Path


trial = Path(__file__).resolve().parent
build = trial.parent / 'build/editor-0.4.2'
original = build / 'source/native/editor'
target = build / 'views-source/native/editor'
output = build / 'browse-views'


def rows(name):
    data = (trial / name).read_bytes()
    if not data.startswith(b'\xef\xbb\xbf') or data.count(b'\r\n') != data.count(b'\n'):
        raise ValueError(f'{name} must use UTF-8 BOM and CRLF')
    return list(csv.DictReader(data.decode('utf-8-sig').splitlines(), strict=True))


def literal(text):
    return 'u8' + json.dumps(text, ensure_ascii=True)


def source_literal(text):
    content = json.dumps(text, ensure_ascii=False)[1:-1]
    return '"' + ''.join(chr(byte) if byte < 128 else f'\\x{byte:02X}'
                         for byte in content.encode('utf-8')) + '"'


def replace(text, old, new, label):
    if text.count(old) != 1:
        raise ValueError(f'{label}: expected one occurrence of {old!r}')
    return text.replace(old, new)


inventory = rows('views-source.csv')
draft = rows('views-draft.csv')
identity = lambda row: tuple(row[key] for key in ('id', 'module', 'source', 'locator'))
counts = Counter(row['module'] for row in draft)
if (counts != {'SEARCH': 7, 'CHANGES': 29, 'MODS': 22, 'PRESETS': 31, 'LOGS': 12, 'SETTINGS': 11}
        or list(map(identity, draft)) != list(map(identity, inventory))
        or len({row['id'] for row in draft}) != len(draft)
        or any(not row['translation'].strip() for row in draft)):
    raise ValueError('The six-page translations do not match the source inventory')

translations = {row['id']: literal(row['translation']) for row in draft}
locations = defaultdict(lambda: defaultdict(list))
for row in draft:
    filename, _, lines = re.fullmatch(r'([\w.]+)::(\w+)@(L\d+(?:,L\d+)*)', row['locator']).groups()
    for line in lines.split(','):
        locations[filename][int(line[1:])].append(row)

fixed = {}
for filename, edits in locations.items():
    baseline = (original / filename).read_text(encoding='utf-8').splitlines(keepends=True)
    before = after = (target / filename).read_text(encoding='utf-8')
    for lineno, entries in edits.items():
        old = new = baseline[lineno - 1]
        ids = {row['id'] for row in entries}
        if 'mods_section_lua' in ids:
            # The English headings also identify the two groups inside the mod list.
            old = new = next(line for line in baseline if 'g_cv.Text(e.heading,' in line)
            new = replace(new, 'e.heading,', f'lua ? {translations["mods_section_lua"]} : '
                          f'{translations["mods_section_hellforge"]},', filename)
        else:
            for row in entries:
                key = row['id']
                new = replace(new, source_literal(row['source']), translations[key], key)
            if 'presets_import_toast_count' in ids:
                new = replace(new, ' + (count.staged == 1 ? "" : "s")', '', 'preset import plural')
            if 'presets_export_toast_count' in ids:
                new = replace(new, ' + (written == 1 ? "" : "s")', '', 'preset export plural')
            if any(key.startswith('presets_result_') for key in ids):
                new = new.replace('", "', r'u8"\uFF0C"')
        after = replace(after, old, new, f'{filename}:{lineno}')

    if filename == 'app_presets.cpp':
        # Keep the diagnostic sent to the host in its upstream format.
        log_result = ''.join(baseline[280:284]).replace('g_presetResult.text =', 'std::string diagnostic =', 1)
        log = next(line for line in baseline if '"editor: preset %s: %s"' in line)
        after = replace(after, log, log_result + log.replace('g_presetResult.text', 'diagnostic'), 'preset diagnostic')
    fixed[filename] = (before, after)

font_file = 'canvas.cpp'
font = (target / font_file).read_text(encoding='utf-8')
font_rows = rows('browse-draft.csv') + rows('browse-detail-draft.csv') + rows('catalog-equipment-draft.csv') + draft
glyphs = sorted({ord(char) for row in font_rows for char in row['translation'] if ord(char) >= 0x2E80})
if glyphs[-1] > 0xFFFF:
    raise ValueError('A glyph falls outside the atlas range')
pairs = [f'0x{point:04X}, 0x{point:04X}' for point in glyphs]
ranges = '        static const ImWchar chineseRanges[] = {\n'
ranges += ''.join('            ' + ', '.join(pairs[i:i + 6]) + ',\n' for i in range(0, len(pairs), 6))
ranges += '            0};'
old_ranges = re.search(r'        static const ImWchar chineseRanges\[\] = \{[^{}]+\};', font).group()
extended_font = replace(font, old_ranges, ranges, 'Chinese font ranges')
extended_font = replace(extended_font, 'face == TITLE ? (SIZES[i] <= 15 || SIZES[i] == 22) : SIZES[i] <= 15',
                        'face == TITLE ? (SIZES[i] <= 15 || SIZES[i] == 20 || SIZES[i] == 22) : SIZES[i] <= 15',
                        'Chinese headings at size 20')
fixed[font_file] = (font, extended_font)

with (trial / 'views.patch').open('w', encoding='ascii', newline='\n') as patch:
    for filename, (before, after) in sorted(fixed.items()):
        path = f'native/editor/{filename}'
        patch.write(f'diff --git a/{path} b/{path}\n')
        patch.writelines(unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True),
                                      f'a/{path}', f'b/{path}', n=1))

title_buttons = {'changes_revert_all': 176, 'changes_undo': 68, 'changes_reset': 68, 'presets_export': 130,
                 'presets_open_folder': 130, 'presets_refresh': 100, 'presets_import': 100,
                 'logs_open_file': 176, 'logs_show_in_folder': 176}
headings = {'changes_heading', 'presets_heading', 'logs_heading', 'settings_heading'}
with (output / 'browse-trial-check-data.h').open('a', encoding='ascii', newline='\n') as data:
    for row in draft:
        key = row['id']
        size, body, limit = 13, True, 0
        if key in title_buttons:
            size, body, limit = 15, False, title_buttons[key]
        elif key in headings:
            size, body = 20, False
        elif ('_col_' in key or '_state_' in key or '_badge_' in key or '_kind_' in key
              or key.startswith('logs_filter_') or key in {'logs_editor_source', 'settings_sounds_on', 'settings_sounds_off'}):
            size, body = 12, False
        elif key.startswith('mods_section_'):
            body = False
        elif key in {'search_placeholder', 'settings_interface_scale', 'settings_menu_sounds'}:
            size = 15
        elif key.startswith('mods_empty_') or key in {'settings_scale_limited', 'logs_line_count'}:
            size = 12
        if key == 'search_keyboard_hint':
            limit = 698
        elif key == 'mods_empty_lua_group':
            limit = 210
        data.write(f'{{"{key}", {translations[key]}, {size}, {str(body).lower()}, {limit}}},\n')
