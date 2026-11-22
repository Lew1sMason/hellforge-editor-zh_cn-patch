"""Read US English and Simplified Chinese text from the local slim game data.

Usage: python read-game-text.py <game-data> <scratch-json>
DSAR/DSAA and Stingray string layouts: https://github.com/xypwn/filediver/tree/master/stingray
Only the known text archive and its patches are inspected.
"""

import bisect
import collections
import functools
import json
import re
import struct
import sys
from pathlib import Path

data = Path(sys.argv[1])
read_bytes = 0

def read(path, offset, size):
    global read_bytes
    read_bytes += size
    if read_bytes > 128 * 1024**2:
        raise ValueError('Reached 128 MiB read limit')
    with path.open('rb') as file:
        file.seek(offset)
        return file.read(size)

def murmur_short(text):
    value = text.encode('ascii')
    multiplier = 0xc6a4a7935bd1e995
    mask = (1 << 64) - 1
    h = ((len(value) * multiplier & mask) ^ int.from_bytes(value, 'little')) * multiplier & mask
    h = ((h ^ (h >> 47)) * multiplier) & mask
    return h ^ (h >> 47)

def decompress(raw, expected):
    cursor = 0
    out = bytearray()
    def length(value):
        nonlocal cursor
        if value == 15:
            while raw[cursor] == 255:
                value += 255
                cursor += 1
            value += raw[cursor]
            cursor += 1
        return value
    while cursor < len(raw):
        token = raw[cursor]
        cursor += 1
        count = length(token >> 4)
        out.extend(raw[cursor:cursor + count])
        cursor += count
        if cursor == len(raw):
            break
        distance = struct.unpack_from('<H', raw, cursor)[0]
        cursor += 2
        count = length(token & 15) + 4
        if not 0 < distance <= len(out) or len(out) + count > expected:
            raise ValueError('Invalid LZ4 match')
        pattern = out[-distance:]
        out.extend((pattern * ((count + distance - 1) // distance))[:count])
    if len(out) != expected:
        raise ValueError('Invalid decompressed size')
    return bytes(out)

class Bundle:
    def __init__(self, path):
        self.path = path
        magic, n, _, self.size = struct.unpack('<4s4xIIQ8x', read(path, 0, 32))
        if magic != b'DSAR':
            raise ValueError(f'Invalid bundle {path.name}')
        self.chunks = list(struct.iter_unpack('<QQIIB7x', read(path, 32, n * 32)))
        self.offsets = [chunk[0] for chunk in self.chunks]

    @functools.lru_cache(maxsize=24)
    def chunk(self, i):
        _, offset, size, stored, kind = self.chunks[i]
        raw = read(self.path, offset, stored)
        if kind == 0:
            return raw
        if kind != 3:
            raise ValueError(f'Unknown compression method {kind}')
        return decompress(raw, size)

    def get(self, offset, count):
        out = bytearray()
        i = bisect.bisect_right(self.offsets, offset) - 1
        while len(out) < count:
            start = max(0, offset - self.offsets[i])
            out.extend(self.chunk(i)[start:start + count - len(out)])
            i += 1
        return out

def cstring(buf, pos):
    return buf[pos:buf.index(0, pos)].decode('utf-8')

directory = Bundle(data / 'bundles.nxa')
index = directory.get(0, directory.size)
magic, bundle_count, archive_count = struct.unpack_from('<4s8xII4x', index)
assert magic == b'DSAA'
archives = list(struct.iter_unpack('<QIIQ', index[24:24+archive_count*24]))
bundle_names = [cstring(index, entry[0]) for entry in struct.iter_unpack('<I', index[24+archive_count*24:24+archive_count*24+bundle_count*4])]

@functools.cache
def open_bundle(i):
    return Bundle(data / bundle_names[i])

def archived(size, index_offset, count):
    entries = list(struct.iter_unpack('<I4xI3xB', index[index_offset:index_offset+16*count]))
    archive_offsets = [entry[0] for entry in entries] + [size]
    def get(offset, count):
        out = bytearray()
        i = bisect.bisect_right(archive_offsets, offset) - 1
        while count:
            start, bundle_offset, bundle_idx = entries[i]
            length = min(count, archive_offsets[i+1] - offset)
            out.extend(open_bundle(bundle_idx).get(bundle_offset + offset - start, length))
            i += 1
            offset += length
            count -= length
        return out
    return get

string_type = murmur_short('strings')
tables = collections.defaultdict(list)
languages = {0x03f97b57: "us", 0x5942ccf7: "sc"}
text_archive = "9ba626afa44a3aa3"

def scan(get, source, priority):
    marker, types, files = struct.unpack('<4sII', get(0, 12))
    if marker != b'\x11\0\0\xf0':
        raise ValueError(f'Invalid archive {source}')
    typetable = get(72, types*32) if types else b''
    if not any(typ[0] == string_type for typ in struct.iter_unpack('<8xQ16x', typetable)):
        return
    for name, typ, offset, size in struct.iter_unpack('<QQQ32xI20x', get(72+types*32, files*80)):
        if typ != string_type or size < 16:
            continue
        _, _, count, language = struct.unpack('<4sIII', get(offset, 16))
        if not count or language not in languages:
            continue
        asset = get(offset, size)
        source_id = f'{source}/{name:016x}'
        print(source_id, languages[language], count, size)
        ids = struct.unpack_from(f'<{count}I', asset, 16)
        offsets = struct.unpack_from(f'<{count}I', asset, 16+count*4)
        for sid, location in zip(ids, offsets, strict=True):
            tables[languages[language], sid].append((priority, cstring(asset, location), source_id))

base = next((size, count, entry_offset) for size, name_offset, count, entry_offset in archives
            if cstring(index, name_offset) == text_archive)
size, count, entry_offset = base
scan(archived(size, entry_offset, count), text_archive, 0)
for path in sorted(data.glob(f'{text_archive}.patch_*')):
    match = re.fullmatch(r'.*[.]patch_(\d+)', path.name)
    if match:
        scan(lambda offset, length: read(path, offset, length), path.name, int(match[1]) + 1)

print('bytes', read_bytes, 'entries per language', collections.Counter(lang for lang, _ in tables))
target = Path(sys.argv[2])
strings = {lang: {f'{sid:08x}': rows for (table_language, sid), rows in tables.items() if table_language == lang}
           for lang in languages.values()}
manifest = data.parent.parent / 'hellforge-install.json'
if manifest.is_file():
    strings['gameBuild'] = str(json.loads(manifest.read_bytes())['buildId'])
target.write_text(json.dumps(strings, ensure_ascii=False), encoding='utf-8')
