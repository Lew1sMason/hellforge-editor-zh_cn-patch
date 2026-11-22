"""Join baseline catalogue objects with the same-build game text by string ID."""

import collections
import csv
import json
import sys
from pathlib import Path


trial = Path(__file__).parent
locale_path, catalogue, output = map(Path, sys.argv[1:])
locales = json.loads(locale_path.read_bytes())
build = locales['gameBuild']
by_name = collections.defaultdict(list)
for key, entries in locales['us'].items():
    _, english, en_asset = max(entries)
    chinese = locales['sc'].get(key)
    if en_asset.endswith('/7c7587b563f10985') and chinese:
        _, localized, zh_asset = max(chinese)
        if localized.strip():
            by_name[english.strip().casefold()].append(dict(
                stringId='0x' + key, en=english, zhCN=localized, enAsset=en_asset, zhAsset=zh_asset))

with (trial / 'catalog-equipment-names-draft.csv').open(encoding='utf-8-sig', newline='') as source:
    draft = list(csv.DictReader(source))

objects = {}
for category in dict.fromkeys(row['category'] for row in draft):
    path = catalogue / f'editor-catalog-{category}.json'
    data = json.loads(path.read_bytes())
    if data['build'] != build:
        raise ValueError(f'Unexpected build in {path.name}: {data["build"]}')
    objects.update((obj['id'], obj) for obj in data['objects'])

equipment = []
for row in draft:
    obj = objects[row['id']]
    name = row['source']
    if obj['name'] != name:
        raise ValueError(f'Name differs from the catalogue for {obj["id"]}')
    prefix, _, suffix = name.partition(' ')
    options = [name]
    if suffix and (any(char.isdigit() for char in prefix) or prefix == 'B/MD'):
        options.append(suffix)
    search, candidates = next(((option, by_name[option.casefold()]) for option in options
                               if option.casefold() in by_name), (None, []))
    normalized = {candidate['zhCN'].strip().casefold() for candidate in candidates}
    matched = min(candidates, key=lambda candidate: (candidate['en'].isupper(), candidate['stringId'])) if len(normalized) == 1 else None
    suggested = None if matched is None else (
        f'{prefix} {matched["zhCN"]}' if search == suffix else matched['zhCN'])
    equipment.append(dict(id=obj['id'], category=obj['category'], editorEnglish=name,
                          editorPreview=row['translation'], editorNameWithModel=suggested,
                          locator=row['locator'], fieldCount=sum(len(part['rows']) for group in obj['page']
                                                                for part in group['subs']),
                          nameString=matched, otherNameStrings=[c for c in candidates if c != matched]))

term_examples = [by_name[key] for key in ('ergonomics', 'recoil', 'vertical recoil')]
context_ids = ('0a6e780c', 'd8776d50')
gater = {f'0x{key}': {'en': max(locales['us'][key])[1], 'zhCN': max(locales['sc'][key])[1],
                     'zhAsset': max(locales['sc'][key])[2]} for key in context_ids}
field_examples = {}
for object_id, keys in [('weapons/AR-59 Suppressor', ('weapon.ergonomics', 'attack.primary.projectile')),
                        ('weapons/P-2 Peacemaker', ('ammunition.projectile',))]:
    obj = objects[object_id]
    field_examples[object_id] = [
        {key: value for key, value in row.items() if key in ('key', 'label', 'component', 'offset', 'unit', 'type', 'base', 'stat')}
        for group in obj['page'] for part in group['subs'] for row in part['rows'] if row['key'] in keys]

output.write_text(json.dumps(dict(gameBuild=build, matched=sum(r['nameString'] is not None for r in equipment),
                                  equipment=equipment, gameUiFieldTerms=term_examples,
                                  editorFieldExamples=field_examples, gaterMissionContext=gater),
                             ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
