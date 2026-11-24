"""Collect same-build game text candidates for the three entity name work orders."""

import csv
import json
import re
from collections import defaultdict
from pathlib import Path


trial = Path(__file__).resolve().parent
build = trial.parent / 'build/editor-0.4.2'
catalog = build / 'inspection-sweep/run-views/catalog'
index = json.loads((build / 'game-text-index.json').read_text(encoding='utf-8-sig'))
terms = defaultdict(dict)
for sid, entries in index['us'].items():
    if sid not in index['sc']:
        continue
    _, english, asset = entries[-1]
    chinese = index['sc'][sid][-1][1]
    if chinese and chinese != english:
        terms[english.casefold()].setdefault((chinese, asset), []).append('0x' + sid)

with (trial / 'catalog-equipment-names-draft.csv').open(encoding='utf-8-sig', newline='') as file:
    equipment = {row['source']: row for row in csv.DictReader(file)}
orders = {
    'factions': ('terminids', 'automatons', 'illuminate'),
    'structures': ('structures',),
    'entities': ('entities',),
}
for batch, categories in orders.items():
    records = []
    for category in categories:
        filename = f'editor-catalog-{category}.json'
        objects = json.loads((catalog / filename).read_text(encoding='utf-8-sig'))['objects']
        for position, obj in enumerate(objects):
            source = obj['name']
            base, separator, variant = source.partition(' - ')
            candidates = {}
            for label, term in (('full', source), ('base', base if separator else ''), ('variant', variant)):
                matches = terms.get(term.casefold())
                if matches:
                    candidates[label] = [dict(translation=zh, asset=asset, ids=ids)
                                         for (zh, asset), ids in matches.items()]
            if base in equipment:
                candidates['equipment'] = {key: equipment[base][key] for key in ('id', 'translation', 'note')}
            records.append(dict(id=obj['id'], source=source, category=category, faction=obj.get('faction'),
                                locator=f'{filename}#/objects/{position}/name', candidates=candidates))
    if len(records) != len({record['id'] for record in records}):
        raise ValueError(f'{batch}: duplicate object ID')
    destination = build / f'catalog-entity-names-{batch}-candidates.json'
    destination.write_text(json.dumps(dict(gameBuild=index['gameBuild'], records=records),
                                      ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{batch}: {len(records)} objects, {sum(bool(row["candidates"]) for row in records)} with candidates')
    if batch == 'factions':
        continue

    entry_suffix = re.compile(r' - Entry ([0-9]+)$')
    groups = defaultdict(list)
    for record in records:
        key = entry_suffix.sub('', record['source'])
        groups[key].append(record)
    grouped = sorted(groups.items())
    for first in range(0, len(grouped), 110):
        number = first // 110 + 1
        filename = build / f'catalog-entity-names-{batch}-{number}-queue.tsv'
        with filename.open('w', encoding='utf-8-sig', newline='') as file:
            writer = csv.writer(file, delimiter='\t')
            writer.writerow(('source', 'example_id', 'faction', 'game_text_candidates'))
            for source, matching in grouped[first:first + 110]:
                record = matching[0]
                candidates = record['candidates']
                hints = []
                for field in ('full', 'base', 'variant'):
                    hints.extend(f'{field} {item["translation"]} {item["ids"][0]}'
                                 for item in candidates.get(field, []))
                if equipment_name := candidates.get('equipment'):
                    hints.append(f'装备译表：{equipment_name["translation"]} {equipment_name["note"]}')
                writer.writerow((source, record['id'], record['faction'], ' | '.join(hints)))
    print(f'{batch}: {len(grouped)} base labels, {(len(grouped) + 109) // 110} work orders')
