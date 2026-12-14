"""Migrate reviewed 0.4 catalogue text into a cumulative 0.5 preview."""

import argparse
import runpy
from pathlib import Path


WEAPONS = runpy.run_path(str(Path(__file__).with_name("prepare-weapons.py")))
WEAPON_CATEGORIES = WEAPONS["CATEGORIES"]
BLOCKS = (
    ("offensive", "defensive", "support", "backpacks", "vehicles", "mission"),
    ("boosters", "helldiver", "perks"),
    ("terminids", "automatons", "illuminate", "structures", "entities"),
    ("difficulty", "rosters", "compositions", "demolition", "statuses"),
    ("explosions", "projectiles", "damage"),
)
FIELD_BATCHES = (
    "stratagem-fields", "support-fields", "vehicle-fields",
    "entity-fields", "spawning-fields", "effects-fields",
)
NAME_BATCHES = (
    "entity-names-factions", "entity-names-structures", "entity-names-entities",
    "spawning-names", "effects-names",
)
ADDITIONS = Path(__file__).with_name("catalog-additions.json")


class Catalogue(WEAPONS["Weapons"]):
    def __init__(self, through):
        super().__init__()
        self.categories = WEAPON_CATEGORIES + sum(BLOCKS[:through], ())
        self.additions = WEAPONS["read_json"](ADDITIONS) if through == len(BLOCKS) else {}
        self.object_count = 0
        self.field_count = 0
        self.review.update(WEAPONS["load_review"](
            self.categories, WEAPONS["FIELD_BATCHES"] + FIELD_BATCHES,
        ))
        for batch in NAME_BATCHES:
            for row in WEAPONS["read_csv"](f"catalog-{batch}"):
                if row["category"] in self.categories:
                    self.names[row["id"]] = row

    def apply(self, item, key, old_value, translation, kind, location):
        source = item.get(key)
        if source and (source != old_value or translation is None):
            reviewed = self.additions.get(kind, {}).get(source)
            if reviewed is None and kind == "reference_label":
                reviewed = self.additions.get("object_name", {}).get(source)
            if reviewed is not None:
                old_value = source
                translation = reviewed
        if translation and kind in ("object_name", "reference_label"):
            translation = translation.replace("超级地球武装部队", "S.E.A.F.")
        super().apply(item, key, old_value, translation, kind, location)

    def objects(self, category, data, previous):
        if self.additions:
            self.count_labels(data["objects"])
        if category in WEAPON_CATEGORIES:
            super().objects(category, data, previous)
            return

        old_objects = {obj["id"]: obj for obj in previous["objects"]}
        for obj in data["objects"]:
            ident = obj["id"]
            before = old_objects.get(ident, {})
            name = self.names.get(ident, {})
            source = obj["name"]
            name_copy = {"name": source}
            self.apply(name_copy, "name", before.get("name"), name.get("translation")
                       if name.get("source") == source else None, "object_name", ident)
            if name_copy["name"] != source:
                self.add_exact(source, name_copy["name"])

            subtitle = obj.get("subtitle")
            if category == "compositions" and subtitle == name.get("source"):
                self.apply(obj, "subtitle", name["source"], name["translation"],
                           "object_subtitle", ident)
            else:
                self.copy_text(category, obj, "subtitle", "object_subtitle", "subtitle",
                               before, ident, self.browse.get(("filter", subtitle)))
            self.copy_text(category, obj, "detail", "object_detail", ident, before, ident)
            warning = self.reference.get(("no_swap", category, ident))
            self.apply(obj, "notOffered", warning["source"] if warning else before.get("notOffered"),
                       warning["note"].removeprefix("简述：") if warning else None, "no_swap", ident)

            aliases = []
            if name_copy["name"] != source:
                aliases.append(name_copy["name"])
            if subtitle and obj["subtitle"] != subtitle:
                aliases.append(obj["subtitle"])
            if aliases:
                obj["search"] = " ".join((obj["search"].rstrip(), *aliases))
            self.fields(category, obj, before)

    def count_labels(self, objects):
        self.object_count += len(objects)
        for obj in objects:
            count = 0
            for page in obj["page"]:
                groups = page["subs"]
                group_count = len(groups)
                field_count = 0
                for group in groups:
                    rows = len(group["rows"])
                    field_count += rows
                    self.add_exact(f"{rows} fields", f"{rows} 个字段")
                self.add_exact(f"{field_count} fields", f"{field_count} 个字段")
                if group_count > 1:
                    self.add_exact(f"{group_count} parts · {field_count} fields",
                                   f"{group_count} 组 · {field_count} 个字段")
                count += field_count
            self.add_exact(f"{count} fields", f"{count} 个字段")
            self.field_count += count

    def index(self, index):
        super().index(index)
        for nav in index["categories"]:
            if nav["id"] not in self.categories or nav["id"] in WEAPON_CATEGORIES:
                continue
            pairs = [("nav", nav["label"]), ("nav_group", nav["group"])]
            pairs.extend(("filter", label) for label in nav.get("filters") or [])
            for pair in pairs:
                if pair in self.browse:
                    self.add_exact(pair[1], self.browse[pair])
        if self.additions:
            build = index["build"]
            self.add_exact(f"Game build {build}   {self.object_count} objects, {self.field_count} fields",
                           f"游戏版本 {build}   {self.object_count} 个对象，{self.field_count} 个字段")

    def word_list(self):
        if self.additions:
            for source, translation in self.additions["interface"].items():
                self.add_exact(source, translation)
            for table in ("views", "browse", "browse-detail"):
                for row in WEAPONS["read_csv"](table):
                    if table == "browse-detail" and row["kind"] != "ui":
                        continue
                    source = row["source"]
                    if source not in self.exact:
                        self.add_exact(source, row["translation"])
        return super().word_list()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, choices=range(1, len(BLOCKS) + 1), required=True,
                        help="last catalogue block to include")
    args = parser.parse_args()
    migration = Catalogue(args.through)
    output = WEAPONS["OUTPUT"].parent / f"block-{args.through}"
    WEAPONS["build_preview"](migration, output, migration.categories, 577)
    if args.through == len(BLOCKS):
        from inspection import prepare_inspection
        prepare_inspection(output, WEAPONS["BASE"])


if __name__ == "__main__":
    main()
