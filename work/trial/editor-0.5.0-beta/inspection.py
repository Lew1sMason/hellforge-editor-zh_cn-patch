"""Use native language lookup for the interactive 0.5 inspection window."""
import json
import shutil
from pathlib import Path

import runtime_text
import coverage05


def prepare_inspection(output, original):
    localized = output / "catalog"
    preview = output / "bilingual"
    english = output / "english"
    (preview / "translations").mkdir(parents=True, exist_ok=True)
    english.mkdir(exist_ok=True)
    tsv = Path("translations/zh-cn.tsv")
    lines = (localized / tsv).read_text(encoding="utf-8").splitlines()
    words = dict(line.split("\t") for line in lines[1:])

    def translate(source, display):
        # Native [exact] keys preserve trailing spaces. Keep homonyms distinct
        # without changing the visible English or any catalogue identifiers.
        while source in words and words[source] != display:
            source += " "
        words[source] = display
        return source

    def merge(source, display, field=None):
        if source == display:
            return source
        if isinstance(source, dict):
            return {k: merge(v, display[k], k) for k, v in source.items()}
        if isinstance(source, list):
            return [merge(a, b) for a, b in zip(source, display, strict=True)]
        if field == "search":
            return display
        if not isinstance(source, str) or not isinstance(display, str):
            raise ValueError((field, source, display))
        return translate(source, display)

    donor_fields, selectors = {}, {}
    index = "editor-catalog.json"
    for name in [index, *json.loads((original / index).read_bytes())["files"]]:
        shutil.copyfile(original / name, english / name)
        source = json.loads((original / name).read_bytes())
        display = json.loads((localized / name).read_bytes())
        for obj, zh in zip(source.get("objects", []), display.get("objects", []), strict=True):
            if obj.get("subtitle") and obj["subtitle"] != zh["subtitle"]:
                count = sum(len(group["rows"]) for page in obj["page"] for group in page["subs"])
                translate(f'{obj["subtitle"]}   {count} fields', f'{zh["subtitle"]}   {count} 个字段')
        data = merge(source, display)
        if name == index:
            references = data["references"]
        for obj, zh in zip(data.get("objects", []), display.get("objects", []), strict=True):
            runtime_text.collect_rows(words, obj, zh, donor_fields, selectors)
        (preview / name).write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    fragments = runtime_text.finish(words, references, donor_fields, selectors)
    coverage05.expand(preview, words)
    (preview / tsv).write_bytes(("[exact]\n" + "".join(f"{k}\t{v}\n" for k, v in words.items()) + fragments).encode())
    launcher = (Path(__file__).parents[1] / "open-inspection.bat").read_bytes()
    for target, language, script in [(preview, "zh-cn", "open-inspection"), (english, "en", "open-english")]:
        for name in ("fs-sinclair.ttf", "fs-sinclair-medium.ttf", "game-icons.bin"):
            shutil.copyfile(original / name, target / name)
        settings = target / "editor-settings.json"
        if not settings.exists():
            options = json.loads((localized / settings.name).read_bytes())
            options["language"] = language
            settings.write_text(json.dumps(options, ensure_ascii=False), encoding="utf-8")
        (output / (script + ".bat")).write_bytes(launcher.replace(b"dp0catalog", b"dp0" + target.name.encode())
                                                .replace(b"initial.bmp", (target.name + ".bmp").encode()))
