"""Build only the 806685d8 Editor UI revision from the reviewed original."""
import hashlib
import struct
from pathlib import Path


def build_editor(original, obj):
    image = bytearray(original.read_bytes())
    if hashlib.sha256(image).hexdigest() != "11dd4052a71e250c3d818097030d6da1934b0eabf803ac84e64a10137ad67021":
        raise ValueError("Wrong original Editor")
    for arrow in "↑→↓←":
        correct = arrow.encode()
        broken = correct.decode("latin1").encode() + b"\0"
        if image.count(broken) != 1:
            raise ValueError(arrow)
        image = image.replace(broken, correct.ljust(len(broken), b"\0"))

    # The two paths belong to the same EditKeys frame. The assembler resolves
    # the relative addresses against the reviewed 0.5 layout, with no imports.
    data = obj.read_bytes()
    size, pos = struct.unpack_from("<II", data, 36)
    code = data[pos:pos+size]
    if (data[20:25] != b".text" or data[52:54] != bytes(2) or len(code) != 188
            or code[137:144] != bytes.fromhex("488b059a550200")):
        raise ValueError("Unexpected editor-keys.obj layout")
    section = struct.unpack_from("<I", image, 60)[0] + 24 + 240
    if struct.unpack_from("<4I", image, section+8) != (1571638,4096,1571840,1024):
        raise ValueError("Unexpected Editor code section")
    end = 1024 + 1571638
    if image[end:end+size] != b"\xcc" * size:
        raise ValueError("Unexpected alignment padding")
    image[end:end+size] = code
    struct.pack_into("<I", image, section+8, 1571638+size)

    # The R6 keyboard handler leaves only 14 bytes of raw code padding.
    # Append a read/execute section without moving the original sections.
    arrows = obj.with_name("editor-arrows.obj").read_bytes()
    size, pos = struct.unpack_from("<II", arrows, 36)
    code = arrows[pos:pos+size]
    if arrows[20:25] != b".text" or arrows[52:54] != bytes(2) or len(code) != 448:
        raise ValueError("Unexpected editor-arrows.obj layout")
    pe = section - 264
    base = 0x1f8000
    header = section + 7*40
    if image[header:header+40] != bytes(40) or len(image) % 512:
        raise ValueError("Unexpected Editor section layout")
    struct.pack_into("<8sIIIIIIHHI", image, header, b".arrows", size, base,
                     512, len(image), 0, 0, 0, 0, 0x60000020)
    struct.pack_into("<H", image, pe+6, 8)
    struct.pack_into("<I", image, pe+28, 1571840+512)
    struct.pack_into("<I", image, pe+80, base+4096)
    image.extend(code.ljust(512, b"\xcc"))
    for site, target in [(0x119f34, 0x180b36), (0x11a3af, 0x180bbf),
                         (0x122f03, base), (0x1235e2, base+8), (0xcdbd6, base+16),
                         (0x1233db, base+24), (0x12242e, base+32), (0x122dfe, base+40)]:
        file_pos = site - 4096 + 1024
        image[file_pos:file_pos+5] = struct.pack("<Bi", 0xe9, target-site-5)
    return image


if __name__ == "__main__":
    build = Path(__file__).resolve().parents[2] / "build/editor-0.5.0-beta"
    (build / "editor-r7.dll").write_bytes(build_editor(build / "block-5/hellforge_editor.dll", build / "editor-keys.obj"))
