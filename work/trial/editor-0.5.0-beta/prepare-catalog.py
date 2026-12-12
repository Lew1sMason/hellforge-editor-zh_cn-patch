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


class Catalogue(WEAPONS["Weapons"]):
    def __init__(self, through):
        super().__init__()
        self.categories = WEAPON_CATEGORIES + sum(BLOCKS[:through], ())
        self.review.update(WEAPONS["load_review"](
            self.categories, WEAPONS["FIELD_BATCHES"] + FIELD_BATCHES,
        ))
        for batch in NAME_BATCHES:
            for row in WEAPONS["read_csv"](f"catalog-{batch}"):
                if row["category"] in self.categories:
                    self.names[row["id"]] = row

    def objects(self, category, data, previous):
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
            self.copy_text(category, obj, "subtitle", "object_subtitle", "subtitle",
                           before, ident, self.browse.get(("filter", subtitle)))
            self.copy_text(category, obj, "detail", "object_detail", ident, before, ident)
            warning = self.reference.get(("no_swap", category, ident), {})
            self.apply(obj, "notOffered", warning.get("source"),
                       warning.get("note", "").removeprefix("简述："), "no_swap", ident)
            if warning and not warning.get("note"):
                raise ValueError(f"Missing reviewed warning at {ident}")

            aliases = []
            if name_copy["name"] != source:
                aliases.append(name_copy["name"])
            if subtitle and obj["subtitle"] != subtitle:
                aliases.append(obj["subtitle"])
            if aliases:
                obj["search"] = " ".join((obj["search"].rstrip(), *aliases))
            self.fields(category, obj, before)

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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, choices=range(1, len(BLOCKS) + 1), required=True,
                        help="last catalogue block to include")
    args = parser.parse_args()
    migration = Catalogue(args.through)
    output = WEAPONS["OUTPUT"].parent / f"block-{args.through}"
    WEAPONS["build_preview"](migration, output, migration.categories, 577)


if __name__ == "__main__":
    main()
