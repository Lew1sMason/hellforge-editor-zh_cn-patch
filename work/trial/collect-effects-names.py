"""Prepare status and effect names using the established selector translations."""

import csv
import json
import re
from collections import defaultdict
from pathlib import Path


trial = Path(__file__).resolve().parent
build = trial.parent / 'build/editor-0.4.2'
catalog = build / 'inspection-sweep/run-views/catalog'
batch = 'catalog-effects-names'


def write_table(filename, columns, rows, delimiter=','):
    with (build / filename).open('w', encoding='utf-8-sig', newline='') as output:
        writer = csv.DictWriter(output, columns, delimiter=delimiter)
        writer.writeheader()
        writer.writerows(rows)


reference_names = defaultdict(set)
with (trial / 'catalog-reference-draft.csv').open(encoding='utf-8-sig', newline='') as file:
    for row in csv.DictReader(file):
        if row['kind'] == 'label' and row['context'] in ('status', 'explosion'):
            reference_names[row['context'], row['source']].add(row['translation'])

inventory = []
reused = []
pending = {}
numbered = {'projectiles': ('Projectile', '投射物'), 'damage': ('Damage type', '伤害类型')}
selectors = {'statuses': 'status', 'explosions': 'explosion'}
suffix_pattern = re.compile(r' #[0-9]+$')
for category in ('statuses', 'explosions', 'projectiles', 'damage'):
    filename = f'editor-catalog-{category}.json'
    objects = json.loads((catalog / filename).read_text(encoding='utf-8-sig'))['objects']
    for index, obj in enumerate(objects):
        source = obj['name']
        row = dict(id=obj['id'], category=category, source=source, locator=f'{filename}#/objects/{index}/name')
        inventory.append(row)
        if category in numbered:
            raw, localized = numbered[category]
            number = obj['id'].rsplit('/', 1)[-1]
            if not number.isdecimal() or source != f'{raw} {number}':
                raise ValueError(f'Unexpected numbered label for {obj["id"]}')
            reused.append(dict(row, translation=f'{localized} {number}', note='保留原目录编号。'))
            continue
        suffix_match = suffix_pattern.search(source)
        base = source[:suffix_match.start()] if suffix_match else source
        suffix = suffix_match[0] if suffix_match else ''
        candidates = reference_names[selectors[category], source]
        if len(candidates) != 1 and suffix:
            candidates = {name + suffix for name in reference_names[selectors[category], base]}
        if len(candidates) == 1:
            reused.append(dict(row, translation=next(iter(candidates)), note='沿用对应效果选择器定稿译名。'))
        else:
            pending.setdefault((category, base), obj['id'])

columns = ['id', 'category', 'source', 'locator']
queue = [dict(category=category, source=source, example_id=example)
         for (category, source), example in pending.items()]
write_table(f'{batch}-source.csv', columns, inventory)
write_table(f'{batch}-reused.csv', columns + ['translation', 'note'], reused)
write_table(f'{batch}-queue.tsv', ['category', 'source', 'example_id'], queue, delimiter='\t')
print(f'{len(inventory)} catalogue names, {len(reused)} reused or numbered, {len(queue)} new groups')
