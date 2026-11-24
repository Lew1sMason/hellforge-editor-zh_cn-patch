"""Inventory the equipment and Helldiver pages and prepare the translation work order."""

import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path


trial = Path(__file__).resolve().parent
build = trial.parent / 'build/editor-0.4.2'
catalog = build / 'inspection-sweep/run-views/catalog'
categories = ('boosters', 'helldiver', 'perks', 'throwables')
batch = 'catalog-helldiver-fields'


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file))


def write_csv(path, rows):
    with path.open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, list(rows[0]))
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
write_csv(trial / f'{batch}-source.csv', inventory)

exact = defaultdict(dict)
for name in ('equipment', 'projectile', 'weapon-details', 'weapon-remaining',
             'stratagem-fields', 'support-fields', 'vehicle-fields'):
    path = trial / f'catalog-{name}-draft.csv'
    for row in read_csv(path):
        key = row['kind'], row['source'], row['lookup_context']
        exact[key][row['translation']] = f'沿用 {path.name} 的 {row["id"]}。{row["note"]}'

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
write_csv(build / f'{batch}-reused.csv', reused)
print(f'{len(inventory)} records, {sum(row["occurrences"] for row in inventory)} occurrences; '
      f'{len(reused)} reused, {len(pending)} pending in {len(groups)} groups')
