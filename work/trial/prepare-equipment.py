"""Build the catalogue's localized equipment labels and render-point patch.

Runs after views.patch (see Prepare-BrowseViews.ps1). Reads and validates
catalog-equipment-draft.csv against catalog-equipment-source.csv, then writes
equipment.patch: a small C++ lookup table and the render-point edits that use it
under build/editor-0.4.2/views-source. It also appends the labels to the existing
offline width checks (browse-views/browse-trial-check-data.h).

Matching: field rows by source + Row.key + Row.unit + the object's category
(primary / secondary); page and part titles by the catalogue key after Item.key's
first '|' + Item.title + the rows' object category. Unmatched labels keep the
original English. Folded row prefixes use the same identity as fields.
"""

import csv
import json
from collections import Counter
from difflib import unified_diff
from pathlib import Path


trial = Path(__file__).resolve().parent
build = trial.parent / 'build/editor-0.4.2'
target = build / 'views-source/native/editor'
output = build / 'browse-views'

SOURCE_COLUMNS = ['id', 'kind', 'source', 'lookup_context', 'locator', 'example_object', 'occurrences',
                  'priority', 'categories', 'trial_candidate_id', 'policy']
COLUMNS = SOURCE_COLUMNS + ['translation', 'note']
CATEGORIES = ('primary', 'secondary')


def rows(name):
    data = (trial / name).read_bytes()
    if not data.startswith(b'\xef\xbb\xbf') or data.count(b'\r\n') != data.count(b'\n'):
        raise ValueError(f'{name} must use UTF-8 BOM and CRLF')
    return list(csv.DictReader(data.decode('utf-8-sig').splitlines(), strict=True))


def replace(text, old, new, label):
    if text.count(old) != 1:
        raise ValueError(f'{label}: expected one occurrence of {old!r}')
    return text.replace(old, new)


def cpp(text):
    """A u8 literal, ASCII only, with no glyph left raw."""
    if any(ord(char) > 0xFFFF for char in text):
        raise ValueError('A glyph falls outside the atlas range')
    return 'u8' + json.dumps(text, ensure_ascii=True)


def plain(text):
    """A byte-exact C++ literal for ASCII keys and units (units carry non-ASCII bytes)."""
    content = json.dumps(text, ensure_ascii=False)[1:-1]
    return '"' + ''.join(chr(byte) if byte < 128 else f'\\x{byte:02X}'
                         for byte in content.encode('utf-8')) + '"'


# ---- the draft, checked against its inventory ----
inventory = rows('catalog-equipment-source.csv')
draft = rows('catalog-equipment-draft.csv')
if list(inventory[0].keys()) != SOURCE_COLUMNS:
    raise ValueError('catalog-equipment-source.csv has unexpected columns')
if list(draft[0].keys()) != COLUMNS:
    raise ValueError('catalog-equipment-draft.csv has unexpected columns')
if len(draft) != 56:
    raise ValueError('catalog-equipment-draft.csv must hold 56 rows')
identity = lambda row: tuple(row[key] for key in SOURCE_COLUMNS)
if list(map(identity, draft)) != list(map(identity, inventory)):
    raise ValueError('The equipment draft does not match its source inventory')
if len({row['id'] for row in draft}) != len(draft):
    raise ValueError('The equipment draft has duplicate ids')
kinds = Counter(row['kind'] for row in draft)
if kinds != {'field_label': 48, 'group_title': 2, 'subgroup_title': 6}:
    raise ValueError(f'The equipment draft has unexpected kinds: {dict(kinds)}')
projectile_source = rows('catalog-projectile-source.csv')
projectile_draft = rows('catalog-projectile-draft.csv')
if ([list(row) for row in projectile_draft] != [COLUMNS] * len(projectile_source)
        or [{key: row[key] for key in SOURCE_COLUMNS} for row in projectile_draft] != projectile_source):
    raise ValueError('The projectile draft does not match its source inventory')
if Counter(row['kind'] for row in projectile_draft) != {'field_label': 157, 'row_prefix': 43, 'group_title': 2, 'subgroup_title': 10}:
    raise ValueError('The projectile draft has unexpected row counts')
draft += projectile_draft
if len({row['id'] for row in draft}) != len(draft):
    raise ValueError('The merged equipment draft has duplicate ids')
for row in draft:
    if not row['translation'].strip() or row['translation'] != row['translation'].strip():
        raise ValueError(f'{row["id"]}: the translation is empty or has edge spaces')
    if row['priority'] != 'equipment' or not row['categories']:
        raise ValueError(f'{row["id"]}: unexpected priority or categories')

# ---- the lookup entries: one per (label, key, unit, category) actually shown ----
fields = []      # (source, key, unit, category, translation, id)
prefixes = []    # (source, key, unit, category, translation, id)
headings = []    # (source, key, category, translation, id)
for row in draft:
    categories = [category for category in row['categories'].split(';') if category in CATEGORIES]
    if not categories:
        raise ValueError(f'{row["id"]}: no primary/secondary occurrence')
    context = row['lookup_context']
    if row['kind'] in ('field_label', 'row_prefix'):
        if '\t' not in context:
            raise ValueError(f'{row["id"]}: a field row needs key<TAB>unit')
        key, unit = context.split('\t', 1)
        if not key or '\t' in unit:
            raise ValueError(f'{row["id"]}: unexpected lookup context')
        entries = fields if row['kind'] == 'field_label' else prefixes
        for category in categories:
            entries.append((row['source'], key, unit, category, row['translation'], row['id']))
    else:
        if '\t' in context or '|' not in context:
            raise ValueError(f'{row["id"]}: a title row needs a full catalogue key')
        for category in categories:
            headings.append((row['source'], context, category, row['translation'], row['id']))
for entries, name in ((fields, 'field'), (prefixes, 'row prefix'), (headings, 'heading')):
    seen = {}
    for entry in entries:
        key = entry[:-2]
        if seen.setdefault(key, entry[-2]) != entry[-2]:
            raise ValueError(f'{name} entry {entry[-1]} conflicts with another translation')

# ---- the C++ lookup and the one field function the render points share ----
def table(type_name, variable, entries, columns):
    body = '\n'.join(f'    {{{", ".join(columns(entry))}}},' for entry in entries)
    return f'static const {type_name} {variable}[] = {{\n{body}\n}};\n'

def label_table(variable, entries):
    return table('CatalogLabel', variable, entries,
                 lambda entry: tuple(map(plain, entry[:4])) + (cpp(entry[4]),))


field_table = label_table('CATALOG_FIELDS', fields)
prefix_table = label_table('CATALOG_PREFIXES', prefixes)
heading_table = table('CatalogHeading', 'CATALOG_HEADINGS', headings,
                      lambda entry: (plain(entry[0]), plain(entry[1]), plain(entry[2]), cpp(entry[3])))

block = '''
/* ---- the catalogue's equipment labels ---- */
struct CatalogLabel { const char* source; const char* key; const char* unit; const char* category; const char* translated; };

''' + field_table + prefix_table + '''
struct CatalogHeading { const char* source; const char* key; const char* category; const char* translated; };

''' + heading_table + '''
template<size_t Count>
static const char* CatalogLabelText(const Row& row, const std::string& source, const CatalogLabel (&entries)[Count])
{
    if (row.object != nullptr)
        for (const CatalogLabel& field : entries)
            if (source == field.source && row.key == field.key && row.unit == field.unit
                && row.object->category == field.category)
                return field.translated;
    return source.c_str();
}

const char* CatalogFieldName(const Row& row)
{
    return CatalogLabelText(row, row.label, CATALOG_FIELDS);
}

const char* CatalogRowPrefix(const Item& item)
{
    return CatalogLabelText(*item.row, item.prefix, CATALOG_PREFIXES);
}

/* A page's or a part's title: the catalogue key after Item.key's object id, the title, and the rows' category. */
static std::string CatalogHeadingText(const Item& item)
{
    std::string category;
    if (!item.rows.empty() && item.rows.front()->object != nullptr) category = item.rows.front()->object->category;
    size_t bar = item.key.find('|');
    if (bar != std::string::npos && !category.empty())
    {
        const std::string key = item.key.substr(bar + 1);
        for (const CatalogHeading& heading : CATALOG_HEADINGS)
            if (item.title == heading.source && key == heading.key && category == heading.category)
                return heading.translated;
    }
    return BrowseText(item.title, FIELD_GROUPS);
}

/* The Browse translations a search result shows: its category label and the object's subtitle (weapon type). */
std::string BrowseNavLabel(const std::string& text) { return BrowseText(text, NAV_LABELS); }
std::string BrowseSubtitleText(const std::string& text) { return BrowseText(text, FILTER_LABELS); }
'''

declarations = '''
/* The catalogue's localized field names and folded row prefixes. */
const char* CatalogFieldName(const Row& row);
const char* CatalogRowPrefix(const Item& item);
/* The Browse translations of a category label and an object's subtitle, for the search results' line. */
std::string BrowseNavLabel(const std::string& text);
std::string BrowseSubtitleText(const std::string& text);'''

edits = []

internal = (target / 'app_internal.h').read_text(encoding='utf-8')
updated = replace(internal, 'std::string RowLabel(const Item& item, float max);',
                  'std::string RowLabel(const Item& item, float max);' + declarations, 'app_internal.h: RowLabel')
edits.append(('native/editor/app_internal.h', internal, updated))

browse = (target / 'app_browse.cpp').read_text(encoding='utf-8')
start = browse.index('struct BrowseField ')
end = browse.index('    return RowLabel(item, max);\n}', start) + len('    return RowLabel(item, max);\n}')
updated = browse[:start] + block + browse[end:]
updated = replace(updated, 'BrowseRowText(item, labelMax)', 'RowLabel(item, labelMax)', 'app_browse.cpp: field label')
updated = replace(updated, '        std::string upper = BrowseText(item.title, FIELD_GROUPS);',
                  '        std::string upper = CatalogHeadingText(item);', 'app_browse.cpp: page title')
updated = replace(updated, '    g_cv.Text(BrowseText(item.title, FIELD_GROUPS), x + indent + 20,',
                  '    g_cv.Text(CatalogHeadingText(item), x + indent + 20,', 'app_browse.cpp: part title')
edits.append(('native/editor/app_browse.cpp', browse, updated))

page = (target / 'app_page.cpp').read_text(encoding='utf-8')
row_label_old = '''std::string RowLabel(const Item& item, float max)
{
    if (item.prefix.empty()) return g_cv.Fit(item.row->label, max, SZ_LABEL);
    std::string rest = SEP + item.row->label;
    float room = max - g_cv.Measure(rest, SZ_LABEL);
    if (g_cv.Measure(item.prefix, SZ_LABEL) <= room) return item.prefix + rest;
    room = std::max(max * 0.3f, room);
    std::string cut = g_cv.Fit(item.prefix, room, SZ_LABEL) + SEP;
    return cut + g_cv.Fit(item.row->label, max - g_cv.Measure(cut, SZ_LABEL), SZ_LABEL);
}'''
row_label_new = '''std::string RowLabel(const Item& item, float max)
{
    std::string label = CatalogFieldName(*item.row);
    if (item.prefix.empty()) return g_cv.Fit(label, max, SZ_LABEL);
    std::string prefix = CatalogRowPrefix(item);
    std::string rest = SEP + label;
    float room = max - g_cv.Measure(rest, SZ_LABEL);
    if (g_cv.Measure(prefix, SZ_LABEL) <= room) return prefix + rest;
    room = std::max(max * 0.3f, room);
    std::string cut = g_cv.Fit(prefix, room, SZ_LABEL) + SEP;
    return cut + g_cv.Fit(label, max - g_cv.Measure(cut, SZ_LABEL), SZ_LABEL);
}'''
updated = replace(page, row_label_old, row_label_new, 'app_page.cpp: RowLabel')
updated = replace(updated,
                  '                out.push_back({o, nav.label + (o->subtitle.empty() ? "" : std::string("  \\xC2\\xB7  ") + o->subtitle),',
                  '                out.push_back({o, BrowseNavLabel(nav.label) + (o->subtitle.empty() ? "" : std::string("  \\xC2\\xB7  ") + BrowseSubtitleText(o->subtitle)),',
                  'app_page.cpp: search result line')
edits.append(('native/editor/app_page.cpp', page, updated))

mods = (target / 'app_mods_logs.cpp').read_text(encoding='utf-8')
updated = replace(mods, '        g_cv.Text(row->label, x + 280, cy, T(SZ_SMALL, TEXT, ui::BODY, ui::LEFT, lw - 280 - 330));',
                  '        g_cv.Text(CatalogFieldName(*row), x + 280, cy,'
                  ' T(SZ_SMALL, TEXT, ui::BODY, ui::LEFT, lw - 280 - 330));',
                  'app_mods_logs.cpp: mods table field')
edits.append(('native/editor/app_mods_logs.cpp', mods, updated))

views = (target / 'app_views.cpp').read_text(encoding='utf-8')
updated = replace(views, '        g_cv.Text(e.row->label, x + 330, cy, T(SZ_SMALL, TEXT, ui::BODY, ui::LEFT, lw - 330 - 450));',
                  '        g_cv.Text(CatalogFieldName(*e.row), x + 330, cy,'
                  ' T(SZ_SMALL, TEXT, ui::BODY, ui::LEFT, lw - 330 - 450));',
                  'app_views.cpp: changes table field')
updated = replace(updated,
                  '        g_cv.Text(row->label, lx + nw + 12, ry + 16,'
                  ' T(SZ_LABEL, selected ? TEXT : DIM, ui::BODY, ui::LEFT, rw - 300 - (lx - rx) - nw - 12, 12));',
                  '        g_cv.Text(CatalogFieldName(*row), lx + nw + 12, ry + 16,'
                  ' T(SZ_LABEL, selected ? TEXT : DIM, ui::BODY, ui::LEFT, rw - 300 - (lx - rx) - nw - 12, 12));',
                  'app_views.cpp: refused field')
edits.append(('native/editor/app_views.cpp', views, updated))

with (trial / 'equipment.patch').open('w', encoding='ascii', newline='\n') as patch:
    for path, before, after in edits:
        patch.write(f'diff --git a/{path} b/{path}\n')
        diff = unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True),
                            f'a/{path}', f'b/{path}', n=1)
        patch.writelines('\n' if line == ' \n' else line for line in diff)

# ---- the offline width checks: every label, at the sizes its render points use ----
check = output / 'browse-trial-check-data.h'
layouts = {'field_label': [(15, True, 230), (13, True, 300)],
           'row_prefix': [(15, True, 195)],
           'group_title': [(13, False, 220)],
           'subgroup_title': [(15, True, 220)]}
lines = [line for line in check.read_text(encoding='ascii').splitlines() if not line.startswith('{"catalog_')]
for row in draft:
    for size, body, limit in layouts[row['kind']]:
        lines.append(f'{{"{row["id"]}", {cpp(row["translation"])}, {size}, {str(body).lower()}, {limit}}},')
check.write_text('\n'.join(lines) + '\n', encoding='ascii', newline='\n')

print(f'equipment: {len(draft)} rows, {len(fields)} field entries, {len(prefixes)} prefixes, {len(headings)} title entries, '
      f'{sum(len(layouts[row["kind"]]) for row in draft)} glyph and width cases')
