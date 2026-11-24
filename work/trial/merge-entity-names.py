"""Expand reviewed base labels to the original entity catalogue IDs."""

import argparse
import csv
import json
import re
from pathlib import Path


build = Path(__file__).resolve().parent.parent / 'build/editor-0.4.2'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('batch', choices=('structures', 'entities'))
stem = f'catalog-entity-names-{parser.parse_args().batch}'


def read_tsv(path):
    with path.open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file, delimiter='\t', strict=True))


def write_csv(path, rows):
    with path.open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


translated = {}
for queue in sorted(build.glob(f'{stem}-*-queue.tsv')):
    rows = read_tsv(queue)
    result = read_tsv(queue.with_name(queue.name.replace('-queue.tsv', '-translated.tsv')))
    if len(result) != len(rows) or {row['source'] for row in result} != {row['source'] for row in rows}:
        raise ValueError(f'{queue.name}: translated names do not match the work order')
    for row in result:
        if row['source'] in translated or not row['translation'] or row['translation'] != row['translation'].strip():
            raise ValueError(f'{queue.name}: invalid name for {row["source"]}')
        translated[row['source']] = row['translation'], row['note']

records = json.loads((build / f'{stem}-candidates.json').read_text(encoding='utf-8-sig'))['records']
source = [{key: row[key] for key in ('id', 'category', 'source', 'locator')} for row in records]
suffix = re.compile(r' - Entry ([0-9]+)$')
draft = []
aliases = set()
for row in source:
    entry = suffix.search(row['source'])
    base = row['source'][:entry.start()] if entry else row['source']
    translation, note = translated[base]
    if entry:
        translation += f' - 条目{entry[1]}'
    draft.append(dict(row, translation=translation, note=note))
    aliases.add(base)
if aliases != translated.keys():
    raise ValueError('Translated names are not the set of catalogue base labels')
write_csv(build / f'{stem}-source.csv', source)
write_csv(build / f'{stem}-merged.csv', draft)
print(f'{len(draft)} names expanded from {len(translated)} base labels')
