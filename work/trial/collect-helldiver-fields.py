"""Inventory catalogue fields and prepare the translation work order."""

import argparse
import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path


trial = Path(__file__).resolve().parent
build = trial.parent / 'build/editor-0.4.2'
catalog = build / 'inspection-sweep/run-views/catalog'
category_sets = {
    'helldiver': ('boosters', 'helldiver', 'perks', 'throwables'),
    'entity': ('terminids', 'automatons', 'illuminate', 'structures', 'entities'),
    'spawning': ('difficulty', 'rosters', 'compositions', 'demolition'),
    'effects': ('statuses', 'explosions', 'projectiles', 'damage'),
}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('batch', choices=category_sets, nargs='?', default='helldiver')
selection = parser.parse_args().batch
categories = category_sets[selection]
batch = f'catalog-{selection}-fields'


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file))


def write_csv(path, rows, columns):
    with path.open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, columns)
        writer.writeheader()
        writer.writerows(rows)


records = {}


def add(kind, source, context, locator):
    if not source:
        return
    key = kind, source, context
    if key not in records:
        digest = hashlib.sha256(repr(key).encode()).hexdigest()[:16]
        records[key] = dict(id='catalog_helldiver_' + digest, kind=kind, source=source,
                            lookup_context=context, locator=f'{filename}#/{locator}',
                            example_object=obj['id'], occurrences=0, priority='equipment',
                            categories=[], trial_candidate_id='', policy='')
    row = records[key]
    row['occurrences'] += 1
    if category not in row['categories']:
        row['categories'].append(category)


for category in categories:
    filename = f'editor-catalog-{category}.json'
    objects = json.loads((catalog / filename).read_text(encoding='utf-8-sig'))['objects']
    for i, obj in enumerate(objects):
        base = f'objects/{i}'
        add('object_detail', obj.get('detail'), obj['id'], base + '/detail')
        add('object_subtitle', obj.get('subtitle'), 'subtitle', base + '/subtitle')
        for j, group in enumerate(obj['page']):
            group_path = f'{base}/page/{j}'
            if not group['plain']:
                add('group_title', group['title'], group['key'], group_path + '/title')
            for k, part in enumerate(group['subs']):
                part_path = f'{group_path}/subs/{k}'
                if not (group['flat'] or group['plain'] or part['fold']):
                    add('subgroup_title', part['title'], part['key'], part_path + '/title')
                for l, row in enumerate(part['rows']):
                    row_path = f'{part_path}/rows/{l}'
                    unit = row.get('unit') or ''
                    context = row['key'] + '\t' + unit
                    add('field_label', row['label'], context, row_path + '/label')
                    add('row_note', row.get('note'), context, row_path + '/note')
                    if group['plain']:
                        add('row_prefix', group['prefix'], context, group_path + '/prefix')
                    elif part['fold']:
                        add('row_prefix', part['prefix'], context, part_path + '/prefix')
                    option_context = 'pod\t' + unit if row.get('choice') == 'pod' else context
                    for member in ('options', 'values'):
                        for n, option in enumerate(row.get(member) or []):
                            option_path = f'{row_path}/{member}/{n}'
                            for kind, field in (('choice_label', 'label'), ('choice_note', 'note'),
                                                ('choice_group', 'group')):
                                add(kind, option.get(field), option_context, option_path + '/' + field)

inventory = [dict(row, categories=';'.join(row['categories']))
             for _, row in sorted(records.items(), key=lambda item: (item[0][0], item[0][1].casefold(), item[0][2]))]
columns = list(inventory[0])
write_csv((trial if selection == 'helldiver' else build) / f'{batch}-source.csv', inventory, columns)

exact = defaultdict(dict)
shared_field = defaultdict(dict)
effect_fields = defaultdict(dict)


def effect_field_key(source, context):
    key, _, unit = context.partition('\t')
    return source, key.rsplit(':', 1)[-1].rsplit('.', 1)[-1], unit


earlier_batches = ['equipment', 'projectile', 'weapon-details', 'weapon-remaining',
                   'stratagem-fields', 'support-fields', 'vehicle-fields']
if selection != 'helldiver':
    earlier_batches.append('helldiver-fields')
if selection in ('spawning', 'effects'):
    earlier_batches.append('entity-fields')
for name in earlier_batches:
    path = trial / f'catalog-{name}-draft.csv'
    for row in read_csv(path):
        key = row['kind'], row['source'], row['lookup_context']
        note = f'沿用 {path.name} 的 {row["id"]}。{row["note"]}'
        exact[key][row['translation']] = note
        if row['kind'] in ('field_label', 'row_note'):
            shared_field[key[:2] + (key[2].rsplit(':', 1)[-1],)][row['translation']] = note
        if selection == 'effects' and row['kind'] == 'field_label':
            effect_fields[effect_field_key(row['source'], row['lookup_context'])][row['translation']] = note

tags = re.compile(r'<c=[^<>]+>|</c>', flags=re.IGNORECASE)


def unstyled(text):
    return ' '.join(tags.sub('', text).split())


index = json.loads((build / 'game-text-index.json').read_text(encoding='utf-8-sig'))
terms = defaultdict(dict)
for sid, entries in index['us'].items():
    if sid in index['sc']:
        _, english, asset = entries[-1]
        chinese = unstyled(index['sc'][sid][-1][1])
        if chinese and chinese != english:
            terms[unstyled(english).casefold()][chinese] = ('0x' + sid, asset)

reused = []
pending = []
hints = {}
names = {row['source']: (row['translation'], row['note'])
         for row in read_csv(trial / 'catalog-equipment-names-draft.csv')
         if row['category'] == 'perks'}
for row in inventory:
    kind, source, context = (row[key] for key in ('kind', 'source', 'lookup_context'))
    candidates = exact[kind, source, context]
    if not candidates and selection != 'helldiver' and kind in ('field_label', 'row_note'):
        candidates = shared_field[kind, source, context.rsplit(':', 1)[-1]]
    if not candidates and selection == 'effects' and kind == 'field_label':
        candidates = effect_fields[effect_field_key(source, context)]
    if len(candidates) == 1:
        translation, note = next(iter(candidates.items()))
        reused.append(dict(row, translation=translation, note=note))
        continue
    if kind == 'choice_label' and context.startswith('passives.') and source in names:
        translation, note = names[source]
        reused.append(dict(row, translation=translation, note=note))
        continue
    if kind == 'object_detail':
        segments = [source] if terms[unstyled(source).casefold()] else re.split(r'(?<=\.)\s+', source)
        matches = [terms[unstyled(segment).casefold()] for segment in segments]
        if all(len(match) == 1 for match in matches):
            selected = [next(iter(match.items())) for match in matches]
            translation = ''.join(zh for zh, _ in selected)
            if source.count('#BONUS') == translation.count('#BONUS'):
                note = '采用游戏简中说明 ' + '、'.join(item[0] for _, item in selected) + '，移除颜色标记。'
                reused.append(dict(row, translation=translation, note=note))
                continue
    else:
        segments = [source]
    pending.append(row)
    for segment in segments:
        matches = terms[unstyled(segment).casefold()]
        if matches:
            hints[segment] = [dict(translation=zh, id=sid, asset=asset)
                              for zh, (sid, asset) in matches.items()]

# Equivalent rows often differ only in their offsets. Keep every row ID in the work order.
groups = defaultdict(list)
for row in pending:
    groups[row['kind'], row['source']].append(
        [row['id'], row['lookup_context'], row['example_object'], row['locator']])
work_order = dict(gameBuild=index['gameBuild'], groups=[
    dict(kind=kind, source=source, rows=group) for (kind, source), group in groups.items()],
    gameText=hints)
(build / f'{batch}-work-order.json').write_text(
    json.dumps(work_order, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
write_csv(build / f'{batch}-reused.csv', reused, columns + ['translation', 'note'])
print(f'{len(inventory)} records, {sum(row["occurrences"] for row in inventory)} occurrences; '
      f'{len(reused)} reused, {len(pending)} pending in {len(groups)} groups')

if selection == 'effects':
    path = build / f'{batch}-queue.tsv'
    with path.open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.writer(file, delimiter='\t')
        writer.writerow(('kind', 'source', 'example_object', 'example_key', 'game_text_candidates'))
        for (kind, source), group in groups.items():
            _, key, obj, _ = group[0]
            candidates = ' | '.join(f'{term["translation"]} {term["id"]}' for term in hints.get(source, []))
            writer.writerow((kind, source, obj, key.replace('\t', ' / '), candidates))

if selection == 'entity':
    # Zone indices identify the same raw catalogue slots in each language.
    zone_suffix = re.compile(r'( #[0-9]+)? \(zone_[0-9]+\)$')
    grouped = defaultdict(list)
    mapping = []
    for (kind, source), matches in groups.items():
        suffix = zone_suffix.search(source) if kind == 'subgroup_title' else None
        original = source[:suffix.start()] if suffix else source
        grouped[kind, original].extend(matches)
        for row_id, _, _, _ in matches:
            mapping.append(dict(id=row_id, kind=kind, source=original, suffix=suffix[0] if suffix else ''))

    for part in ('labels', 'parts'):
        path = build / f'{batch}-{part}-queue.tsv'
        with path.open('w', encoding='utf-8-sig', newline='') as file:
            writer = csv.writer(file, delimiter='\t')
            writer.writerow(('kind', 'source', 'example_object', 'example_key', 'game_text_candidates'))
            for (kind, source), matches in grouped.items():
                if (kind == 'subgroup_title') != (part == 'parts'):
                    continue
                _, key, obj, _ = matches[0]
                candidates = ' | '.join(f'{term["translation"]} {term["id"]}' for term in hints.get(source, []))
                writer.writerow((kind, source, obj, key.replace('\t', ' / '), candidates))
        print(f'{part}: {path.stat().st_size} bytes')
    (build / f'{batch}-queue-map.json').write_text(
        json.dumps(mapping, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
