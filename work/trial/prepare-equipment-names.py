"""Apply the reviewed equipment display names to the isolated Editor source."""

import csv
import json
import re
from collections import defaultdict
from pathlib import Path


trial = Path(__file__).resolve().parent
build = trial.parent / 'build/editor-0.4.2'
editor = build / 'views-source/native/editor'


def read_csv(batch, name):
    data = (trial / f'{batch}-{name}.csv').read_bytes()
    if not data.startswith(b'\xef\xbb\xbf') or data.count(b'\r\n') != data.count(b'\n'):
        raise ValueError(f'{batch}-{name} must use UTF-8 BOM and CRLF')
    return list(csv.DictReader(data.decode('utf-8-sig').splitlines(), strict=True))


def cpp(text):
    return 'u8' + json.dumps(text, ensure_ascii=True)


metadata = ['id', 'category', 'source', 'locator']
draft = []
for batch in ('catalog-equipment-names', 'catalog-entity-names-factions',
              'catalog-entity-names-structures', 'catalog-entity-names-entities',
              'catalog-spawning-names', 'catalog-effects-names'):
    source = read_csv(batch, 'source')
    reviewed = read_csv(batch, 'draft')
    if len(source) != len(reviewed) or [list(row) for row in reviewed] != [metadata + ['translation', 'note']] * len(source):
        raise ValueError(f'{batch}: unexpected columns or row count')
    if source != [{key: row[key] for key in metadata} for row in reviewed]:
        raise ValueError(f'{batch}: draft does not match the source inventory')
    draft.extend(reviewed)
if len({row['id'] for row in draft}) != len(draft):
    raise ValueError('Duplicate catalogue object ID in name drafts')
for row in draft:
    name = row['translation']
    if name != name.strip() or not any('\u3400' <= char <= '\u9fff' for char in name):
        raise ValueError(f'Invalid equipment translation for {row["id"]}')

def table(variable, pairs):
    entries = '\n'.join(f'    {{{cpp(key)}, {cpp(name)}}},' for key, name in sorted(pairs.items()))
    return f'static const EquipmentName {variable}[] = {{\n{entries}\n}};\n'


translations_by_source = defaultdict(set)
for row in draft:
    translations_by_source[row['source']].add(row['translation'])
by_source = {source: next(iter(translations)) for source, translations in translations_by_source.items()
             if len(translations) == 1}
longest_first = sorted(by_source, key=len, reverse=True)
qualifiers = {' (vanilla)': '（原版）', ' (pod)': '（空降舱）', ' (impact)': '（撞击）',
              ' (shell impact)': '（炮弹撞击）', ' (payload impact)': '（载荷撞击）',
              ' (overcharge)': '（过充）', ' (vehicle crash)': '（载具撞毁）',
              ' · Left gun': ' · 左侧武器', ' · Right gun': ' · 右侧武器', ' · Gun': ' · 武器',
              ' Backpack': '背包'}
aliases = dict(by_source)
with (trial / 'catalog-labels-source.csv').open(encoding='utf-8-sig', newline='') as inventory:
    for row in csv.DictReader(inventory):
        if row['kind'] not in ('choice_label', 'reference_label'):
            continue
        label = row['source']
        if label in aliases:
            continue
        for name in longest_first:
            suffix = label[len(name):]
            if label.startswith(name) and suffix.startswith((' (', ' · ', ' / ', ' Backpack')):
                for original, translated in qualifiers.items():
                    suffix = suffix.replace(original, translated)
                aliases[label] = by_source[name] + suffix
                break

names = 'struct EquipmentName { const char* key; const char* translated; };\n'
names += table('EQUIPMENT_OBJECTS', {row['id']: row['translation'] for row in draft})
names += table('EQUIPMENT_ALIASES', aliases)
names += '''
template<size_t Count>
static const char* TranslatedEquipment(const EquipmentName (&entries)[Count], const std::string& source)
{
    const auto* end = entries + Count;
    const auto* found = std::lower_bound(entries, end, source,
        [](const EquipmentName& entry, const std::string& key) { return entry.key < key; });
    return found != end && source == found->key ? found->translated : nullptr;
}

const char* CatalogObjectName(const Object& object)
{
    const char* translated = TranslatedEquipment(EQUIPMENT_OBJECTS, object.id);
    return translated ? translated : object.name.c_str();
}

const char* CatalogEquipmentLabel(const std::string& label)
{
    const char* translated = TranslatedEquipment(EQUIPMENT_ALIASES, label);
    return translated ? translated : label.c_str();
}
'''


def edit(file, replacements):
    path = editor / file
    content = path.read_text(encoding='utf-8')
    for old, new in replacements:
        if old not in content:
            raise ValueError(f'{file}: missing {old!r}')
        content = content.replace(old, new)
    path.write_text(content, encoding='utf-8', newline='\n')


edit('app_internal.h', [('const char* CatalogFieldName(const Row& row);',
                        'const char* CatalogFieldName(const Row& row);\n'
                        'const char* CatalogObjectName(const Object& object);\n'
                        'const char* CatalogEquipmentLabel(const std::string& label);')])
edit('app_browse.cpp', [('const char* CatalogFieldName(', names + '\nconst char* CatalogFieldName('),
                        ('g_cv.Text(object->name,', 'g_cv.Text(CatalogObjectName(*object),'),
                        ('+ " PENDING", PENDING,', '+ u8" \\u9879\\u5f85\\u5904\\u7406", PENDING,'),
                        ('Chip("ERROR", bxr', 'Chip(u8"\\u9519\\u8bef", bxr'),
                        ('Chip("LOCKED", bxr', 'Chip(u8"\\u9501\\u5b9a", bxr'),
                        ('Chip("IN ORDER", bxr', 'Chip(u8"\\u987b\\u6309\\u987a\\u5e8f", bxr'),
                        ('v.reset ? "PENDING RESET" : "PENDING"', 'v.reset ? u8"\\u5f85\\u91cd\\u7f6e" : u8"\\u5f85\\u5904\\u7406"'),
                        ('row->Live() ? "EDITED" : "NEXT BOOT"', 'row->Live() ? u8"\\u5df2\\u7f16\\u8f91" : u8"\\u4e0b\\u6b21\\u542f\\u52a8"'),
                        ('Chip("MOD", bxr', 'Chip(u8"\\u6a21\\u7ec4", bxr')])
edit('app_page.cpp', [('Lower(o->name) + " " + Lower(o->subtitle)',
                       'Lower(o->name) + " " + Lower(CatalogObjectName(*o)) + " " + Lower(o->subtitle)'),
                      ('Lower(o->name).rfind(words[0], 0) == 0,',
                       'Lower(o->name).rfind(words[0], 0) == 0 || Lower(CatalogObjectName(*o)).rfind(words[0], 0) == 0,'),
                      ('SEP + swapped->label', 'SEP + CatalogEquipmentLabel(swapped->label)'),
                      ('swapped->label + ": no page', 'std::string(CatalogEquipmentLabel(swapped->label)) + ": no page')])
edit('app_views.cpp', [('g_cv.Text(r.object->name,', 'g_cv.Text(CatalogObjectName(*r.object),'),
                        ('g_cv.Text(e.row->object->name,', 'g_cv.Text(CatalogObjectName(*e.row->object),'),
                        ('g_cv.Text(row->object->name,', 'g_cv.Text(CatalogObjectName(*row->object),'),
                        ('std::string title = row->label +', 'std::string title = std::string(CatalogFieldName(*row)) +'),
                        ('SEP + row->object->name);', 'std::string(SEP) + CatalogObjectName(*row->object));')])
edit('app_mods_logs.cpp', [('g_cv.Text(row->object->name,', 'g_cv.Text(CatalogObjectName(*row->object),')])
edit('app_values.cpp', [('return o ? o->label : "?";', 'return o ? CatalogChoiceName(*row, *o) : "?";'),
                        ('return o->label; /* else its number */', 'return CatalogChoiceName(*row, *o); /* else its number */')])
edit('app_staging.cpp', [('        if (!Matches(filter, o.label + " " + o.group + " " + o.note)) continue;',
                          '        std::string name = CatalogChoiceName(*row, o);\n'
                          '        std::string note = CatalogChoiceNote(*row, o);\n'
                          '        const char* groupName = CatalogChoiceGroup(*row, o);\n'
                          '        if (!Matches(filter, name + " " + o.label + " " + groupName + " " + o.group + " " + note + " " + o.note)) continue;'),
                         ('out.push_back({true, 0, group}); } /* a pod\'s pickups by kind */',
                          'out.push_back({true, 0, groupName}); } /* a pod\'s pickups by kind */'),
                         ('{false, o.value, o.label, o.note, o.icon}', '{false, o.value, name, note, o.icon}')])

canvas = (editor / 'canvas.cpp').read_text(encoding='utf-8')
ranges = re.search(r'        static const ImWchar chineseRanges\[\] = \{[^{}]+\};', canvas).group()
points = {int(point, 16) for point in re.findall(r'0x[0-9A-F]{4}', ranges)}
for file in ('app_browse.cpp', 'app_views.cpp', 'app_staging.cpp', 'app_values.cpp', 'app_page.cpp'):
    content = (editor / file).read_text(encoding='utf-8')
    points.update(int(point, 16) for point in re.findall(r'\\u([0-9A-Fa-f]{4})', content))
pairs = [f'0x{point:04X}, 0x{point:04X}' for point in sorted(points) if point >= 0x2000]
new_ranges = '        static const ImWchar chineseRanges[] = {\n'
new_ranges += ''.join('            ' + ', '.join(pairs[i:i + 6]) + ',\n' for i in range(0, len(pairs), 6))
new_ranges += '            0};'
search_ranges = '''
        // Search inputs use the 15 px body face and echo unmatched text at 13 px.
        const ImWchar* glyphRanges = chineseRanges;
        if (face == BODY && (SIZES[i] == 13 || SIZES[i] == 15))
        {
            static ImVector<ImWchar> searchRanges;
            if (searchRanges.empty())
            {
                ImFontGlyphRangesBuilder builder;
                builder.AddRanges(chineseRanges);
                builder.AddRanges(io.Fonts->GetGlyphRangesChineseSimplifiedCommon());
                builder.BuildRanges(&searchRanges);
            }
            glyphRanges = searchRanges.Data;
        }'''
edit('canvas.cpp', [(ranges, new_ranges + search_ranges),
                    ('&config, chineseRanges);', '&config, glyphRanges);')])

check = build / 'browse-views/browse-trial-check-data.h'
with check.open('a', encoding='ascii', newline='\n') as output:
    for size in (13, 15):
        output.write(f'{{"search_input_glyphs", {cpp("啊喂")}, {size}, true, 0}},\n')
    for row in draft:
        for size, body, limit in [(20, 'false', 420), (15, 'true', 0), (13, 'true', 0)]:
            output.write(f'{{{cpp(row["id"])}, {cpp(row["translation"])}, {size}, {body}, {limit}}},\n')
    for label, name in aliases.items():
        if label not in by_source:
            output.write(f'{{{cpp(label)}, {cpp(name)}, 15, true, 0}},\n')

print(f'equipment names: {len(draft)} rows, {len(aliases)} display aliases, {len(draft) * 2 + len(aliases)} font cases')
