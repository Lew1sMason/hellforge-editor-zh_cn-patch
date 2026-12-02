"""Expand the reviewed spawning translation queue to catalogue records."""

import csv
from pathlib import Path


build = Path(__file__).resolve().parent.parent / 'build/editor-0.4.2'


def read(path, delimiter=','):
    with (build / path).open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file, delimiter=delimiter, strict=True))


def key(row):
    return row['kind'], row['source']


queue = read('catalog-spawning-queue.tsv', '\t')
translated = read('catalog-spawning-translated.tsv', '\t')
if ([key(row) for row in translated] != [key(row) for row in queue]
        or any(list(row) != ['kind', 'source', 'translation', 'note'] for row in translated)):
    raise ValueError('The translation does not match the spawning work order')
translations = {}
for row in translated:
    translation, note = row['translation'], row['note']
    if not translation or not note or translation != translation.strip() or '\n' in translation:
        raise ValueError(f'Invalid translation for {key(row)}')
    translations[key(row)] = translation, note


for kind, source_column, reused_file in (
    ('names', 'category', 'catalog-spawning-names-reused.csv'),
    ('fields', 'kind', 'catalog-spawning-fields-reused-reviewed-names.csv'),
):
    inventory = read(f'catalog-spawning-{kind}-source.csv')
    reuse = {row['id']: (row['translation'], row['note']) for row in read(reused_file)}
    merged = []
    for row in inventory:
        if row['id'] in reuse:
            translation, note = reuse[row['id']]
        else:
            translation, note = translations[row[source_column], row['source']]
        merged.append(dict(row, translation=translation, note=note))
    with (build / f'catalog-spawning-{kind}-merged.csv').open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, list(merged[0]))
        writer.writeheader()
        writer.writerows(merged)
    print(f'{kind}: {len(merged)} catalogue records, including {len(reuse)} reused')
