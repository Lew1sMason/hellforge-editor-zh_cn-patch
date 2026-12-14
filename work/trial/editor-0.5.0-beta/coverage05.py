"""Audit the bilingual catalogue and cover the editor's composed display strings."""
import collections
import json
import re

UNITS = {
    "mag": "弹匣", "rnd": "发", "charge/second": "充能/秒", "enum": "枚举",
    "beams": "束", "boxes": "箱", "fraction": "比例", "reinforcements": "增援次数",
    "samples": "样本", "probability": "概率", "stims": "治疗剂", "ergonomics": "人体工学",
    "per second": "每秒", "reloads": "装填次数", "m/s2": "m/s²",
}
SYMBOLS = {"hp", "AP", "m/s", "g", "m", "m/s²", "°/s", "°/s²", "s", "kg", "mrad", "rpm", "°", "×"}
UI = {
    "unlimited (-1 or 0), or 1 to 100": "0 或 -1 表示无限，限次填 1 至 100",
    "applies next mission (expected)": "预计下次任务生效",
    "applies from the next boot (expected)": "预计下次启动生效",
    "applies now": "立即生效", "applies now (expected)": "预计立即生效",
    "applies on respawn (expected)": "预计重生时生效", "applies next mission": "下次任务生效",
    "applies from the next boot": "下次启动生效", "no published range, whole numbers": "范围未公布，仅限整数",
    "Whole numbers only.": "仅限整数。", "Enter a number.": "请输入数字。",
    "Must not be negative.": "不能为负数。", "Number is too large.": "数值过大。",
    "At most 10 directions.": "最多输入 10 个方向。", "Allowed range: 0 to 255.": "允许范围为 0 至 255。",
    "HellForge refused the swap": "HellForge 拒绝了替换", "HellForge refused the copy": "HellForge 拒绝了复制",
    "HellForge refused it": "HellForge 拒绝了此更改", "Enter picks a status effect": "按 Enter 选择状态效果",
    "Enter picks an explosion": "按 Enter 选择爆炸", "Enter picks a projectile": "按 Enter 选择投射物",
    "Empty the later status slots first: the slots fill in order, from slot 1": "请先清空后面的状态槽。状态从第 1 槽起依次填入。",
    "No errors: every value the editor applied was accepted.": "没有错误，编辑器应用的所有数值均已接受。",
    "No editor changes. Edit a field in Browse, then Apply.": "暂无更改。请在浏览页修改字段，然后应用。",
    "Nothing to save: no change is saved yet": "没有可保存的更改", "RESET ALL": "全部重置",
    "Select a category and an object": "请选择类别和对象", "not one of its values": "不在可选值内",
    "unlimited uses are not offered here": "此处不支持无限使用", "an empty slot": "空槽位",
    "no explosion": "无爆炸", "not a number": "不是数字", "not a list": "不是列表",
    "not a value of this kind": "数值类型不符", "not a status id": "无效的状态 ID",
    "not a catalogued explosion": "目录中没有此爆炸", "an explosion this slot does not offer": "此槽位不支持该爆炸",
    "not a projectile donor HellForge knows": "HellForge 无法识别此投射物来源",
    "1 field was refused": "1 个字段被拒绝", "Nothing to reset: no refused field is saved in Local Stats": "本地属性中没有需要重置的被拒字段",
    "Two rates of fire are the same, so a press may seem to do nothing": "两个射速相同，按键后可能看不出变化",
    "Both of the weapon's inputs are in use, so its other rates of fire can't be selected": "两个输入均已占用，无法选择其他射速",
    "On the ship": "在舰上", "On a mission": "任务中", "on a mission": "任务中",
    "DOWNLOAD AND RESTART": "下载并重启", "APPLY AND JOIN": "应用并加入", "RESTART TO JOIN": "重启并加入",
    "TRUST THIS MOD?": "信任此模组？", "QUICK PLAY": "快速加入", "FINDING A LOBBY...": "正在寻找大厅……",
    "Ready to join": "可以加入", "Can't join": "无法加入", "Needs mods": "需要模组",
    "Steam friend": "Steam 好友", "Not known": "未知", "Blocked mod": "已屏蔽的模组",
    "Host must update": "房主需要更新", "Update HellForge": "更新 HellForge", "Needs sandbox": "需要沙盒",
    "Needs your trust": "需要你确认信任", "The host's mods are not listed.": "未列出房主的模组。",
}


def expand(folder, words):
    groups = collections.defaultdict(set)
    refs = json.loads((folder / "editor-catalog.json").read_bytes())["references"]
    stats = collections.Counter()
    static = collections.defaultdict(collections.Counter)
    headers = set()
    labels = collections.defaultdict(set)

    def check(kind, text):
        if text:
            static[kind][text] += 1

    for path in sorted(folder.glob("editor-catalog-*.json")):
        category = path.stem.removeprefix("editor-catalog-")
        stats["shards"] += 1
        for obj in json.loads(path.read_bytes())["objects"]:
            stats["objects"] += 1
            for key in ("name", "subtitle", "detail", "notOffered"):
                check("objects", obj.get(key))
            count = 0
            for page in obj["page"]:
                if not page["plain"]:
                    check("groups", page["title"])
                for group in page["subs"]:
                    if not (page["flat"] or page["plain"] or group["fold"]):
                        check("groups", group["title"])
                    prefix = (page if page["plain"] else group).get("prefix")
                    for row in group["rows"]:
                        count += 1
                        label = row["label"]
                        check("labels", label)
                        check("notes", row.get("note"))
                        check("units", row.get("unit"))
                        if prefix and (page["plain"] or group["fold"]):
                            check("joined", f"{prefix} · {label}")
                        for choice in (row.get("options") or []) + (row.get("values") or []):
                            for key in ("label", "note", "group"):
                                check("options", choice.get(key))
                        labels[category].add(label)
            headers.add((obj.get("subtitle") or "", count))
            stats["rows"] += count

    additions = {}
    def add(kind, key, zh):
        groups[kind].add(key)
        additions[key] = zh

    for key, zh in {**UI, **UNITS}.items():
        add("interface", key, zh)
    for kind in ("projectile", "explosion", "explosion_names", "status"):
        for ref in refs[kind]:
            name = ref["label"]
            shown = words[name]
            for key in ("label", "group", "note"):
                if kind != "explosion_names" or key == "label":
                    check("references", ref.get(key))
            if ref.get("group") and ref.get("note"):
                note = words[ref["note"]].removesuffix(" · " + name)
                add("reference_info", f'{ref["group"]}: {ref["note"]}', f'{words[ref["group"]]}：{note}')
            category = {"status": "statuses", "projectile": "projectiles"}.get(kind, "explosions")
            for label in sorted(labels[category]):
                add(category, f"{name} · {label}", f"{shown} · {words[label]}")
    for title, count in sorted(headers):
        base = (title + "   " if title else "") + f"{count} fields"
        zh = (words[title] + "   " if title else "") + f"{count} 个字段"
        add("headers", base, zh)
        for n in range(1, count + 1):
            add("edited", f"{base}   {n} edited", f"{zh}   已更改 {n} 项")

    def missing(table, key):
        return table.get(key, key) not in SYMBOLS and not re.search("[一-鿿]", table.get(key, ""))

    result = {"totals": dict(stats), "static": {}, "generated": {}}
    after = words | additions
    for kind, counter in static.items():
        left = [k for k in counter if missing(after, k)]
        result["static"][kind] = dict(positions=sum(counter.values()), distinct=len(counter),
            before=sum(n for k,n in counter.items() if missing(words,k)), after=sum(counter[k] for k in left),
            untranslated=left)
    for kind, keys in groups.items():
        result["generated"][kind] = dict(distinct=len(keys), before=sum(missing(words,k) for k in keys),
                                          after=sum(missing(after,k) for k in keys))
    words.update(additions)
    (folder.parent / "coverage.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
