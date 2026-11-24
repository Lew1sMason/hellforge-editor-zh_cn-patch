"""Expand the entity work orders and merge the results for independent review."""

import csv
import json
from pathlib import Path


build = Path(__file__).resolve().parent.parent / 'build/editor-0.4.2'
batch = 'catalog-entity-fields'


def rows(suffix, separator=','):
    extension = 'csv' if separator == ',' else 'tsv'
    with (build / f'{batch}-{suffix}.{extension}').open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file, delimiter=separator, strict=True))


def key(row):
    return row['kind'], row['source']


translation = {}
for part in ('labels', 'parts'):
    queue = rows(f'{part}-queue', '\t')
    result = rows(f'{part}-translated', '\t')
    if len(result) != len(queue) or {key(row) for row in result} != {key(row) for row in queue}:
        raise ValueError(f'{part}: translation entries do not match the work order')
    for row in result:
        text = row['translation']
        if not text or text != text.strip() or '\n' in text or '\r' in text:
            raise ValueError(f'{part}: invalid translation for {row["source"]}')
        translation[key(row)] = text, row['note']

inventory = rows('source')
reused = rows('reused')
by_id = {row['id']: (row['translation'], row['note']) for row in reused}
mapping = json.loads((build / f'{batch}-queue-map.json').read_text(encoding='utf-8-sig'))
for entry in mapping:
    row_id = entry['id']
    if row_id in by_id:
        raise ValueError(f'{row_id}: duplicate entity field')
    text, note = translation[key(entry)]
    by_id[row_id] = text + entry['suffix'], note

if by_id.keys() != {row['id'] for row in inventory}:
    raise ValueError('The combined translations do not match the source inventory')
draft = [dict(row, translation=by_id[row['id']][0], note=by_id[row['id']][1]) for row in inventory]
with (build / f'{batch}-merged.csv').open('w', encoding='utf-8-sig', newline='') as file:
    writer = csv.DictWriter(file, list(draft[0]))
    writer.writeheader()
    writer.writerows(draft)
print(f'{len(draft)} records merged, including {len(reused)} verified reuses')
