"""Apply the reviewed reference catalogue and weapon feedback to the preview source."""

import csv
import json
import re
from collections import Counter
from pathlib import Path


trial = Path(__file__).resolve().parent
build = trial.parent / 'build/editor-0.4.2'
editor = build / 'views-source/native/editor'


def csv_rows(name):
    data = (trial / name).read_bytes()
    if not data.startswith(b'\xef\xbb\xbf') or data.count(b'\r\n') != data.count(b'\n'):
        raise ValueError(f'{name}: expected UTF-8 BOM and CRLF')
    return list(csv.DictReader(data.decode('utf-8-sig').splitlines(), strict=True))


def cpp(value):
    if any(ord(char) > 0xFFFF for char in value):
        raise ValueError(f'Text outside the atlas range: {value}')
    return 'u8' + json.dumps(value, ensure_ascii=True)


def replace(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f'Expected one render point for {old!r}')
    return text.replace(old, new)


def edit(file, changes):
    path = editor / file
    text = path.read_text(encoding='utf-8')
    for original, localized in changes:
        text = replace(text, original, localized)
    path.write_text(text, encoding='utf-8', newline='\n')


source = csv_rows('catalog-reference-source.csv')
draft = csv_rows('catalog-reference-draft.csv')
columns = ['kind', 'context', 'value', 'source', 'locator']
if ([list(row) for row in draft] != [columns + ['translation', 'note']] * len(source)
        or [{key: row[key] for key in columns} for row in draft] != source
        or any(not row['translation'].strip() for row in draft)):
    raise ValueError('Reference translation metadata differs from the source inventory')
by_key = {(row['kind'], row['context'], row['value']): row for row in draft}
if len(by_key) != len(draft):
    raise ValueError('Duplicate reference keys')

original_ui = json.loads((trial / 'weapon-feedback-source.json').read_text(encoding='utf-8'))
ui = json.loads((trial / 'weapon-feedback-draft.json').read_text(encoding='utf-8'))
token = re.compile(r'\{(\w+)\}')
printf = re.compile(r'%[.0-9]*[gsf]')
if list(ui) != list(original_ui):
    raise ValueError('Weapon feedback keys differ from the source')
for key, value in ui.items():
    if (not value.strip() or Counter(token.findall(value)) != Counter(token.findall(original_ui[key]))
            or printf.findall(value) != printf.findall(original_ui[key])):
        raise ValueError(f'{key}: missing translation or different placeholders')


def lit(key):
    return cpp(ui[key])


def join(key, **arguments):
    parts = token.split(ui[key])
    if set(parts[1::2]) != arguments.keys():
        raise ValueError(f'{key}: incomplete substitutions')
    operands = [f'({arguments[part]})' if i % 2 else cpp(part) for i, part in enumerate(parts) if part]
    return 'std::string(' + operands[0] + ')' + ''.join(' + ' + part for part in operands[1:])


def reference_rows(kind):
    return (row for row in draft if row['kind'] == kind)


def swap_summary(row):
    marker = '简述：'
    if not row['note'].startswith(marker) or not row['note'][len(marker):].strip():
        raise ValueError(f'{row["value"]}: missing the no-swap summary')
    return row['note'][len(marker):].strip()


entries = []
for row in reference_rows('label'):
    kind = row['context']
    value = row['value']
    note = by_key['note', kind, value]['translation']
    entries.append(f'    {{{cpp(kind)}, {int(value)}, {cpp(row["translation"])}, {cpp(note)}}},')

declarations = '''const char* CatalogReferenceLabel(const std::string& kind, const Row::Option& option);
const char* CatalogReferenceNote(const std::string& kind, const Row::Option& option);
const char* CatalogReferenceGroup(const std::string& kind, const std::string& group);
const char* CatalogWarningText(const std::string& id, const std::string& original);
const char* CatalogNoSwapNote(const Object& object);
'''
lookup = '''
struct ReferenceText { const char* kind; double value; const char* label; const char* note; };
static const ReferenceText REFERENCE_TEXTS[] = {
''' + '\n'.join(entries) + '''
};

static const ReferenceText* FindReferenceText(const std::string& kind, double value)
{
    for (const auto& entry : REFERENCE_TEXTS)
        if (entry.kind == kind && entry.value == value) return &entry;
    return nullptr;
}

const char* CatalogReferenceLabel(const std::string& kind, const Row::Option& option)
{
    const auto* entry = FindReferenceText(kind, option.value);
    return entry ? entry->label : CatalogEquipmentLabel(option.label);
}

const char* CatalogReferenceNote(const std::string& kind, const Row::Option& option)
{
    const auto* entry = FindReferenceText(kind, option.value);
    return entry ? entry->note : option.note.c_str();
}

const char* CatalogReferenceGroup(const std::string& kind, const std::string& group)
{
''' + ''.join(f'    if (kind == {cpp(row["context"])} && group == {cpp(row["value"])}) return {cpp(row["translation"])};\n'
               for row in reference_rows('group')) + '''    return group.c_str();
}

const char* CatalogWarningText(const std::string& id, const std::string& original)
{
''' + ''.join(f'    if (id == {cpp(row["value"])}) return {cpp(row["translation"])};\n'
               for row in reference_rows('warning')) + '''    return original.c_str();
}

const char* CatalogNoSwapNote(const Object& object)
{
''' + ''.join(f'    if (object.id == {cpp(row["value"])}) return {cpp(swap_summary(row))};\n'
               for row in reference_rows('no_swap')) + '''    return object.notOffered.c_str();
}

'''

edit('app_internal.h', [('const char* CatalogRowNote(const Row& row);',
                         'const char* CatalogRowNote(const Row& row);\n' + declarations.rstrip())])

browse = (editor / 'app_browse.cpp').read_text(encoding='utf-8')
if browse.count('Chip("SHARED", x, cy, PENDING, PENDING_SOFT, false)') != 2:
    raise ValueError('Unexpected shared status chip locations')
browse = browse.replace('Chip("SHARED", x, cy, PENDING, PENDING_SOFT, false)',
                        f'Chip({lit("shared")}, x, cy, PENDING, PENDING_SOFT, false)')
(editor / 'app_browse.cpp').write_text(browse, encoding='utf-8', newline='\n')
edit('app_browse.cpp', [
    ('const char* CatalogFieldName(', lookup + 'const char* CatalogFieldName('),
    ('''o->group + ": " + o->note :
        "Enter picks " + std::string(row->pick == "status" ? "a status effect" : row->pick == "explosion" ? "an explosion" : "a projectile");''',
     f'''std::string(CatalogReferenceGroup(row->pick, o->group)) + {cpp('：')} + CatalogReferenceNote(row->pick, *o) :
        row->pick == "status" ? {lit('choose_status')} : row->pick == "explosion" ? {lit('choose_explosion')} : {lit('choose_projectile')};'''),
    ('''text += row->choice == "rowcopy" ? "   [applies now]" : IsPod(row) ? "   [applies to pods called in after it]" :
        "   [applies to vehicles called in after it]";''',
     f'''text += row->choice == "rowcopy" ? {lit('mount_now')} : IsPod(row) ? {lit('mount_pod')} :
        {lit('mount_vehicle')};'''),
    ('"   [this HellForge has no set_passives]"', lit('no_passives')),
    ('''range = "range " + (row->hasMin ? Format(row, row->min) : std::string("-inf")) + " to " + (row->hasMax ? Format(row, row->max) : std::string("inf"));''',
     'range = ' + join('range', min='row->hasMin ? Format(row, row->min) : std::string("-inf")',
                       max='row->hasMax ? Format(row, row->max) : std::string("inf")') + ';'),
    ('"no published range"', lit('unknown_range')),
    ('", whole numbers"', lit('whole')),
    ('''range = "unlimited (-1 or 0), or " + (row->hasMin ? Format(row, row->min) : std::string("1")) + " to " +
        (row->hasMax ? Format(row, row->max) : std::string("100"));''',
     'range = ' + join('unlimited', min='row->hasMin ? Format(row, row->min) : std::string("1")',
                       max='row->hasMax ? Format(row, row->max) : std::string("100")') + ';'),
    ('''for (size_t i = 0; i < of.size() && i < 2; i++) names += (i ? ", " : "") + of[i];''',
     f'''for (size_t i = 0; i < of.size() && i < 2; i++)
    {{
        if (i) names += {cpp('、')};
        names += CatalogEquipmentLabel(of[i]);
    }}'''),
    ('''std::string text = row->also.empty() ? "" : "also changes " + FirstNames(row->also);
    if (!row->alsoIf.empty())
        text += (text.empty() ? "also changes " : "; and ") + FirstNames(row->alsoIf) + " when they use " + row->alsoAmmo;''',
     f'''std::string text = row->also.empty() ? "" : {join('also', names='FirstNames(row->also)')};
    if (!row->alsoIf.empty())
    {{
        if (!text.empty()) text += {cpp('。')};
        text += {join('also_ammo', names='FirstNames(row->alsoIf)', ammo='CatalogEquipmentLabel(row->alsoAmmo)')};
    }}'''),
    ('"Lua mod: " : "Mod: "', f'{lit("lua_mod")} : {lit("mod")}'),
    ('Chip("UNVERIFIED EFFECT", x', f'Chip({lit("unverified")}, x'),
    ('g_cv.Text("Locked for now: " +', f'g_cv.Text({lit("locked")} +'),
    ('g_cv.Text("Error: " + error->second', f'g_cv.Text({lit("error")} + error->second'),
    (r'"Type a number   Backspace erase   Tab / \xE2\x86\x91\xE2\x86\x93 confirm   Del cancel"', lit('edit_number')),
    ('"Type to filter   Backspace erase   Tab done   Del clear"', lit('filter')),
    (r'"F8 close   \xE2\x86\x90\xE2\x86\x92 adjust (Shift x10, Ctrl \xC3\xB7" "10)   digits type a value   Del revert   F9 apply"',
     lit('field_keys')),
])

# A borrowed row can come from any catalogue category. Use the approved field
# name for its component and offset in this view, independently of its owner.
borrowed_fields = {
    'ProjectileSettings': {
        28: 'Pellet count', 32: 'Projectile velocity', 36: 'Projectile mass',
        40: 'Projectile drag', 44: 'Projectile gravity', 52: 'Projectile lifetime',
        64: 'Penetration slowdown', 144: 'Impact payload', 156: 'Expiry payload',
    },
    'DamageInfo': {
        4: 'Standard damage', 8: 'Durable damage', 12: 'Armor penetration: direct',
        16: 'Armor penetration: slight angle', 20: 'Armor penetration: large angle',
        24: 'Armor penetration: extreme angle', 28: 'Demolition', 32: 'Stagger',
        36: 'Push force', 44: 'Status 1', 52: 'Status 2', 60: 'Status 3', 68: 'Status 4',
    },
    'ExplosionSettings': {16: 'Inner radius', 20: 'Outer radius', 24: 'Shockwave radius'},
    'StatusEffectSettings': {40: 'Duration'},
}
projectile_fields = csv_rows('catalog-projectile-draft.csv')
field_labels = {'Duration': '持续时间'}
for fields in borrowed_fields.values():
    for name in fields.values():
        if name == 'Duration':
            continue
        matches = {row['translation'] for row in projectile_fields
                   if row['kind'] == 'field_label' and row['source'] == name}
        if len(matches) != 1:
            raise ValueError(f'{name}: expected one approved borrowed field label')
        field_labels[name], = matches

borrowed_lookup = '''static const char* BorrowedFieldName(const Row& row)
{
    static const struct { const char* component; uint16_t offset; const char* name; } labels[] = {
''' + ''.join(f'        {{{cpp(component)}, {offset}, {cpp(field_labels[name])}}},\n'
              for component, fields in borrowed_fields.items() for offset, name in fields.items()) + '''    };
    for (const auto& label : labels)
        if (row.component == label.component && row.offset == label.offset) return label.name;
    return CatalogFieldName(row);
}

'''
edit('app_page.cpp', [
    ('static int AddViews(', borrowed_lookup + 'static int AddViews('),
    ('if (const Row* s = g_catalog.Setting(component, ref, offset)) { Item v; v.row = s; v.depth = depth; v.prefix = prefix; items.push_back(v); shown++; }',
     '''if (const Row* s = g_catalog.Setting(component, ref, offset))
        {
            Item v;
            v.row = s;
            v.depth = depth;
            v.prefix = prefix;
            v.title = BorrowedFieldName(*s);
            items.push_back(std::move(v));
            shown++;
        }'''),
    ('std::string label = CatalogFieldName(*item.row);',
     'std::string label = item.title.empty() ? CatalogFieldName(*item.row) : item.title;'),
    ('RefLabel(r, v.value) + " (all uses)"', join('all_uses', name='RefLabel(r, v.value)')),
    (r'"Fires " + RefLabel(r, value) + " now: its own round\'s rows are hidden until \"" + r->label + "\" is reset"'.replace("\\'", "'"),
     join('donor_hidden', name='RefLabel(r, value)', field='CatalogFieldName(*r)')),
    ('"Donor " + RefLabel(r, value)', join('donor', name='RefLabel(r, value)')),
    ('donor + ": no item of the editor shows its round"', join('donor_no_fields', name='donor')),
    ('name + ": no item of the editor shows its fields"', join('explosion_no_fields', name='name')),
    ('"No projectile swap: " + object->notOffered', join('no_swap', note='CatalogNoSwapNote(*object)')),
])

warning_keys = [row['value'] for row in reference_rows('warning')]
edit('app_values.cpp', [
    ('return row->pick == "status" ? "Empty" : "None";',
     f'return row->pick == "status" ? {lit("empty")} : {lit("none")};'),
    ('Reference(row->pick, v)) return o->label;', 'Reference(row->pick, v)) return CatalogReferenceLabel(row->pick, *o);'),
    ('snprintf(text, sizeof text, "%s %.0f", row->pick.c_str(), v);',
     f'''const char* kind = row->pick == "status" ? {lit('status')} : row->pick == "explosion" ? {lit('explosion')} : {lit('projectile')};
    snprintf(text, sizeof text, "%s %.0f", kind, v);'''),
    (r'"%.0f damage \xC2\xB7 %g to %g m%s"', lit('explosion_summary')),
    (r'''statuses ? (statuses == 1 ? " \xC2\xB7 1 status" : (" \xC2\xB7 " + std::to_string(statuses) + " statuses").c_str()) : ""''',
     'statuses ? (' + join('summary_status', count='std::to_string(statuses)') + ').c_str() : ""'),
    ('''    if (id == "very_large") return "VERY LARGE";
    if (id == "lingering_field") return "LINGERING";
    if (id == "no_damage") return "NO DAMAGE";
    if (id == "objective_packages") return "300 MB LOAD";''',
     '\n'.join(f'    if (id == "{key}") return {lit(key)};' for key in warning_keys)),
    (r'"the weapon fires " + RefLabel(swap, value) + " now: reset \"Projectile\" to edit its own round"',
     join('round_lock', name='RefLabel(swap, value)', field='CatalogFieldName(*swap)')),
    (r'"\"" + slot->label + "\" sets off " + RefLabel(slot, value) + " now: reset it to edit its own explosion"',
     join('explosion_lock', field='CatalogFieldName(*slot)', name='RefLabel(slot, value)')),
    (r'"pick \"Status " + std::to_string(row->slot) + "\" first"',
     join('status_slot', field='CatalogFieldName(*own)')),
    (r'"pick \"Status " + std::to_string(row->slot - 1) + "\" first: the status slots fill in order, from slot 1"',
     join('status_order', field='CatalogFieldName(*before)')),
    ('"applies on respawn (expected)"', cpp(ui['applies_respawn'] + ui['expected'])),
    ('? "applies now" : row->applies == "respawn" ? "applies on respawn" :',
     f'? {lit("applies_now")} : row->applies == "respawn" ? {lit("applies_respawn")} :'),
    ('? "applies next mission" : "applies from the next boot";',
     f'? {lit("applies_mission")} : {lit("applies_boot")};'),
    ('when + " (expected)"', f'when + {lit("expected")}'),
])

edit('app_staging.cpp', [
    ('''if (dropped) Toast(std::to_string(dropped) + " pending change" + (dropped == 1 ? "" : "s") + " to its own round dropped: it fires " +
        RefLabel(row, value) + " now", PENDING);''',
     f'''if (dropped) Toast({join('drop_own', count='std::to_string(dropped)', name='RefLabel(row, value)')}, PENDING);'''),
    ('''        if (o.value == own || !Matches(filter, o.label + " " + o.group + " " + o.note)) continue;''',
     '''        if (o.value == own) continue;
        const std::string name = CatalogReferenceLabel(row->pick, o);
        const std::string note = CatalogReferenceNote(row->pick, o);
        const char* groupName = CatalogReferenceGroup(row->pick, o.group);
        if (!Matches(filter, name + " " + groupName + " " + note + " " + o.label + " " + o.group + " " + o.note)) continue;'''),
    ('''if (o.group != group) { group = o.group; out.push_back({true, 0, group}); }''',
     '''if (o.group != group) { group = o.group; out.push_back({true, 0, groupName}); }'''),
    ('{false, o.value, o.label, o.note, "", o.warnings}', '{false, o.value, name, note, "", o.warnings}'),
    ('''    std::string what = row->pick == "status" ? "applies" : row->pick == "explosion" ? "sets off" : "fires";
    std::string ownLabel = (row->pick == "projectile" ? "Own projectile: " : row->pick == "explosion" ? "Own explosion: " : "Own status: ") + RefLabel(row, own);
    if (Matches(filter, ownLabel)) out.push_back({false, own, ownLabel, "what it " + what + " in the game's own data"});
    if (row->pick != "projectile" && own != 0 && Matches(filter, row->pick == "status" ? "Empty" : "None"))
        out.push_back({false, 0, row->pick == "status" ? "Empty" : "None", row->pick == "status" ? "an empty slot" : "no explosion"});''',
     f'''    bool status = row->pick == "status", explosion = row->pick == "explosion";
    const char* prefix = status ? {lit('own_status')} : explosion ? {lit('own_explosion')} : {lit('own_projectile')};
    const char* originalPrefix = status ? "Own status: " : explosion ? "Own explosion: " : "Own projectile: ";
    const char* ownNote = status ? {lit('own_applies')} : explosion ? {lit('own_sets_off')} : {lit('own_fires')};
    std::string ownLabel = prefix + RefLabel(row, own);
    const Row::Option* original = g_catalog.Reference(row->pick, own);
    if (Matches(filter, ownLabel) || (original && Matches(filter, originalPrefix + original->label)))
        out.push_back({{false, own, ownLabel, ownNote}});
    const char* empty = status ? {lit('empty')} : {lit('none')};
    if ((status || explosion) && own != 0 && (Matches(filter, empty) || Matches(filter, status ? "Empty" : "None")))
        out.push_back({{false, 0, empty, status ? {lit('empty_slot')} : {lit('no_explosion')}}});'''),
    ('"Empty the later status slots first: the slots fill in order, from slot 1"', lit('empty_later')),
    ('Toast("Locked for now: " +', f'Toast({lit("locked")} +'),
])

edit('canvas.h', [
    ('    std::string Fit(', '    std::vector<std::string> Wrap(const std::string& text, float width, float size);\n    std::string Fit('),
])
edit('canvas.cpp', [
    ('std::string Canvas::Fit(', r'''std::vector<std::string> Canvas::Wrap(const std::string& text, float width, float size)
{
    std::vector<std::string> lines;
    float pixels;
    ImFont* font = FontFor(size, BODY, &pixels);
    const char* end = text.c_str() + text.size();
    const char* first = text.c_str();
    while (first < end)
    {
        const char* next = font->CalcWordWrapPositionA(pixels / font->FontSize, first, end, width * s);
        if (next == first)
        {
            ++next;
            while (next < end && ((unsigned char)*next & 0xC0) == 0x80) ++next;
        }
        lines.emplace_back(first, next);
        first = next;
        while (first < end && (*first == ' ' || *first == '\t' || *first == '\n')) ++first;
    }
    return lines;
}

std::string Canvas::Fit('''),
])

views = (editor / 'app_views.cpp').read_text(encoding='utf-8')
start = views.index('/* the highlighted option\'s warnings')
end = views.index('    else g_cv.Text(row->pick.empty()', start)
views = views[:start] + '''/* The highlighted option's complete warnings, above the keyboard hints. */
static std::vector<std::string> PickerWarningLines(float width)
{
    std::vector<std::string> lines;
    if (PickerHas(g_picker.index))
        for (const auto& id : g_picker.entries[g_picker.index].warnings)
            if (auto text = g_catalog.warnings.find(id); text != g_catalog.warnings.end())
                for (auto& line : g_cv.Wrap(WarningChip(id) + SEP + CatalogWarningText(id, text->second), width, SZ_TINY))
                    lines.push_back(std::move(line));
    return lines;
}

static void DrawPickerHint(const Row* row, float x, float y, float h)
{
''' + views[end:].replace('    else g_cv.Text(row->pick.empty()', '    g_cv.Text(row->pick.empty()', 1)
(editor / 'app_views.cpp').write_text(views, encoding='utf-8', newline='\n')
edit('app_views.cpp', [
    ('''    if (!row->note.empty()) g_cv.Text(CatalogRowNote(*row), x + 24, y + 52, T(SZ_SMALL, FAINT, ui::BODY, ui::LEFT, w - 48, 11));
    float sy = y + (row->note.empty() ? 46 : 66), sh = 30, sw = w - 48;''',
     '''    float sy = y + 46, sh = 30, sw = w - 48;
    if (!row->note.empty())
    {
        for (const auto& line : g_cv.Wrap(CatalogRowNote(*row), sw, SZ_SMALL))
        {
            g_cv.Text(line, x + 24, sy + 6, T(SZ_SMALL, FAINT, ui::BODY, ui::LEFT, sw, 11));
            sy += 16;
        }
        sy += 4;
    }
    const auto warnings = PickerWarningLines(sw);
    const float warningHeight = 16 * (float)warnings.size();'''),
    ('o.h = y + h - ly - 44;', 'o.h = y + h - ly - 44 - warningHeight;'),
    ('    DrawPickerHint(row, x, y, w, h);',
     '''    float warningY = y + h - 44 - warningHeight + 8;
    for (const auto& line : warnings)
    {
        g_cv.Text(line, x + 24, warningY, T(SZ_TINY, PENDING, ui::BODY, ui::LEFT, sw, 11));
        warningY += 16;
    }
    DrawPickerHint(row, x, y, h);'''),
])

check = build / 'browse-views/browse-trial-check-data.h'
with check.open('a', encoding='ascii', newline='\n') as output:
    for row in draft:
        label = swap_summary(row) if row['kind'] == 'no_swap' else row['translation']
        sample = f'{row["kind"]}_{row["context"]}_{row["value"]}'
        size = 12 if row['kind'] in ('note', 'warning', 'group') else 15
        body = row['kind'] != 'group'
        output.write(f'{{{cpp(sample)}, {cpp(label)}, {size}, {str(body).lower()}, 0}},\n')
    for key, value in ui.items():
        limit = 700 if key in ('edit_number', 'filter', 'field_keys') else 0
        body = key not in warning_keys + ['shared', 'unverified']
        size = 13 if body else 12
        output.write(f'{{"weapon_feedback_{key}", {cpp(value)}, {size}, {str(body).lower()}, {limit}}},\n')
    for name, value in field_labels.items():
        output.write(f'{{{cpp("borrowed_" + name)}, {cpp(value)}, 15, true, 0}},\n')
print(f'weapon feedback: {len(draft)} reference records and {len(ui)} UI strings')
