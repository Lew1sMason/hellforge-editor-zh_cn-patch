"""Merge the translation work order with the verified reuse table for review."""

import csv
import json
from pathlib import Path


trial = Path(__file__).resolve().parent
build = trial.parent / 'build/editor-0.4.2'
batch = 'catalog-helldiver-fields'


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file))


source = read_csv(trial / f'{batch}-source.csv')
reused = read_csv(build / f'{batch}-reused.csv')
translations = json.loads((build / f'{batch}-translated.json').read_text(encoding='utf-8-sig'))
by_id = {row['id']: (row['translation'], row['note']) for row in reused}
for entry in translations:
    if not entry['ids']:
        raise ValueError('A translation group is missing its source IDs')
    for row_id in entry['ids']:
        if row_id in by_id:
            raise ValueError(f'{row_id}: duplicate or previously reused translation')
        by_id[row_id] = entry['translation'], entry['note']

if by_id.keys() != {row['id'] for row in source}:
    raise ValueError('The translation work order does not match the source inventory')
draft = []
for row in source:
    text, note = by_id[row['id']]
    if not text.strip() or text != text.strip() or '\n' in text or '\r' in text:
        raise ValueError(f'{row["id"]}: invalid translation text')
    if row['source'].count('#BONUS') != text.count('#BONUS'):
        raise ValueError(f'{row["id"]}: #BONUS placeholder count does not match the source')
    draft.append(dict(row, translation=text, note=note))

with (build / f'{batch}-merged.csv').open('w', encoding='utf-8-sig', newline='') as file:
    writer = csv.DictWriter(file, list(draft[0]))
    writer.writeheader()
    writer.writerows(draft)
print(f'{len(draft)} records merged, including {len(reused)} verified reuses')
