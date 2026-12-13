"""Translate strings assembled by Editor 0.5 after reading the catalogue."""

LABELS = {
    "Constitution": "结构值",
    "Regeneration cooldown": "生命恢复冷却时间",
    "Regeneration segments": "生命恢复分段数",
    "Regeneration change rate": "生命恢复速率",
    "Reload duration override (0 = native)": "装弹时间（0 为默认值）",
    "Stims from supply": "每次补给获得的治疗剂数量",
    "Heat": "热量",
    "heat": "热量",
    "heat units/shot": "热量/发",
    "heat units/second": "热量/秒",
    "stamina fraction": "耐力占比",
    "Unlimited": "无限",
    "IN ORDER": "按顺序",
    "uses": "次",
    "items": "件",
    "applies on respawn": "重生时生效",
}


def collect_rows(words, obj, zh, donor_fields, selectors):
    for page, translated in zip(obj["page"], zh["page"], strict=True):
        for group, sub in zip(page["subs"], translated["subs"], strict=True):
            prefix, title = (page, translated) if page["plain"] else (group, sub)
            for row, field in zip(group["rows"], sub["rows"], strict=True):
                label = row["label"]
                display = LABELS.get(label.rstrip(), field["label"])
                if (page["plain"] or group["fold"]) and prefix.get("prefix"):
                    key = f'{prefix["prefix"]} · {label}'
                    words[key] = f'{title["prefix"]} · {display}'
                    words.setdefault(key.rstrip(), words[key])
                if row.get("component") in ("ProjectileSettings", "DamageInfo"):
                    donor_fields[label] = display
                if row.get("pick") == "projectile":
                    selectors[label] = display


def finish(words, references, donor_fields, selectors):
    words.update(LABELS)
    for ref in references["projectile"]:
        name = ref["label"]
        shown = words[name]
        prefix = f"Donor {name}"
        words[prefix] = f"来源：{shown}"
        for label, display in donor_fields.items():
            words[f"{prefix} · {label}"] = f"{shown} · {display}"
        for label, display in selectors.items():
            key = f'Fires {name} now: its own round\'s rows are hidden until "{label}" is reset'
            words[key] = f"当前使用{shown}的投射物。还原“{display}”后可查看原投射物参数。"

    # The original DLL stores UTF-8 direction symbols re-encoded as Latin-1.
    fragments = {
        " change applied and saved to Local Stats": " 项更改已应用并保存到本地属性",
        " changes applied and saved to Local Stats": " 项更改已应用并保存到本地属性",
        " change applied": " 项更改已应用",
        "APPLY": "应用", " fields were refused": " 个字段被拒绝", " changes applied": " 项更改已应用",
        "CHANGES": "更改", " ACTIVE": " 项生效", " PENDING": " 项待应用", " ": " ",
    }
    for arrow in "↑→↓←":
        broken = arrow.encode().decode("latin1")
        fragments[broken] = arrow
        fragments[broken + " "] = arrow + " "
    return "[fragments]\n" + "".join(f"{k}\t{v}\n" for k, v in fragments.items())
