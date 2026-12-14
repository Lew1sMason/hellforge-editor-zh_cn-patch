"""Move reviewed 0.4 Weapons text into an isolated 0.5 preview."""

import argparse
import csv
import json
import runpy
import shutil
from collections import Counter, defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
TRIAL = HERE.parent
PILOT = runpy.run_path(str(HERE / "prepare-preview.py"))
WORK = PILOT["WORK"]
OLD = WORK / "build/editor-0.4.2/inspection-sweep/run-search-ime-glyphs/catalog"
BASE = PILOT["CATALOG"]
OUTPUT = WORK / "build/editor-0.5.0-beta/weapons"
CATEGORIES = ("primary", "secondary", "throwables")
FIELD_BATCHES = (
    "equipment", "projectile", "weapon-details", "weapon-remaining", "helldiver-fields",
)
AR2 = "weapons/AR-2 Coyote/"
NEW = HERE / "weapons-new.json"


def read_json(path):
    return json.loads(path.read_bytes())


def read_csv(name):
    with (TRIAL / f"{name}-draft.csv").open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def load_review(categories=CATEGORIES, batches=FIELD_BATCHES):
    result = {}
    for batch in batches:
        for row in read_csv(f"catalog-{batch}"):
            for category in set(row["categories"].split(";")).intersection(categories):
                key = category, row["kind"], row["lookup_context"], row["source"]
                if result.setdefault(key, row["translation"]) != row["translation"]:
                    raise ValueError(f"Conflicting reviewed text: {key}")
    return result


def row_key(row):
    return tuple(row.get(key) for key in ("key", "component", "type", "unit"))


def old_rows(obj):
    by_key = defaultdict(list)
    for page in obj.get("page", []):
        for part in page["subs"]:
            for row in part["rows"]:
                by_key[row_key(row)].append((page, part, row))
    return by_key


def write_json(path, value):
    path.write_bytes(json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))


class Weapons:
    def __init__(self, ar2_only=False):
        self.ar2_only = ar2_only
        self.new = read_json(NEW)
        self.new_count = 0
        self.review = load_review()
        self.names = {r["id"]: r for r in read_csv("catalog-equipment-names")}
        self.browse = {(r["kind"], r["source"]): r["translation"] for r in read_csv("browse-detail")}
        self.reference = {
            (r["kind"], r["context"], r["value"]): r for r in read_csv("catalog-reference")
        }
        self.exact = {}
        self.changed = Counter()
        self.retained = Counter()
        self.audit = []

    def add_exact(self, source, translated):
        if self.exact.setdefault(source, translated) != translated:
            raise ValueError(f"Conflicting TSV translations: {source}")

    def apply(self, item, key, old_value, translation, kind, location):
        source = item.get(key)
        if not source:
            return
        if source != old_value:
            status = "new-or-changed"
        elif translation is None:
            status = "no-reviewed-translation"
        elif translation == source:
            status = "reviewed-unchanged"
        else:
            status = "localized"
            item[key] = translation
            self.changed[kind] += 1
        if status != "localized":
            self.retained[kind, status] += 1
        self.audit.append((location, kind, source, item[key], status))

    def copy_text(self, category, item, key, kind, context, previous, location, fallback=None):
        source = item.get(key)
        translation = self.review.get((category, kind, context, source), fallback)
        self.apply(item, key, previous.get(key), translation, kind, location)

    def fields(self, category, obj, before):
        prior_pages = {page["key"]: page for page in before.get("page", [])}
        prior_rows = old_rows(before)
        for page in obj["page"]:
            old_page = prior_pages.get(page["key"], {})
            old_parts = {part["key"]: part for part in old_page.get("subs", [])}
            page_title = page["title"]
            path = f'{obj["id"]}/{page["key"]}'
            if not page["plain"]:
                self.copy_text(category, page, "title", "group_title", page["key"], old_page, path,
                               self.browse.get(("header", page.get("title"))))
            for part in page["subs"]:
                old_part = old_parts.get(part["key"], {})
                path = f'{obj["id"]}/{part["key"]}'
                if not (page["flat"] or page["plain"] or part["fold"]):
                    fallback = self.browse.get(("header", part.get("title")))
                    if part["title"] == page_title and page["title"] != page_title:
                        fallback = page["title"]
                    self.copy_text(category, part, "title", "subgroup_title", part["key"], old_part, path,
                                   fallback)
                for row in part["rows"]:
                    candidates = prior_rows[row_key(row)]
                    same_place = [entry for entry in candidates
                                  if entry[0]["key"] == page["key"] and entry[1]["key"] == part["key"]]
                    matching = [r for _, _, r in same_place or candidates
                                if r["label"] == row["label"]]
                    previous = matching[0] if len(matching) == 1 else {}
                    self.field(category, row, previous, f'{path}/{row["key"]}')
                    if previous.get("pick") and row.get("pick") == previous["pick"]:
                        if translated := self.exact.get(obj["name"]):
                            self.add_exact(f'{row["label"]} · {obj["name"]}',
                                           f'{row["label"]} · {translated}')
                    prefix_item, old_prefix = (page, old_page) if page["plain"] else (part, old_part)
                    if previous and (page["plain"] or part["fold"]):
                        context = row["key"] + "\t" + (previous.get("unit") or "")
                        self.copy_text(category, prefix_item, "prefix", "row_prefix", context,
                                       old_prefix, path, self.browse.get(("header", prefix_item.get("prefix"))))

    def new_field(self, row, path):
        """Fill a field that has no 0.4 predecessor from the reviewer's new sheet."""
        if self.ar2_only and not (path.startswith(AR2) and row.get("component") == "ProjectileSettings"):
            return False
        entry = self.new["fields"].get(row["label"])
        if not entry or row["key"] not in entry["keys"]:
            return False
        if row.get("unit") != entry["unit"] or (row.get("note") or None) not in (entry["notes"] or [None]):
            raise ValueError(f"Changed unit or description at {path}")
        translated = self.new["translations"]
        for key, kind in (("label", "field_label"), ("note", "row_note")):
            if source := row.get(key):
                self.apply(row, key, source, translated[source], kind, path)
        for option in row.get("values") or []:
            value = str(option["value"])
            source = entry["choices"][value]
            if option["label"] != source:
                raise ValueError(f"Changed choice at {path}/values/{value}")
            self.apply(option, "label", source, translated[source], "choice_label", f"{path}/values/{value}")
        self.new_count += 1
        return True

    def field(self, category, row, previous, path):
        if category in CATEGORIES and not previous and self.new_field(row, path):
            return
        context = row["key"] + "\t" + (row.get("unit") or "")
        self.copy_text(category, row, "label", "field_label", context, previous, path,
                       self.browse.get(("field", row["label"])))
        self.copy_text(category, row, "note", "row_note", context, previous, path)
        unit = row.get("unit")
        if unit in ("health/second", "/shot"):
            self.apply(row, "unit", previous.get("unit"),
                       {"health/second": "生命值/秒", "/shot": "/发"}[unit], "unit", path)
        option_context = "pod\t" + (unit or "") if row.get("choice") == "pod" else context
        for collection in ("options", "values"):
            options = {(o["value"], o.get("label")): o for o in previous.get(collection) or []}
            for option in row.get(collection) or []:
                old_option = options.get((option["value"], option.get("label")), {})
                for key in ("label", "group", "note"):
                    self.copy_text(category, option, key, f"choice_{key}", option_context, old_option,
                                   f'{path}/{collection}/{option["value"]}')

    def objects(self, category, data, previous):
        old_objects = {obj["id"]: obj for obj in previous["objects"]}
        for obj in data["objects"]:
            ident = obj["id"]
            before = old_objects.get(ident, {})
            name = self.names.get(ident)
            if name and obj["name"] == before.get("name") == name["source"]:
                self.add_exact(obj["name"], name["translation"])
                alias = name["translation"]
                category_name = {"primary": "主武器", "secondary": "副武器", "throwables": "投掷物"}[category]
                subtitle = obj.get("subtitle") or ""
                translated_subtitle = self.review.get((category, "object_subtitle", "subtitle", subtitle),
                                                      self.browse.get(("filter", subtitle), subtitle))
                obj["search"] = " ".join((obj["search"].rstrip(), alias, category_name, translated_subtitle)).rstrip()
                if subtitle and translated_subtitle != subtitle:
                    self.add_exact(subtitle, translated_subtitle)
                    nav = {"primary": "Primary", "secondary": "Secondary", "throwables": "Throwables"}[category]
                    self.add_exact(f"{nav}  ·  {subtitle}", f"{category_name} · {translated_subtitle}")
                    count = sum(len(part["rows"]) for page in obj["page"] for part in page["subs"])
                    self.add_exact(f"{subtitle}   {count} fields",
                                   f"{translated_subtitle}   {count} 个字段")
                self.changed["object_name"] += 1
                self.audit.append((ident, "object_name", obj["name"], alias, "localized"))
            else:
                self.audit.append((ident, "object_name", obj["name"], obj["name"], "new-or-changed"))
            no_swap = self.reference.get(("no_swap", category, ident))
            if no_swap:
                self.apply(obj, "notOffered", no_swap["source"],
                           no_swap["note"].removeprefix("简述："), "no_swap", ident)
            self.fields(category, obj, before)

    def index(self, index):
        for nav in index["categories"]:
            if nav["id"] in CATEGORIES:
                for kind, source in (("nav", nav["label"]), ("nav_group", nav["group"]),
                                     *(("filter", text) for text in nav.get("filters") or [])):
                    if (kind, source) in self.browse:
                        self.add_exact(source, self.browse[kind, source])
        for short, full in (
            ("Assault", "Assault Rifle"), ("Marksman", "Marksman Rifle"),
            ("SMG", "Submachine Gun"), ("Energy", "Energy-Based"), ("All", "All"),
        ):
            self.add_exact(short, self.browse["filter", full])
        for kind in ("projectile", "explosion", "status"):
            for ref in index["references"][kind]:
                value = str(ref["value"])
                original_label = ref["label"]
                for field in ("label", "note", "group"):
                    key = ref.get("group") if field == "group" else value
                    review = self.reference.get((field, kind, key), {})
                    self.apply(ref, field, review.get("source"), review.get("translation"),
                               f"reference_{field}", f"{kind}/{value}")
                if ref["label"] != original_label:
                    # The native picker searches the note as well as its display label.
                    ref["note"] = f'{ref["note"]} · {original_label}'
        warnings = index["references"]["warnings"]
        for key in warnings:
            review = self.reference.get(("warning", "warnings", key), {})
            self.apply(warnings, key, review.get("source"), review.get("translation"),
                       "reference_warning", f"warnings/{key}")

    def word_list(self):
        for line in (HERE / "zh-cn.tsv").read_text(encoding="utf-8-sig").splitlines()[1:]:
            source, translation = line.split("\t")
            if source != "Ergonomics":  # This label now uses the reviewed field's identity.
                self.add_exact(source, translation)
        for row in read_csv("browse-detail"):
            if row["kind"] == "ui" and row["source"] in ("Search   Ctrl+F", "No match", "Nothing here"):
                self.add_exact(row["source"], row["translation"])
        for row in read_csv("browse"):
            if row["source"] in ("RESET ITEM", "COLLAPSE ALL", "FIELD", "SOURCE"):
                self.add_exact(row["source"], row["translation"])
        for source, translated in (
            ("Search...", "搜索……"), ("CURRENT", "当前值"), ("CANCEL", "取消"),
            ("↑↓ select   Enter choose   Esc cancel", "↑↓ 选择   Enter 确认   Esc 取消"),
            ("↑↓ select   type to filter   Backspace erase   Enter choose   Esc cancel",
             "↑↓ 选择   输入以筛选   Backspace 删除   Enter 确认   Esc 取消"),
        ):
            self.add_exact(source, translated)
        source_ui = read_json(TRIAL / "weapon-feedback-source.json")
        translated_ui = read_json(TRIAL / "weapon-feedback-draft.json")
        for key in ("filter", "shared", "unverified", "unknown_range",
                    "choose_projectile", "choose_explosion", "choose_status",
                    "own_fires", "own_sets_off", "own_applies"):
            self.add_exact(source_ui[key], translated_ui[key])
        glyphs = "".join(sorted({
            char for _, _, _, shown, status in self.audit if status == "localized"
            for char in shown if 0xFF < ord(char) <= 0xFFFF
        }))
        lines = [f"{source}\t{translation}" for source, translation in sorted(self.exact.items())]
        return "\n".join(["[exact]", *lines, f"__weapons_catalogue_glyphs__\t{glyphs}", ""])


def build_preview(migration, output, categories, expected_new_fields):
    dll = PILOT["ORIGINAL"] / "hellforge_editor.dll"
    index = BASE / "editor-catalog.json"
    digest = PILOT["digest"]
    if digest(dll) != PILOT["DLL_SHA"] or digest(index) != PILOT["INDEX_SHA"]:
        raise SystemExit("The 0.5 Editor or catalogue differs from the reviewed baseline.")
    old_index = OLD / index.name
    if digest(old_index) != "caacf708df706c94e77c4fc9187d1baea9ad57ab72286bc993035d3edbb417c8":
        raise SystemExit("The 0.4 catalogue differs from the reviewed baseline.")
    data = read_json(index)
    preview = output / "catalog"
    translations = preview / "translations"
    translations.mkdir(parents=True, exist_ok=True)
    scope = {f"editor-catalog-{cat}.json": cat for cat in categories}
    for name in data["files"]:
        source = BASE / name
        if name in scope:
            part = read_json(source)
            if (part["format"], part["build"], part["schema"]) != (2, "25480438", PILOT["SCHEMA"]):
                raise SystemExit(f"Wrong catalogue version in {name}")
            migration.objects(scope[name], part, read_json(OLD / name))
            write_json(preview / name, part)
        else:
            shutil.copyfile(source, preview / name)
    if migration.new_count != expected_new_fields:
        raise ValueError(f"Unexpected new field count: {migration.new_count}")
    migration.index(data)
    write_json(preview / index.name, data)
    (translations / "zh-cn.tsv").write_bytes(migration.word_list().encode("utf-8"))
    for name in ("fs-sinclair.ttf", "fs-sinclair-medium.ttf", "game-icons.bin"):
        shutil.copyfile(BASE / name, preview / name)
    harness = WORK / "build/editor-0.4.2/inspection-sweep/inspect-overlay.exe"
    for binary in (dll, harness):
        target = output / binary.name
        if not target.exists() or digest(target) != digest(binary):
            shutil.copyfile(binary, target)
    shutil.copyfile(TRIAL / "open-inspection.bat", output / "open-inspection.bat")
    (preview / "editor-settings.json").write_bytes(b'{"language":"zh-cn"}\n')
    with (output / "migration.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("location", "kind", "source", "display", "status"))
        writer.writerows(migration.audit)
    print("Localized:", dict(sorted(migration.changed.items())))
    print("Retained:", dict(sorted(migration.retained.items())))
    print(output)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ar2-only", action="store_true",
                        help="use weapons-new.json only for AR-2 Coyote ProjectileSettings")
    options = parser.parse_args(argv)
    build_preview(Weapons(ar2_only=options.ar2_only), OUTPUT, CATEGORIES,
                  6 if options.ar2_only else 577)


if __name__ == "__main__":
    main()
