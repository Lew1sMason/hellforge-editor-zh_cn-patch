"""Build the catalogue's localized equipment labels and render-point patch.

Runs after views.patch (see Prepare-BrowseViews.ps1). Reads and validates
the equipment draft CSVs against their source inventories, then writes
equipment.patch: C++ lookup tables and the render-point edits that use them
under build/editor-0.4.2/views-source. It also appends the labels to the existing
offline width checks (browse-views/browse-trial-check-data.h).

Matching: field rows by source + Row.key + Row.unit + the object's category;
page and part titles by the catalogue key after Item.key's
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
CATEGORIES = ('primary', 'secondary', 'offensive', 'defensive', 'support', 'backpacks', 'vehicles', 'mission')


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
details_source = rows('catalog-weapon-details-source.csv')
details_draft = rows('catalog-weapon-details-draft.csv')
if ([list(row) for row in details_draft] != [COLUMNS] * len(details_source)
        or [{key: row[key] for key in SOURCE_COLUMNS} for row in details_draft] != details_source):
    raise ValueError('The weapon details draft does not match its source inventory')
remaining_source = rows('catalog-weapon-remaining-source.csv')
remaining_draft = rows('catalog-weapon-remaining-draft.csv')
if ([list(row) for row in remaining_draft] != [COLUMNS] * len(remaining_source)
        or [{key: row[key] for key in SOURCE_COLUMNS} for row in remaining_draft] != remaining_source):
    raise ValueError('The remaining weapon draft does not match its source inventory')
stratagem_source = rows('catalog-stratagem-fields-source.csv')
stratagem_draft = rows('catalog-stratagem-fields-draft.csv')
if ([list(row) for row in stratagem_draft] != [COLUMNS] * len(stratagem_source)
        or [{key: row[key] for key in SOURCE_COLUMNS} for row in stratagem_draft] != stratagem_source):
    raise ValueError('The stratagem draft does not match its source inventory')
support_source = rows('catalog-support-fields-source.csv')
support_draft = rows('catalog-support-fields-draft.csv')
if ([list(row) for row in support_draft] != [COLUMNS] * len(support_source)
        or [{key: row[key] for key in SOURCE_COLUMNS} for row in support_draft] != support_source):
    raise ValueError('The support equipment draft does not match its source inventory')
vehicle_source = rows('catalog-vehicle-fields-source.csv')
vehicle_draft = rows('catalog-vehicle-fields-draft.csv')
if ([list(row) for row in vehicle_draft] != [COLUMNS] * len(vehicle_source)
        or [{key: row[key] for key in SOURCE_COLUMNS} for row in vehicle_draft] != vehicle_source):
    raise ValueError('The vehicle and mission equipment draft does not match its source inventory')
draft += projectile_draft + details_draft + remaining_draft + stratagem_draft + support_draft + vehicle_draft
supported_categories = {row['id']: CATEGORIES for row in draft}
helldiver_categories = ('boosters', 'helldiver', 'perks', 'throwables')
helldiver_source = rows('catalog-helldiver-fields-source.csv')
helldiver_draft = rows('catalog-helldiver-fields-draft.csv')
if ([list(row) for row in helldiver_draft] != [COLUMNS] * len(helldiver_source)
        or [{key: row[key] for key in SOURCE_COLUMNS} for row in helldiver_draft] != helldiver_source):
    raise ValueError('The Helldiver equipment draft does not match its source inventory')
supported_categories.update({row['id']: helldiver_categories for row in helldiver_draft})
draft += helldiver_draft
if len({row['id'] for row in draft}) != len(draft):
    raise ValueError('The merged equipment draft has duplicate ids')
scoped_draft = [(row, supported_categories[row['id']]) for row in draft]
for section, categories in (
    ('entity', ('terminids', 'automatons', 'illuminate', 'structures', 'entities')),
    ('spawning', ('difficulty', 'rosters', 'compositions', 'demolition')),
    ('effects', ('statuses', 'explosions', 'projectiles', 'damage')),
):
    source = rows(f'catalog-{section}-fields-source.csv')
    reviewed = rows(f'catalog-{section}-fields-draft.csv')
    if ([list(row) for row in reviewed] != [COLUMNS] * len(source)
            or [{key: row[key] for key in SOURCE_COLUMNS} for row in reviewed] != source
            or len({row['id'] for row in reviewed}) != len(reviewed)):
        raise ValueError(f'The {section} draft does not match its source inventory')
    scoped_draft.extend((row, categories) for row in reviewed)
    draft += reviewed
for row in draft:
    if not row['translation'].strip() or row['translation'] != row['translation'].strip():
        raise ValueError(f'{row["id"]}: the translation is empty or has edge spaces')
    if row['priority'] != 'equipment' or not row['categories']:
        raise ValueError(f'{row["id"]}: unexpected priority or categories')

# ---- the lookup entries: one per (label, key, unit, category) actually shown ----
label_kinds = {
    'field_label': 'CATALOG_FIELDS',
    'row_prefix': 'CATALOG_PREFIXES',
    'row_note': 'CATALOG_NOTES',
    'choice_label': 'CATALOG_OPTION_LABELS',
    'choice_note': 'CATALOG_OPTION_NOTES',
    'choice_group': 'CATALOG_OPTION_GROUPS',
}
label_entries = {kind: [] for kind in label_kinds}  # (source, key, unit, category, translation, id)
headings = []    # (source, key, category, translation, id)
for row, supported in scoped_draft:
    categories = [category for category in row['categories'].split(';') if category in supported]
    if not categories:
        raise ValueError(f'{row["id"]}: no supported catalogue category')
    if row['kind'] in ('object_subtitle', 'object_detail'):
        continue
    context = row['lookup_context']
    if row['kind'] in label_kinds:
        if '\t' not in context:
            raise ValueError(f'{row["id"]}: a field row needs key<TAB>unit')
        key, unit = context.split('\t', 1)
        if not key or '\t' in unit:
            raise ValueError(f'{row["id"]}: unexpected lookup context')
        entries = label_entries[row['kind']]
        for category in categories:
            entries.append((row['source'], key, unit, category, row['translation'], row['id']))
    else:
        if '\t' in context or '|' not in context:
            raise ValueError(f'{row["id"]}: a title row needs a full catalogue key')
        for category in categories:
            headings.append((row['source'], context, category, row['translation'], row['id']))
for name, entries in (*label_entries.items(), ('heading', headings)):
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


label_tables = ''.join(label_table(variable, label_entries[kind]) for kind, variable in label_kinds.items())
heading_table = table('CatalogHeading', 'CATALOG_HEADINGS', headings,
                      lambda entry: (plain(entry[0]), plain(entry[1]), plain(entry[2]), cpp(entry[3])))

block = '''
/* ---- the catalogue's equipment labels ---- */
struct CatalogLabel { const char* source; const char* key; const char* unit; const char* category; const char* translated; };

''' + label_tables + '''
struct CatalogHeading { const char* source; const char* key; const char* category; const char* translated; };

''' + heading_table + '''
template<size_t Count>
static const char* CatalogLabelText(const Row& row, const std::string& key, const std::string& source,
                                    const CatalogLabel (&entries)[Count])
{
    if (row.object != nullptr)
        for (const CatalogLabel& field : entries)
            if (source == field.source && key == field.key && row.unit == field.unit
                && row.object->category == field.category)
                return field.translated;
    return source.c_str();
}

const char* CatalogFieldName(const Row& row)
{
    return CatalogLabelText(row, row.key, row.label, CATALOG_FIELDS);
}

const char* CatalogRowPrefix(const Item& item)
{
    return CatalogLabelText(*item.row, item.row->key, item.prefix, CATALOG_PREFIXES);
}

const char* CatalogRowNote(const Row& row)
{
    return CatalogLabelText(row, row.key, row.note, CATALOG_NOTES);
}

/* The four Hellpod slots draw from the same option catalogue. */
static const std::string& CatalogChoiceKey(const Row& row)
{
    return row.choice == "pod" ? row.choice : row.key;
}

const char* CatalogChoiceName(const Row& row, const Row::Option& option)
{
    const char* translated = CatalogLabelText(row, CatalogChoiceKey(row), option.label, CATALOG_OPTION_LABELS);
    return translated == option.label.c_str() && !row.choice.empty() ? CatalogEquipmentLabel(option.label) : translated;
}

const char* CatalogChoiceNote(const Row& row, const Row::Option& option)
{
    return CatalogLabelText(row, CatalogChoiceKey(row), option.note, CATALOG_OPTION_NOTES);
}

const char* CatalogChoiceGroup(const Row& row, const Row::Option& option)
{
    return CatalogLabelText(row, CatalogChoiceKey(row), option.group, CATALOG_OPTION_GROUPS);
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
/* The catalogue's localized fields and options. */
const char* CatalogFieldName(const Row& row);
const char* CatalogRowPrefix(const Item& item);
const char* CatalogRowNote(const Row& row);
const char* CatalogChoiceName(const Row& row, const Row::Option& option);
const char* CatalogChoiceNote(const Row& row, const Row::Option& option);
const char* CatalogChoiceGroup(const Row& row, const Row::Option& option);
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
subtitles = [row for row in draft if row['kind'] == 'object_subtitle']
subtitle_labels = ''.join(f'    {{{cpp(row["source"])}, {cpp(row["translation"])}}},\n' for row in subtitles)
filter_table = 'static const BrowseLabel FILTER_LABELS[] = {\n'
updated = replace(updated, filter_table, filter_table + subtitle_labels, 'app_browse.cpp: stratagem subtitles')
updated = replace(updated, 'BrowseRowText(item, labelMax)', 'RowLabel(item, labelMax)', 'app_browse.cpp: field label')
updated = replace(updated, '        std::string upper = BrowseText(item.title, FIELD_GROUPS);',
                  '        std::string upper = CatalogHeadingText(item);', 'app_browse.cpp: page title')
updated = replace(updated, '    g_cv.Text(BrowseText(item.title, FIELD_GROUPS), x + indent + 20,',
                  '    g_cv.Text(CatalogHeadingText(item), x + indent + 20,', 'app_browse.cpp: part title')
updated = replace(updated, '!row->note.empty() ? row->note : o != nullptr',
                  '!row->note.empty() ? CatalogRowNote(*row) : o != nullptr', 'app_browse.cpp: reference status')
updated = replace(updated, 'o && !o->note.empty() ? o->label + ": " + o->note : row->note;',
                  'o && !o->note.empty() ? std::string(CatalogChoiceName(*row, *o)) + ": " + '
                  'CatalogChoiceNote(*row, *o) : CatalogRowNote(*row);', 'app_browse.cpp: choice status')
updated = replace(updated, 'g_cv.Text(row->note, x + 10,', 'g_cv.Text(CatalogRowNote(*row), x + 10,',
                  'app_browse.cpp: field status')
unit_labels = [('health/second', '生命值/秒'), ('/shot', '/发')]
unit_text = ''.join(f'    {{{plain(source)}, {cpp(translation)}}},\n' for source, translation in unit_labels)
updated = replace(updated, filter_table, 'static const BrowseLabel FIELD_UNITS[] = {\n' + unit_text + '};\n\n' + filter_table,
                  'app_browse.cpp: field units')
updated = replace(updated, 'g_cv.Text(row->unit, x + FX_UNIT, cy,',
                  'g_cv.Text(BrowseText(row->unit, FIELD_UNITS), x + FX_UNIT, cy,', 'app_browse.cpp: field unit')
updated = replace(updated, '    o.draw = [&](int i, float x, float y, float lw, float rowH, bool hovered) {\n'
                  '        const Item& item = items[i];',
                  '''    std::string groupHover;
    float groupRowY = 0;
    o.draw = [&](int i, float x, float y, float lw, float rowH, bool hovered) {
        const Item& item = items[i];
        if (object->category == "compositions" && (hovered || (focused && i == g_field && groupHover.empty())))
        {
            if (item.header && item.title.rfind("Group ", 0) == 0)
            {
                groupHover = CatalogHeadingText(item);
                groupRowY = y;
            }
            else if (item.row && item.prefix.rfind("Group ", 0) == 0)
            {
                groupHover = std::string(CatalogRowPrefix(item)) + SEP + CatalogFieldName(*item.row);
                groupRowY = y;
            }
        }''', 'app_browse.cpp: capture spawning group under cursor')
updated = replace(updated, '    List(o);\n}\n\n/* ---- the status bar and the footer ---- */',
                  '''    List(o);
    if (!groupHover.empty() && g_cv.Measure(groupHover, SZ_LABEL) > 195)
    {
        const float width = w - 28;
        const auto lines = g_cv.Wrap(groupHover, width - 24, SZ_SMALL);
        const float height = 12 + 18 * lines.size();
        const float below = groupRowY + rh;
        const float top = below + height <= o.y + o.h ? below : std::max(o.y, groupRowY - height);
        g_cv.Rect(x0 + 14, top, width, height, PANEL, 10);
        g_cv.Frame(x0 + 14, top, width, height, GOLD_DIM, 11);
        for (size_t i = 0; i < lines.size(); ++i)
            g_cv.Text(lines[i], x0 + 26, top + 15 + 18 * i, T(SZ_SMALL, TEXT, ui::BODY, ui::LEFT, 0, 11));
    }
}

/* ---- the status bar and the footer ---- */''', 'app_browse.cpp: show full spawning group')
edits.append(('native/editor/app_browse.cpp', browse, updated))

page = (target / 'app_page.cpp').read_text(encoding='utf-8')
object_details = [row for row in helldiver_draft if row['kind'] == 'object_detail']
detail_table = table('CatalogDetail', 'CATALOG_DETAILS', object_details,
                     lambda row: (plain(row['lookup_context']), cpp(row['translation'])))
detail_lookup = '''
struct CatalogDetail { const char* id; const char* translated; };
''' + detail_table + '''
static const char* CatalogObjectDetail(const Object& object)
{
    for (const CatalogDetail& detail : CATALOG_DETAILS)
        if (object.id == detail.id) return detail.translated;
    return object.detail.c_str();
}

'''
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
updated = replace(updated, 'static std::vector<Item> ItemsNow(const Object* object)\n{',
                  detail_lookup + 'static std::vector<Item> ItemsNow(const Object* object)\n{',
                  'app_page.cpp: catalogue details')
updated = replace(updated,
                  '        Item it;\n        it.note = object->detail;\n        it.detail = true;\n        items.push_back(it);',
                  '        const float width = PANEL_W - CAT_W - OBJ_W - FX_LABEL - 24;\n'
                  '        for (const auto& line : g_cv.Wrap(CatalogObjectDetail(*object), width, SZ_SMALL))\n'
                  '        {\n            Item it;\n            it.note = line;\n            it.detail = true;\n'
                  '            items.push_back(it);\n        }',
                  'app_page.cpp: show complete catalogue details')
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
updated = replace(updated, 'g_cv.Text(title, x + 24, y + 30, T(19, TEXT, ui::TITLE',
                  'g_cv.Text(title, x + 24, y + 30, T(20, TEXT, ui::TITLE', 'app_views.cpp: picker title font')
updated = replace(updated, 'g_cv.Text(row->note, x + 24, y + 52,',
                  'g_cv.Text(CatalogRowNote(*row), x + 24, y + 52,', 'app_views.cpp: picker guidance')
picker_text = [
    ('picker_search', '"Search..."', '搜索……', 15, True, 300),
    ('picker_matches', '(matches == 1 ? " match" : " matches")', ' 个匹配', 12, True, 85),
    ('picker_current', '"CURRENT"', '当前值', 12, False, 80),
    ('picker_cancel', '"CANCEL"', '取消', 15, False, 120),
    ('picker_keys', r'"\xE2\x86\x91\xE2\x86\x93 select   Enter choose   Esc cancel"',
     '↑↓ 选择   Enter 确认   Esc 取消', 12, True, 500),
    ('picker_filter_keys', r'"\xE2\x86\x91\xE2\x86\x93 select   type to filter   Backspace erase   Enter choose   Esc cancel"',
     '↑↓ 选择   输入以筛选   Backspace 删除   Enter 确认   Esc 取消', 12, True, 500),
]
for ident, original, localized, _, _, _ in picker_text:
    updated = replace(updated, original, cpp(localized), f'app_views.cpp: {ident}')
edits.append(('native/editor/app_views.cpp', views, updated))

staging = (target / 'app_staging.cpp').read_text(encoding='utf-8')
updated = replace(staging,
                  '    for (auto& o : row->options)\n'
                  '        if (Matches(filter, o.label)) out.push_back({false, o.value, o.label, v.hasBase && o.value == v.base ? "the game\'s own" : ""});',
                  '    for (auto& o : row->options)\n'
                  '    {\n'
                  '        std::string name = CatalogChoiceName(*row, o);\n'
                  '        if (Matches(filter, name) || Matches(filter, o.label))\n'
                  '            out.push_back({false, o.value, name, v.hasBase && o.value == v.base ? "the game\'s own" : ""});\n'
                  '    }', 'app_staging.cpp: named values')
staging_text = [
    ('picker_original', '"the game\'s own"', '游戏自带', 12, True, 500),
    ('picker_traits_full', '"Every trait slot holds a trait: empty one first, then pick the armor penetration"',
     '特性槽位已满。请先清空一个槽位，再选择护甲穿透。', 13, True, 520),
]
for ident, original, localized, _, _, _ in staging_text:
    updated = replace(updated, original, cpp(localized), f'app_staging.cpp: {ident}')
edits.append(('native/editor/app_staging.cpp', staging, updated))

with (trial / 'equipment.patch').open('w', encoding='ascii', newline='\n') as patch:
    for path, before, after in edits:
        patch.write(f'diff --git a/{path} b/{path}\n')
        diff = unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True),
                            f'a/{path}', f'b/{path}', n=1)
        patch.writelines('\n' if line == ' \n' else line for line in diff)

# ---- the offline width checks: every label, at the sizes its render points use ----
check = output / 'browse-trial-check-data.h'
layouts = {'field_label': [(15, True, 230), (13, True, 300), (20, False, 672)],
           'row_prefix': [(15, True, 195)],
           'group_title': [(13, False, 220)],
           'subgroup_title': [(15, True, 220)],
           'row_note': [(13, True, 0)],
           'choice_label': [(15, True, 540), (13, True, 0)],
           'choice_note': [(13, True, 0)],
           'choice_group': [(12, False, 540)],
           'object_subtitle': [(12, True, 150)],
           'object_detail': [(13, True, 0)]}
lines = [line for line in check.read_text(encoding='ascii').splitlines() if not line.startswith('{"catalog_')]
for row in draft:
    cases = layouts[row['kind']]
    if row['kind'] == 'choice_label' and row['lookup_context'] == 'stratagem.rearm_pool\t':
        cases = [(15, True, 104), (13, True, 84)]
    if row['kind'] in ('group_title', 'row_prefix') and row['source'].startswith('Group ') and row['categories'] == 'compositions':
        # These generated member lists are clipped in the row and wrap in the hover panel.
        cases = [(size, body, 0) for size, body, _ in cases]
    for size, body, limit in cases:
        lines.append(f'{{"{row["id"]}", {cpp(row["translation"])}, {size}, {str(body).lower()}, {limit}}},')
for ident, _, localized, size, body, limit in picker_text + staging_text:
    lines.append(f'{{"catalog_{ident}", {cpp(localized)}, {size}, {str(body).lower()}, {limit}}},')
for source, translation in unit_labels:
    lines.append(f'{{"catalog_unit_{source}", {cpp(translation)}, 12, true, 56}},')
check.write_text('\n'.join(lines) + '\n', encoding='ascii', newline='\n')

print(f'equipment: {len(draft)} rows, {sum(map(len, label_entries.values()))} label entries, {len(headings)} title entries, '
      f'{sum(len(layouts[row["kind"]]) for row in draft) + len(picker_text) + len(staging_text) + len(unit_labels)} glyph and width cases')
