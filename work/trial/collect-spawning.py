"""Reuse reviewed entity names and prepare the remaining spawning translations."""

import csv
import json
import re
from collections import defaultdict
from pathlib import Path


trial = Path(__file__).resolve().parent
build = trial.parent / 'build/editor-0.4.2'
catalog = build / 'inspection-sweep/run-views/catalog'


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file))


def write_table(path, columns, rows, delimiter=','):
    with path.open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, columns, delimiter=delimiter)
        writer.writeheader()
        writer.writerows(rows)


def distinct_names(rows, base=False):
    choices = defaultdict(set)
    for row in rows:
        source, translation = row['source'], row['translation']
        if base:
            source = source.split(' - ', 1)[0]
            translation = translation.split(' - ', 1)[0]
        choices[source].add(translation)
    return {source: next(iter(values)) for source, values in choices.items() if len(values) == 1}


entity_rows = [
    row
    for part in ('factions', 'structures', 'entities')
    for row in read_csv(trial / f'catalog-entity-names-{part}-draft.csv')
]
entity_names = distinct_names(entity_rows)
entity_bases = distinct_names(entity_rows, base=True)
factions = {'Terminids': '终结族', 'Automatons': '机器人', 'Illuminate': '光能者'}
game_text = json.loads((build / 'game-text-index.json').read_text(encoding='utf-8-sig'))
difficulty_text = {
    english.casefold(): (game_text['sc'][sid][-1][1], sid)
    for sid, entries in game_text['us'].items()
    for _, english, asset in entries[-1:]
    if asset.endswith('/650f129823bb54f8') and sid in game_text['sc']
}


def entity_name(source):
    if source in entity_names:
        return entity_names[source]
    base, _, suffix = source.partition(' - ')
    if base in entity_bases:
        variants = {'Unnamed Entity': ' - 未命名实体', 'Entry entity': ' - 条目 entity', '': ''}
        if suffix in variants:
            return entity_bases[base] + variants[suffix]
    return None


def spawning_name(kind, source):
    if kind == 'rosters':
        return entity_name(source)
    if kind == 'compositions':
        match = re.fullmatch(r'(Terminids|Automatons|Illuminate) · Family ([0-9]+) · Row ([0-9]+)', source)
        if match:
            return f'{factions[match[1]]} · 系列 {match[2]} · 第 {match[3]} 行'
    return None


def spawning_field(kind, source):
    if kind == 'object_subtitle':
        if source in factions:
            return factions[source]
        match = re.fullmatch(r'(Terminids|Automatons|Illuminate|Alternate [0-9]+) · Row ([0-9]+)', source)
        if match:
            prefix = factions.get(match[1], match[1].replace('Alternate ', '备用 '))
            return f'{prefix} · 第 {match[2]} 行'
    if kind in ('group_title', 'row_prefix'):
        match = re.fullmatch(r'Group ([0-9]+) · (.+)', source)
        if match:
            members = [entity_name(name) for name in match[2].split(', ')]
            if all(members):
                return f'第 {match[1]} 组 · ' + '、'.join(members)
    return None


name_columns = ['id', 'category', 'source', 'locator']
translation_columns = ['translation', 'note']
work_order = json.loads((build / 'catalog-spawning-fields-work-order.json').read_text(encoding='utf-8'))
fields = read_csv(build / 'catalog-spawning-fields-source.csv')
names = []
reused_names = []
pending = {}
for category in ('difficulty', 'rosters', 'compositions', 'demolition'):
    filename = f'editor-catalog-{category}.json'
    objects = json.loads((catalog / filename).read_text(encoding='utf-8-sig'))['objects']
    for position, obj in enumerate(objects):
        source = obj['name']
        row = dict(id=obj['id'], category=category, source=source, locator=f'{filename}#/objects/{position}/name')
        names.append(row)
        translation = spawning_name(category, source)
        if category == 'difficulty':
            prefix, _, label = source.partition(' · ')
            if label.casefold() in difficulty_text:
                name, sid = difficulty_text[label.casefold()]
                reused_names.append(dict(row, translation=f'{prefix} · {name}',
                                         note=f'采用同版本难度名称 0x{sid}，保留目录难度档。'))
                continue
        if translation:
            note = '沿用板块 2 实体定稿名。' if category == 'rosters' else '沿用阵营名，保留系列和目录行号。'
            reused_names.append(dict(row, translation=translation, note=note))
        else:
            pending.setdefault((category, source), row['id'])

reused_fields = read_csv(build / 'catalog-spawning-fields-reused.csv')
reused_ids = {row['id'] for row in reused_fields}
for row in fields:
    if row['id'] in reused_ids:
        continue
    kind, source = row['kind'], row['source']
    translation = spawning_field(kind, source)
    if translation:
        reused_fields.append(dict(row, translation=translation, note='沿用板块 2 实体及阵营名称，保留组号和引用顺序。'))
    else:
        pending.setdefault((kind, source), row['example_object'])

queue_columns = ['kind', 'source', 'example_id', 'game_text_candidates']
queue = [
    dict(kind=kind, source=source, example_id=example,
         game_text_candidates=' | '.join(f'{term["translation"]} {term["id"]}'
                                         for term in work_order['gameText'].get(source, [])))
    for (kind, source), example in pending.items()
]
write_table(build / 'catalog-spawning-names-source.csv', name_columns, names)
write_table(build / 'catalog-spawning-names-reused.csv', name_columns + translation_columns, reused_names)
write_table(build / 'catalog-spawning-fields-reused-reviewed-names.csv',
            list(fields[0]) + translation_columns, reused_fields)
write_table(build / 'catalog-spawning-queue.tsv', queue_columns, queue, delimiter='\t')
print(f'Names: {len(reused_names)}/{len(names)} reused; fields: {len(reused_fields)}/{len(fields)} reused; '
      f'{len(queue)} groups to translate')
