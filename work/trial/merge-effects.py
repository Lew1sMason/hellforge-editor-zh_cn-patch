"""Expand reviewed effects translations to their original catalogue records."""

import csv
import re
from pathlib import Path


build = Path(__file__).resolve().parent.parent / 'build/editor-0.4.2'


def read(filename, delimiter=','):
    with (build / filename).open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file, delimiter=delimiter, strict=True))


def reviewed(filename, queue, key):
    rows = read(filename, '\t')
    if (list(map(key, rows)) != list(map(key, queue))
            or any(not row['translation'].strip() or not row['note'].strip() for row in rows)):
        raise ValueError(f'{filename}: result does not match its work order')
    return {key(row): (row['translation'], row['note']) for row in rows}


def names_key(row):
    return row['category'], row['source']


def fields_key(row):
    return row['kind'], row['source']


name_queue = read('catalog-effects-names-queue.tsv', '\t')
name_translations = {}
for category, name in (('statuses', 'status'), ('explosions', 'explosion')):
    name_translations.update(reviewed(f'catalog-effects-{name}-translated.tsv',
                                      [row for row in name_queue if row['category'] == category], names_key))
field_translations = reviewed('catalog-effects-fields-translated.tsv',
                              read('catalog-effects-fields-queue.tsv', '\t'), fields_key)
suffix_pattern = re.compile(r' #[0-9]+$')

for section, translations, get_key in (
    ('names', name_translations, names_key), ('fields', field_translations, fields_key),
):
    stem = f'catalog-effects-{section}'
    source = read(f'{stem}-source.csv')
    reused = {row['id']: (row['translation'], row['note']) for row in read(f'{stem}-reused.csv')}
    merged = []
    for row in source:
        if row['id'] in reused:
            translation, note = reused[row['id']]
        else:
            category, name = get_key(row)
            suffix = suffix_pattern.search(name) if section == 'names' else None
            translation, note = translations[category, name[:suffix.start()] if suffix else name]
            if suffix:
                translation += suffix[0]
        merged.append(dict(row, translation=translation, note=note))
    with (build / f'{stem}-merged.csv').open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, list(merged[0]))
        writer.writeheader()
        writer.writerows(merged)
    print(f'{section}: {len(merged)} records, including {len(reused)} reused')
