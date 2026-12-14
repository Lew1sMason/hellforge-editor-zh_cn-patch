"""Prepare two standalone Editor runs for the 0.5.0-beta translation pilot."""

import hashlib
import json
import shutil
from pathlib import Path


PILOT = Path(__file__).resolve().parent
WORK = PILOT.parents[1]
ORIGINAL = (
    WORK.parents[1] / "DS-TranslationWorkspace" / "HellForge-0.5.0-beta-workspace"
    / "app" / "bundled-mods" / "hellforge-editor"
)
CATALOG = Path("E:/HD2Modified/HellForge/mods/hellforge-editor")
OUTPUT = WORK / "build" / "editor-0.5.0-beta" / "pilot"
DLL_SHA = "11dd4052a71e250c3d818097030d6da1934b0eabf803ac84e64a10137ad67021"
INDEX_SHA = "1ded03a99d83cedc628de926a7c9182e0f698bc5068d1403ae697d2c7d9a47d8"
SCHEMA = "66B086922BEEFA6895B8C6689DB8922DC3DA8DB051A7906D4BA6F771BB0F838F"
SAMPLE = "weapons/AR-59 Suppressor"
PRIMARY = "editor-catalog-primary.json"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    dll = ORIGINAL / "hellforge_editor.dll"
    index = CATALOG / "editor-catalog.json"
    if digest(dll) != DLL_SHA or digest(index) != INDEX_SHA:
        raise SystemExit("Editor DLL or catalogue index differs from the pilot baseline.")
    catalogue = json.loads(index.read_bytes())
    for name in catalogue["files"]:
        part = json.loads((CATALOG / name).read_bytes())
        if (part["format"], part["build"], part["schema"]) != (2, "25480438", SCHEMA):
            raise SystemExit(f"Wrong catalogue version in {name}")

    raw = (CATALOG / PRIMARY).read_bytes().decode("utf-8")
    item = next(item for item in json.loads(raw)["objects"] if item["id"] == SAMPLE)
    search = item["search"]
    before = '"search":' + json.dumps(search, ensure_ascii=False)
    after = '"search":' + json.dumps(search + "消音器", ensure_ascii=False)
    if raw.count(before) != 1:
        raise SystemExit(f"Cannot uniquely locate the search field for {SAMPLE}.")

    harness = WORK / "build" / "editor-0.4.2" / "inspection-sweep" / "inspect-overlay.exe"
    for name in ("tsv-only", "with-alias"):
        run = OUTPUT / name
        translations = run / "translations"
        translations.mkdir(parents=True, exist_ok=True)
        for filename in [index.name, *catalogue["files"], "fs-sinclair.ttf",
                         "fs-sinclair-medium.ttf", "game-icons.bin"]:
            shutil.copyfile(CATALOG / filename, run / filename)
        for source in (dll, ORIGINAL / "hellforge-mod.json", harness):
            shutil.copyfile(source, run / source.name)
        shutil.copyfile(PILOT / "zh-cn.tsv", translations / "zh-cn.tsv")
        if name == "with-alias":
            (run / PRIMARY).write_bytes(raw.replace(before, after).encode("utf-8"))
        (run / "editor-settings.json").write_text(
            '{"language":"zh-cn"}\n', encoding="utf-8",
        )
        (run / "open-preview.bat").write_text(
            '@echo off\ncd /d "%~dp0"\n'
            'start "" "inspect-overlay.exe" "hellforge_editor.dll" "." "initial.bmp"\n',
            encoding="ascii",
        )
        print(run)


if __name__ == "__main__":
    main()
