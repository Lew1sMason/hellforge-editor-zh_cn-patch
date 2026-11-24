# HellForge Editor 0.4.2 三阵营实体名称简中一审意见

- 工单：`editor_faction_names_first_review`（板块 2 三阵营名称独立一审）。
- 审校对象：`work/build/editor-0.4.2/catalog-entity-names-factions-review-input.tsv` —— 158 条数据行（不含表头；文件共 159 行），三阵营：terminids 44 行、automatons 87 行、illuminate 27 行。
- 输入校验：SHA-256 `E5F09F28A4BCBBB9C33ACF27836EDA79C5A52B0B08D88343A6D137031793E72C`，与工单一致；审读前后各校验一次，均未变化。
- 基线：Editor 0.4.2，游戏构建 `25480438`；官方实体名候选取输入 TSV 的 `official_base_candidates` 列（格式「官方简中名 0x字符串ID」，多候选用 ` / ` 分隔）。
- 方法：按阵营分 4 批逐行通读；先比对 `english` 基础名与官方候选，再核对模型后缀的数字与定位标记（Base、Tier 1–3、Captive、Guard、Female、L/R、跳跃、刺杀、V2/V3、Entry 编号），最后检查完整译名重复和同族后缀译法一致性。审校数据只取自输入 TSV。
- 口径：模型后缀是 Editor 区分对象的内部标签，整段保留英文（Boomer、Strider、Bodyhorror、Exomech、Guy Staff、Wm 等）不判错；只报明显错译、正式游戏名不一致、变体含义丢失、统一时会混淆对象的项。正式名以 `official_base_candidates` 为准；无候选的行标「未核」，不据此判错。
- 范围：未联网、未新增委派、未操作源安装、未修改输入文件及其他文件。

## 一、已读范围与完整性核对

| 项目 | 结果 |
| --- | --- |
| 数据行数 | 158 行（不含表头；文件共 159 行） |
| 阵营分布 | terminids 44 行 / automatons 87 行 / illuminate 27 行 |
| 官方候选覆盖 | 138 行有候选；138/138 基础名与 `official_base_candidates` 逐字一致，0 处不一致 |
| 无候选 | 20 行（见下表）；已按原名称核读，正式名未核，不据此判错 |
| 数字与定位标记 | 全部保留，0 处缺失或错位（Tier 1/2/3、Entry 编号含前导零、V2/V3、Captive、Guard、Female、跳跃、刺杀、左/右） |
| 重复译名 | 0 组（158 条完整译名无完全相同者） |
| 模型后缀 | 13 行整段保留英文内部标签；行 25、33 的同族标记未译（见 A2、A3）；其余按现有译法 |
| 空译/空白异常 | 0 |
| 逐批覆盖 | 4 批、158/158 行，见第十节 |

无官方候选的 20 行：

| 行 | ID | 当前译文 |
| --- | --- | --- |
| 33 | enemies/Spore Burst Bile Titan | 孢裂吐酸泰坦 - Strider Gloom |
| 53 | enemies/tank_turret_rocketlauncher | 弹道导弹 - 坦克炮塔火箭发射器 |
| 68 | enemies/conscript_backpack_lmg | 装甲兵背包轻机枪 |
| 69 | enemies/conscript_jumppack | 装甲兵喷射背包 |
| 77 | enemies/tank_turret_autocannons | 聚变机炮 - 坦克炮塔机炮 |
| 78 | enemies/tank_hull_mg | 聚变连发器 - 坦克车体机枪 |
| 82 | enemies/tank_turret_heavycannon | 重型聚变加农炮 - 坦克炮塔重炮 |
| 90 | enemies/lieutenant_flag | 中尉旗帜 |
| 91 | enemies/lieutenant_flag_ivory_legion | 象牙军团中尉旗帜 |
| 92 | enemies/lieutenant_jetpack | 中尉喷射背包 |
| 105 | enemies/equipment.backpacks.soldier_jumppack.soldier_jumppack | 战士喷射背包 |
| 106 | enemies/soldier_shield | 战士护盾 |
| 107 | enemies/soldier_shield_ivory_legion | 象牙军团战士护盾 |
| 108 | enemies/tank_turret_base | 坦克炮塔基座 |
| 141 | enemies/hexagon_shield | 六边形护盾 |
| 145 | enemies/shield_forcefield_outcast | 护盾力场光弃者 |
| 147 | enemies/illuminate_turret_wm_cannon | Wm 加农炮台 |
| 148 | enemies/illuminate_turret_wm_cannon_head_l | Wm 加农炮台头部（左） |
| 149 | enemies/illuminate_turret_wm_cannon_head_r | Wm 加农炮台头部（右） |
| 154 | enemies/illuminate_warmachine_bombball | 战争机器炸弹球 |

## 二、批次 1：terminids（TSV 第 2–45 行，44 行）

结论：44 行全部读过；43 行有候选且基础名逐字一致，1 行（行 33）无候选。发现 2 处同族后缀译法不一致：行 25（A2）、行 33（A3）；行 3/4/6/20/21 的 Boomer、Strider 标签整段保留英文，按内部标签口径通过。

| 行 | ID | 原名称（english） | 当前译文 | 25480438 官方候选 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 2 | enemies/warrior_big_tier2 | Alpha Commander - Warrior Big Tier2 | 阿尔法指挥官 - 大型武斗虫2级 | 阿尔法指挥官 0x22066834 | 通过 |
| 3 | enemies/boomer | Bile Spewer - Boomer | 胆汁喷涌虫 - Boomer | 胆汁喷涌虫 0x2ac60eba | 通过（内标签保留） |
| 4 | enemies/boomer_tier_2 | Bile Spewer - Boomer Tier 2 | 胆汁喷涌虫 - Boomer Tier 2 | 胆汁喷涌虫 0x2ac60eba | 通过（内标签保留） |
| 5 | enemies/scavenger_spitter | Bile Spitter - Scavenger Spitter | 胆汁吐沫虫 - 食腐吐沫型 | 胆汁吐沫虫 0x1a7ef9bc | 通过 |
| 6 | enemies/Bile Titan | Bile Titan - Strider | 吐酸泰坦 - Strider | 吐酸泰坦 0x95dc53b6 | 通过（内标签保留） |
| 7 | enemies/warrior_acid | Bile Warrior - Warrior Acid | 吐酸武斗虫 - 酸液型 | 吐酸武斗虫 0xc519f604 | 通过 |
| 8 | enemies/warrior_big | Brood Commander - Warrior Big | 虫族指挥官 - 大型武斗虫 | 虫族指挥官 0xb6ddf43e | 通过 |
| 9 | enemies/Charger | Charger | 强袭虫 | 强袭虫 0x4d7811ff | 通过 |
| 10 | enemies/charger_bull | Charger Behemoth - Charger Bull | 巨兽级强袭虫 - 公牛型 | 巨兽级强袭虫 0x402cd0a6 | 通过 |
| 11 | enemies/charger_tier2 | Charger Behemoth - Charger Tier2 | 巨兽级强袭虫 - 2级 | 巨兽级强袭虫 0x402cd0a6 | 通过 |
| 12 | enemies/dragon | Dragonroach - Dragon | 蟑龙 - 龙型 | 蟑龙 0x522f728a | 通过 |
| 13 | enemies/Hive Guard | Hive Guard - Warrior Plus | 虫窝护卫 - 强化武斗虫型 | 虫窝护卫 0x255af5a1 | 通过 |
| 14 | enemies/hive_lord | Hive Lord | 霸王虫 | 霸王虫 0x13739f51 | 通过 |
| 15 | enemies/hunter_base | Hunter - Hunter Base | 追猎虫 - 基础型 | 追猎虫 0xae1ac1e6 | 通过 |
| 16 | enemies/hunter_tier_1 | Hunter - Hunter Tier 1 | 追猎虫 - 1级 | 追猎虫 0xae1ac1e6 | 通过 |
| 17 | enemies/hunter_tier_2 | Hunter - Hunter Tier 2 | 追猎虫 - 2级 | 追猎虫 0xae1ac1e6 | 通过 |
| 18 | enemies/Impaler | Impaler | 穿刺虫 | 穿刺虫 0x3e58b4e9 | 通过 |
| 19 | enemies/impaler_tentacle | Impaler - Impaler Tentacle | 穿刺虫 - 触手 | 穿刺虫 0x3e58b4e9 | 通过 |
| 20 | enemies/boomer_nurser | Nursing Spewer - Boomer Nurser | 抚育喷涌虫 - Boomer Nurser | 抚育喷涌虫 0x1d161133 | 通过（内标签保留） |
| 21 | enemies/boomer_nurser_mission | Nursing Spewer - Boomer Nurser Mission | 抚育喷涌虫 - Boomer Nurser Mission | 抚育喷涌虫 0x1d161133 | 通过（内标签保留） |
| 22 | enemies/scavenger_predator | Pouncer - Scavenger Predator | 猛扑虫 - 食腐掠食型 | 猛扑虫 0x2ef2aef3 | 通过 |
| 23 | enemies/Predator Hunter | Predator Hunter - Hunter Tier 3 | 掠食追猎虫 - 3级 | 掠食追猎虫 0xb496223b | 通过 |
| 24 | enemies/Rupture Charger | Rupture Charger - Charger Burrower | 爆裂强袭虫 - 遁地型 | 爆裂强袭虫 0xe27ad869 | 通过 |
| 25 | enemies/Rupture Spewer | Rupture Spewer - Boomer Burrower | 爆裂喷涌虫 - Boomer Burrower | 爆裂喷涌虫 0x87581bd8 | 建议（A2） |
| 26 | enemies/warrior_burrower | Rupture Warrior - Warrior Burrower | 爆裂武斗虫 - 遁地型 | 爆裂武斗虫 0x38d39dcf | 通过 |
| 27 | enemies/scavenger_base | Scavenger - Scavenger Base | 食腐虫 - 基础型 | 食腐虫 0x953057c0 | 通过 |
| 28 | enemies/scavenger_tier_1 | Scavenger - Scavenger Tier 1 | 食腐虫 - 1级 | 食腐虫 0x953057c0 | 通过 |
| 29 | enemies/scavenger_tier_1_captive | Scavenger - Scavenger Tier 1 Captive | 食腐虫 - 1级（捕获） | 食腐虫 0x953057c0 | 通过 |
| 30 | enemies/scavenger_tier_2 | Scavenger - Scavenger Tier 2 | 食腐虫 - 2级 | 食腐虫 0x953057c0 | 通过 |
| 31 | enemies/shrieker | Shrieker | 尖啸虫 | 尖啸虫 0x2f44a0e9 | 通过 |
| 32 | enemies/shrieker_gloom | Shrieker - Shrieker Gloom | 尖啸虫 - 阴霾型 | 尖啸虫 0x2f44a0e9 | 通过 |
| 33 | enemies/Spore Burst Bile Titan | Spore Burst Bile Titan - Strider Gloom | 孢裂吐酸泰坦 - Strider Gloom | — | 建议（A3；无候选） |
| 34 | enemies/Spore Burst Hunter | Spore Burst Hunter - Hunter Gloom | 孢裂追猎虫 - 阴霾型 | 孢裂追猎虫 0x48206458 | 通过 |
| 35 | enemies/scavenger_gloom | Spore Burst Scavenger - Scavenger Gloom | 孢裂食腐虫 - 阴霾型 | 孢裂食腐虫 0x7f5a41e0 | 通过 |
| 36 | enemies/Spore Burst Warrior | Spore Burst Warrior - Warrior Gloom | 孢裂武斗虫 - 阴霾型 | 孢裂武斗虫 0x106c5174 | 通过 |
| 37 | enemies/Spore Charger | Spore Charger - Charger Acid | 孢子强袭虫 - 酸液型 | 孢子强袭虫 0x29208af5 | 通过 |
| 38 | enemies/Stalker | Stalker | 追踪虫 | 追踪虫 0x07ba90c3 | 通过 |
| 39 | enemies/warrior_base | Warrior - Warrior Base | 武斗虫 - 基础型 | 武士 0x05fafbc6 / 武斗虫 0x66bd22b0 | 通过 |
| 40 | enemies/warrior_tier_1 | Warrior - Warrior Tier 1 | 武斗虫 - 1级 | 武士 0x05fafbc6 / 武斗虫 0x66bd22b0 | 通过 |
| 41 | enemies/warrior_tier_1_captive | Warrior - Warrior Tier 1 Captive | 武斗虫 - 1级（捕获） | 武士 0x05fafbc6 / 武斗虫 0x66bd22b0 | 通过 |
| 42 | enemies/warrior_tier_2 | Warrior - Warrior Tier 2 | 武斗虫 - 2级 | 武士 0x05fafbc6 / 武斗虫 0x66bd22b0 | 通过 |
| 43 | enemies/warrior_tier_2_guard | Warrior - Warrior Tier 2 Guard | 武斗虫 - 2级（守卫） | 武士 0x05fafbc6 / 武斗虫 0x66bd22b0 | 通过 |
| 44 | enemies/unnamed_entity_1169 | Charger Behemoth - Entry 1169 | 巨兽级强袭虫 - 条目1169 | 巨兽级强袭虫 0x402cd0a6 | 通过 |
| 45 | enemies/unnamed_entity_0957 | Predator Stalker - Entry 0957 | 掠食追踪虫 - 条目0957 | 掠食追踪虫 0xd3a7d2da | 通过 |

## 三、批次 2：automatons（上，TSV 第 46–90 行，45 行）

结论：45 行全部读过；38 行有候选且基础名逐字一致，7 行无候选（行 53/68/69/77/78/82/90）。未发现明显错译、正式名不一致、变体含义丢失或统一混淆项；无候选行按现译保留（见 B1）。

| 行 | ID | 原名称（english） | 当前译文 | 25480438 官方候选 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 46 | enemies/turret_autocannons | AA Emplacement - Turret Autocannons | 防空炮台 - 炮塔机炮 | 防空炮台 0xb0400295 | 通过 |
| 47 | enemies/cyborg_elite | Agitator - Elite | 惑乱者 - 精英 | 惑乱者 0x51ba8f74 | 通过 |
| 48 | enemies/cyborg_elite_female | Agitator - Elite Female | 惑乱者 - 精英（雌性） | 惑乱者 0x51ba8f74 | 通过 |
| 49 | enemies/tank_base | Annihilator Tank - Tank Base | 湮灭坦克 - 基础型 | 湮灭坦克 0xcdef41c8 | 通过 |
| 50 | enemies/tank_heavycannon | Annihilator Tank - Tank Heavycannon | 湮灭坦克 - 重炮型 | 湮灭坦克 0xcdef41c8 | 通过 |
| 51 | enemies/conscript_jump_melee | Assault Raider - Conscript Jump Melee | 特攻奇袭者 - 装甲兵跳跃近战型 | 特攻奇袭者 0x5777bbb3 | 通过 |
| 52 | enemies/turret_mortar | Automaton Mortar Emplacement - Turret Mortar | 机器人的迫击炮台 - 炮塔迫击炮 | 机器人的迫击炮台 0x5a8a923f | 通过 |
| 53 | enemies/tank_turret_rocketlauncher | Ballistic Missile - Tank Turret Rocketlauncher | 弹道导弹 - 坦克炮塔火箭发射器 | — | 通过（无候选，未核） |
| 54 | enemies/tank_rocketlauncher | Barrager Tank - Tank Rocketlauncher | 铁幕坦克 - 坦克火箭发射器 | 铁幕坦克 0xd407413c | 通过 |
| 55 | enemies/berserker | Berserker | 狂暴者 | 狂暴者 0x8068b906 | 通过 |
| 56 | enemies/berserker_iron_fleet | Berserker - Berserker Iron Fleet | 狂暴者 - 钢铁舰队 | 狂暴者 0x8068b906 | 通过 |
| 57 | enemies/berserker_ivory_legion | Berserker - Berserker Ivory Legion | 狂暴者 - 象牙军团 | 狂暴者 0x8068b906 | 通过 |
| 58 | enemies/berserker_jumppack | Berserker - Berserker Jumppack | 狂暴者 - 喷射背包型 | 狂暴者 0x8068b906 | 通过 |
| 59 | enemies/conscript_melee | Brawler - Conscript Melee | 乱斗者 - 近战型 | 乱斗者 0x75adf35e | 通过 |
| 60 | enemies/turret_command_bunker_hmg | Bunker Turret - Turret Command Bunker HMG | 碉堡炮台 - 指挥碉堡重机枪 | 碉堡炮台 0x0415b38e | 通过 |
| 61 | enemies/cyborg_turret_small_autocannon | Bunker Turret - Turret Small Autocannon | 碉堡炮台 - 小型机炮 | 碉堡炮台 0x0415b38e | 通过 |
| 62 | enemies/big_walker_turret_cannon | Cannon Turret - Big Walker Turret Cannon | 加农炮台 - 大型纵步者炮塔加农炮 | 加农炮台 0x1c80c492 | 通过 |
| 63 | enemies/turret_base | Cannon Turret - Turret Base | 加农炮台 - 基础型 | 加农炮台 0x1c80c492 | 通过 |
| 64 | enemies/turret_heavycannon | Cannon Turret - Turret Heavycannon | 加农炮台 - 重炮型 | 加农炮台 0x1c80c492 | 通过 |
| 65 | enemies/conscript_commander | Commissar - Conscript Commander | 机械统帅 - 装甲兵指挥官 | 机械统帅 0x250624a2 | 通过 |
| 66 | enemies/conscript_commander_jump | Commissar - Conscript Commander Jump | 机械统帅 - 装甲兵指挥官（跳跃） | 机械统帅 0x250624a2 | 通过 |
| 67 | enemies/soldier_shotgun_ivory_legion | Conflagration Devastator - Soldier Shotgun Ivory Legion | 烈火蹂躏者 - 象牙军团霰弹兵 | 烈火蹂躏者 0x6a5c667f | 通过 |
| 68 | enemies/conscript_backpack_lmg | Conscript Backpack Lmg | 装甲兵背包轻机枪 | — | 通过（无候选，未核） |
| 69 | enemies/conscript_jumppack | Conscript Jumppack | 装甲兵喷射背包 | — | 通过（无候选，未核） |
| 70 | enemies/soldier | Devastator - Soldier | 蹂躏者 - 战士 | 蹂躏者 0x6258d197 | 通过 |
| 71 | enemies/soldier_iron_fleet | Devastator - Soldier Iron Fleet | 蹂躏者 - 钢铁舰队战士 | 蹂躏者 0x6258d197 | 通过 |
| 72 | enemies/soldier_ivory_legion | Devastator - Soldier Ivory Legion | 蹂躏者 - 象牙军团战士 | 蹂躏者 0x6258d197 | 通过 |
| 73 | enemies/cha_soldier.cha_soldier_jumppack | Devastator - Soldier Jumppack | 蹂躏者 - 喷射背包战士 | 蹂躏者 0x6258d197 | 通过 |
| 74 | enemies/Dropship | Dropship | 运输舰 | 运输舰 0x17ea3b79 | 通过 |
| 75 | enemies/spawner | Factory Strider - Spawner | 移动工厂 - 生成器 | 移动工厂 0x44c36f68 | 通过 |
| 76 | enemies/spawner_jammer | Factory Strider - Spawner Jammer | 移动工厂 - 生成器干扰装置 | 移动工厂 0x44c36f68 | 通过 |
| 77 | enemies/tank_turret_autocannons | Fusion Autocannon - Tank Turret Autocannons | 聚变机炮 - 坦克炮塔机炮 | — | 通过（无候选，未核） |
| 78 | enemies/tank_hull_mg | Fusion Repeater - Tank Hull MG | 聚变连发器 - 坦克车体机枪 | — | 通过（无候选，未核） |
| 79 | enemies/Gunship | Gunship | 炮舰 | 炮舰 0x28e5eb3d | 通过 |
| 80 | enemies/soldier_mg | Heavy Devastator - Soldier MG | 重型蹂躏者 - 机枪型 | 重型蹂躏者 0x17c7e71e | 通过 |
| 81 | enemies/soldier_mg_assassinate | Heavy Devastator - Soldier MG Assassinate | 重型蹂躏者 - 机枪刺杀型 | 重型蹂躏者 0x17c7e71e | 通过 |
| 82 | enemies/tank_turret_heavycannon | Heavy Fusion Cannon - Tank Turret Heavycannon | 重型聚变加农炮 - 坦克炮塔重炮 | — | 通过（无候选，未核） |
| 83 | enemies/lieutenant_base | Hulk - Lieutenant Base | 巨型者 - 中尉基础型 | 巨型者 0x0e19e64b | 通过 |
| 84 | enemies/lieutenant_suppressor | Hulk Bruiser - Lieutenant Suppressor | 巨型碾压者 - 中尉压制型 | 巨型碾压者 0x1a2b33a4 | 通过 |
| 85 | enemies/lieutenant_ivory_legion | Hulk Firebomber - Lieutenant Ivory Legion | 巨型烈焰轰炸者 - 象牙军团中尉 | 巨型烈焰轰炸者 0x7c9d6a41 | 通过 |
| 86 | enemies/lieutenant_artillery | Hulk Obliterator - Lieutenant Artillery | 巨型抹煞者 - 炮兵中尉 | 巨型抹煞者 0x5d0778aa | 通过 |
| 87 | enemies/lieutenant_assault | Hulk Scorcher - Lieutenant Assault | 巨型炙炎者 - 突击中尉 | 巨型炙炎者 0x69d6774d | 通过 |
| 88 | enemies/lieutenant_ivory_legion_assault | Hulk Scorcher - Lieutenant Ivory Legion Assault | 巨型炙炎者 - 象牙军团突击中尉 | 巨型炙炎者 0x69d6774d | 通过 |
| 89 | enemies/soldier_mg_ivory_legion | Incendiary MG Devastator - Soldier MG Ivory Legion | 燃烧机枪蹂躏者 - 象牙军团机枪战士 | 燃烧机枪蹂躏者 0x04855d7a | 通过 |
| 90 | enemies/lieutenant_flag | Lieutenant Flag | 中尉旗帜 | — | 通过（无候选，未核） |

## 四、批次 3：automatons（下，TSV 第 91–132 行，42 行）

结论：42 行全部读过；36 行有候选且基础名逐字一致，6 行无候选（行 91/92/105/106/107/108）。发现 1 处 Walker 译法不一致：行 103（A1）；其余通过，无候选行按现译保留。

| 行 | ID | 原名称（english） | 当前译文 | 25480438 官方候选 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 91 | enemies/lieutenant_flag_ivory_legion | Lieutenant Flag Ivory Legion | 象牙军团中尉旗帜 | — | 通过（无候选，未核） |
| 92 | enemies/lieutenant_jetpack | Lieutenant Jetpack | 中尉喷射背包 | — | 通过（无候选，未核） |
| 93 | enemies/Marauder | Marauder - Conscript Tier 3 | 劫掠者 - 装甲兵3级 | 劫掠者 0x2668bdda | 通过 |
| 94 | enemies/conscript_flamer | Pyro Trooper - Conscript Flamer | 炙焰装甲兵 - 喷火兵 | 炙焰装甲兵 0xaa879d5b | 通过 |
| 95 | enemies/cyborg_elite_rusher | Radical - Elite Rusher | 激进先锋 - 精英先锋 | 激进先锋 0x016a43de | 通过 |
| 96 | enemies/cyborg_elite_rusher_female | Radical - Elite Rusher Female | 激进先锋 - 精英先锋（雌性） | 激进先锋 0x016a43de | 通过 |
| 97 | enemies/conscript_ivory_legion_tier_2 | Raider - Conscript Ivory Legion Tier 2 | 奇袭者 - 象牙军团装甲兵2级 | 奇袭者 0x644c2c7c | 通过 |
| 98 | enemies/conscript_tier_2 | Raider - Conscript Tier 2 | 奇袭者 - 装甲兵2级 | 奇袭者 0x644c2c7c | 通过 |
| 99 | enemies/soldier_rpg | Rocket Devastator - Soldier RPG | 火箭蹂躏者 - 火箭筒战士 | 火箭蹂躏者 0x7e892198 | 通过 |
| 100 | enemies/soldier_rpg_assassinate | Rocket Devastator - Soldier RPG Assassinate | 火箭蹂躏者 - 火箭筒战士（刺杀） | 火箭蹂躏者 0x7e892198 | 通过 |
| 101 | enemies/soldier_rpg_ivory_legion | Rocket Devastator - Soldier RPG Ivory Legion | 火箭蹂躏者 - 象牙军团火箭筒战士 | 火箭蹂躏者 0x7e892198 | 通过 |
| 102 | enemies/conscript_scout | Scout Raider - Conscript Scout | 侦查奇袭者 - 侦察装甲兵 | 侦查奇袭者 0x8a4485e7 | 通过 |
| 103 | enemies/walker_scout | Scout Strider - Walker Scout | 侦察纵步者 - 侦察步行者 | 侦察纵步者 0x013bf5fe | 建议（A1） |
| 104 | enemies/tank_autocannons | Shredder Tank - Tank Autocannons | 碎裂坦克 - 坦克机炮 | 碎裂坦克 0x23bf5610 | 通过 |
| 105 | enemies/equipment.backpacks.soldier_jumppack.soldier_jumppack | Soldier Jumppack | 战士喷射背包 | — | 通过（无候选，未核） |
| 106 | enemies/soldier_shield | Soldier Shield | 战士护盾 | — | 通过（无候选，未核） |
| 107 | enemies/soldier_shield_ivory_legion | Soldier Shield Ivory Legion | 象牙军团战士护盾 | — | 通过（无候选，未核） |
| 108 | enemies/tank_turret_base | Tank Turret Base | 坦克炮塔基座 | — | 通过（无候选，未核） |
| 109 | enemies/conscript_base | Trooper - Conscript Base | 装甲兵 - 基础型 | 装甲兵 0xf0c8d280 | 通过 |
| 110 | enemies/conscript_elite | Trooper - Conscript Elite | 装甲兵 - 精英型 | 装甲兵 0xf0c8d280 | 通过 |
| 111 | enemies/conscript_ivory_legion | Trooper - Conscript Ivory Legion | 装甲兵 - 象牙军团型 | 装甲兵 0xf0c8d280 | 通过 |
| 112 | enemies/conscript_jump | Trooper - Conscript Jump | 装甲兵 - 跳跃型 | 装甲兵 0xf0c8d280 | 通过 |
| 113 | enemies/conscript_scout_walker_rider | Trooper - Conscript Scout Walker Rider | 装甲兵 - 侦察纵步者骑手 | 装甲兵 0xf0c8d280 | 通过 |
| 114 | enemies/conscript_shotgun | Trooper - Conscript Shotgun | 装甲兵 - 霰弹枪型 | 装甲兵 0xf0c8d280 | 通过 |
| 115 | enemies/conscript_tier_1 | Trooper - Conscript Tier 1 | 装甲兵 - 1级 | 装甲兵 0xf0c8d280 | 通过 |
| 116 | enemies/siege_engine | Vox Engine - Siege Engine | 噪轰引擎 - 攻城引擎 | 噪轰引擎 0x5195e8ff | 通过 |
| 117 | enemies/assault_walker | War Strider - Assault Walker | 战争纵步者 - 突击纵步者 | 战争纵步者 0x1f305401 | 通过 |
| 118 | enemies/unnamed_entity_0121 | Commissar - Entry 0121 | 机械统帅 - 条目0121 | 机械统帅 0x250624a2 | 通过 |
| 119 | enemies/unnamed_entity_0658 | Devastator - Entry 0658 | 蹂躏者 - 条目0658 | 蹂躏者 0x6258d197 | 通过 |
| 120 | enemies/unnamed_entity_1166 | Devastator - Entry 1166 | 蹂躏者 - 条目1166 | 蹂躏者 0x6258d197 | 通过 |
| 121 | enemies/unnamed_entity_0235 | Hulk Bruiser - Entry 0235 | 巨型碾压者 - 条目0235 | 巨型碾压者 0x1a2b33a4 | 通过 |
| 122 | enemies/unnamed_entity_1059 | Hulk Scorcher - Entry 1059 | 巨型炙炎者 - 条目1059 | 巨型炙炎者 0x69d6774d | 通过 |
| 123 | enemies/unnamed_entity_0034 | MG Raider - Entry 0034 | 机枪奇袭者 - 条目0034 | 机枪奇袭者 0x22edfb15 | 通过 |
| 124 | enemies/unnamed_entity_0747 | MG Raider - Entry 0747 | 机枪奇袭者 - 条目0747 | 机枪奇袭者 0x22edfb15 | 通过 |
| 125 | enemies/unnamed_entity_0831 | MG Raider - Entry 0831 | 机枪奇袭者 - 条目0831 | 机枪奇袭者 0x22edfb15 | 通过 |
| 126 | enemies/unnamed_entity_0654 | Reinforced Scout Strider - Entry 0654 | 强化侦察纵步者 - 条目0654 | 强化侦察纵步者 0x6f8fe1cf | 通过 |
| 127 | enemies/unnamed_entity_0185 | Rocket Raider - Entry 0185 | 火箭奇袭者 - 条目0185 | 火箭奇袭者 0x9a3c2417 | 通过 |
| 128 | enemies/unnamed_entity_0040 | Trooper - Entry 0040 | 装甲兵 - 条目0040 | 装甲兵 0xf0c8d280 | 通过 |
| 129 | enemies/unnamed_entity_0396 | Trooper - Entry 0396 | 装甲兵 - 条目0396 | 装甲兵 0xf0c8d280 | 通过 |
| 130 | enemies/unnamed_entity_0790 | Trooper - Entry 0790 | 装甲兵 - 条目0790 | 装甲兵 0xf0c8d280 | 通过 |
| 131 | enemies/unnamed_entity_0806 | Trooper - Entry 0806 | 装甲兵 - 条目0806 | 装甲兵 0xf0c8d280 | 通过 |
| 132 | enemies/unnamed_entity_0459 | Vox Engine - Entry 0459 | 噪轰引擎 - 条目0459 | 噪轰引擎 0x5195e8ff | 通过 |

## 五、批次 4：illuminate（TSV 第 133–159 行，27 行）

结论：27 行全部读过；21 行有候选且基础名逐字一致，6 行无候选（行 141/145/147/148/149/154）。行 134/136/137/143/144/150/157/158 的 Bodyhorror、Meatglue、Exomech、Guy Staff 标签整段保留英文，按内部标签口径通过；未发现需返工项。

| 行 | ID | 原名称（english） | 当前译文 | 25480438 官方候选 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 133 | enemies/beamer_champion | Crescent Overseer - Beamer Champion | 新月监视者 - 光束冠军 | 新月监视者 0xe71eeb56 | 通过 |
| 134 | enemies/Crusher | Crusher - Bodyhorror Helmetguy | 粉碎者 - Bodyhorror Helmetguy | 粉碎者 0x24e5d5be | 通过（内标签保留） |
| 135 | enemies/jet_champion | Elevated Overseer - Jet Champion | 崇高监视者 - 喷气冠军 | 崇高监视者 0x3c5794f1 | 通过 |
| 136 | enemies/Fleshmob | Fleshmob - Meatglue | 肉瘤体 - Meatglue | 肉瘤体 0xabafef79 | 通过（内标签保留） |
| 137 | enemies/Gatekeeper | Gatekeeper - Exomech Ranged | 御门者 - Exomech Ranged | 御门者 0x6f82c3d8 | 通过（内标签保留） |
| 138 | enemies/il_obj_asset_orbital_cannon | Gazer Spire - Orbital Cannon | 凝视者尖塔 - 轨道加农炮 | 凝视者尖塔 0x819127d6 | 通过 |
| 139 | enemies/tripod | Harvester - Tripod | 猎杀器 - 三足型 | 猎杀器 0x24bb3f2d | 通过 |
| 140 | enemies/tripod_tier_2 | Harvester - Tripod Tier 2 | 猎杀器 - 三足型2级 | 猎杀器 0x24bb3f2d | 通过 |
| 141 | enemies/hexagon_shield | Hexagon Shield | 六边形护盾 | — | 通过（无候选，未核） |
| 142 | enemies/illuminate_war_machine | Leviathan - War Machine | 利维坦 - 战争机器 | 利维坦 0x2ec332f1 | 通过 |
| 143 | enemies/illuminate_guy_staff | Overseer - Guy Staff | 监视者 - Guy Staff | 监视者 0x713ebc8a | 通过（内标签保留） |
| 144 | enemies/illuminate_guy_staff_fake | Overseer - Guy Staff Fake | 监视者 - Guy Staff Fake | 监视者 0x713ebc8a | 通过（内标签保留） |
| 145 | enemies/shield_forcefield_outcast | Shield Forcefield Outcast | 护盾力场光弃者 | — | 通过（无候选，未核） |
| 146 | enemies/illuminate_attack_ship | Stingray - Attack Ship | 刺魟 - 攻击舰 | 刺魟 0x8effef21 | 通过 |
| 147 | enemies/illuminate_turret_wm_cannon | Turret Wm Cannon | Wm 加农炮台 | — | 通过（无候选，未核） |
| 148 | enemies/illuminate_turret_wm_cannon_head_l | Turret Wm Cannon Head L | Wm 加农炮台头部（左） | — | 通过（无候选，未核） |
| 149 | enemies/illuminate_turret_wm_cannon_head_r | Turret Wm Cannon Head R | Wm 加农炮台头部（右） | — | 通过（无候选，未核） |
| 150 | enemies/Veracitor | Veracitor - Exomech Melee | 证真者 - Exomech Melee | 证真者 0x72e50c35 | 通过（内标签保留） |
| 151 | enemies/corrupted | Voteless - Corrupted | 无票者 - 腐化型 | 无票者 0x25ae4678 | 通过 |
| 152 | enemies/corrupted_v2 | Voteless - Corrupted V2 | 无票者 - 腐化型V2 | 无票者 0x25ae4678 | 通过 |
| 153 | enemies/corrupted_v3 | Voteless - Corrupted V3 | 无票者 - 腐化型V3 | 无票者 0x25ae4678 | 通过 |
| 154 | enemies/illuminate_warmachine_bombball | Warmachine Bombball | 战争机器炸弹球 | — | 通过（无候选，未核） |
| 155 | enemies/illuminate_dropship | Warp Ship - Dropship | 穿梭舰 - 运输舰 | 穿梭舰 0x09ef7440 | 通过 |
| 156 | enemies/Watcher | Watcher - Observer | 守望者 - 观察者 | 守望者 0x34db8af6 | 通过 |
| 157 | enemies/bodyhorror_bladed | Wretch - Bodyhorror Bladed | 悲怜体 - Bodyhorror Bladed | 悲怜体 0x7e3f70a1 | 通过（内标签保留） |
| 158 | enemies/illuminate_guy_staff_tier_2 | Xenobite Ardent - Guy Staff Tier 2 | 炽热异噬者 - Guy Staff Tier 2 | 炽热异噬者 0x02c411e2 | 通过（内标签保留） |
| 159 | enemies/unnamed_entity_0673 | Cannon Turret - Entry 0673 | 加农炮台 - 条目0673 | 加农炮台 0x1c80c492 | 通过 |

## 六、明确问题（建议返工）

### A1. 行 103 `enemies/walker_scout`：「Walker Scout」译「侦察步行者」，与同批 Walker 译法不一，且与基础名「侦察纵步者」重复「侦察」

- 原名称：`Scout Strider - Walker Scout`
- 当前译文：`侦察纵步者 - 侦察步行者`
- 同批对照：行 62 `Big Walker Turret Cannon`→`大型纵步者炮塔加农炮`；行 113 `Conscript Scout Walker Rider`→`侦察纵步者骑手`；行 117 `Assault Walker`→`突击纵步者`。Walker 在其余 3 行均作「纵步者」，仅本行作「步行者」。
- 问题：同一 Walker 内部标记出现两种译法，统一时无法判断是否同一变体；本行基础名官方名为「侦察纵步者」（0x013bf5fe），后缀再写「侦察步行者」形成「侦察」重复与「纵步者/步行者」并置，容易被读成另一类对象。
- 建议（择一）：
  1. 保留内部标签英文：`侦察纵步者 - Walker Scout`（与 Bodyhorror、Exomech 等内标签一致，改动最小、最稳）；
  2. 与同批统一：`侦察纵步者 - 纵步侦察型`（Walker 统一作「纵步者」，行 62/113/117 已符合此口径）。
  不建议继续单独使用「步行者」。
- 依据：同批 3 行 Walker 译法；基础名官方候选 `侦察纵步者 0x013bf5fe`。

### A2. 行 25 `enemies/Rupture Spewer`：「Boomer Burrower」整段保留英文，同族 Burrower 均译「遁地型」

- 原名称：`Rupture Spewer - Boomer Burrower`
- 当前译文：`爆裂喷涌虫 - Boomer Burrower`
- 同批对照：行 24 `Charger Burrower`→`遁地型`；行 26 `Warrior Burrower`→`遁地型`。
- 问题：同一 Burrower 变体标记 2 行译出、本行未译；统一时无法按「遁地型」归并，中文读者也读不出该变体含义（变体含义丢失）。
- 建议：`爆裂喷涌虫 - Boomer 遁地型`（保留 Boomer 内部标签，只补译 Burrower）；若同意把 Boomer 一并译出，需与行 3/4/20/21 的 Boomer 统一后再改。
- 依据：同批 2 行译法；行 3/4/20/21 的 Boomer 均保留英文，故建议只补译 Burrower。

### A3. 行 33 `enemies/Spore Burst Bile Titan`：「Strider Gloom」整段保留英文，同族 Gloom 均译「阴霾型」，且该行无官方候选

- 原名称：`Spore Burst Bile Titan - Strider Gloom`
- 当前译文：`孢裂吐酸泰坦 - Strider Gloom`
- 同批对照：行 32/34/35/36（`Shrieker Gloom`/`Hunter Gloom`/`Scavenger Gloom`/`Warrior Gloom`）均译「阴霾型」；行 6 `Bile Titan - Strider` 保留 Strider 英文。
- 问题：同一 Gloom 标记 4 行译出、本行未译，变体含义丢失且统一无法归并；另外本行基础名「孢裂吐酸泰坦」在 25480438 无候选，正式名未核（见 B1）。
- 建议：`孢裂吐酸泰坦 - Strider 阴霾型`（保留 Strider 内部标签、补译 Gloom）；基础名待实机或名称表复核后再定。
- 依据：同批 4 行译法；行 6 的 Strider 保留英文。

## 七、待裁定与记录项

1. **B1 无官方候选 20 行**：行 33、53、68、69、77、78、82、90、91、92、105、106、107、108、141、145、147、148、149、154。正式名未能在 25480438 候选中核到，现译按语义保留；其中若会上屏（`Spore Burst Bile Titan`、`Ballistic Missile`、`Fusion Autocannon`、`Fusion Repeater`、`Heavy Fusion Cannon`、`Shield Forcefield Outcast`、`Warmachine Bombball`、`Wm 加农炮台`系列），建议总验收前实机或既有名称表复核，不在本批返工。
2. **B2 Walker 统一口径**：本批 `Big Walker`、`Assault Walker`、`Scout Walker Rider` 作「纵步者」，行 103 作「步行者」；若项目跨批对 Walker 另有统一用词（如「步行机甲」），需整体同步，请项目负责人定。A1 按「本批统一」给出最小改法。
3. **B3 `Conscript` 与官方 `Trooper` 同名「装甲兵」**：本批把 Conscript 模型组后缀译作「装甲兵」（如行 65「装甲兵指挥官」、行 98「装甲兵2级」），与官方 Trooper 的简中名「装甲兵」重合。因属 Editor 内部模型标签、且当前完整译名仍可区分对象，未判错；若总验收要求内部标签不占用正式名，可统改为「应征兵」或保留英文，届时需整批同改。

## 八、重点复核通过项

- **官方正式名 138/138**：带候选的 138 行基础名与 `official_base_candidates` 逐字一致，未发现旧译、错译或非官方简称。行 39–43 `Warrior` 有两个候选「武士 0x05fafbc6 / 武斗虫 0x66bd22b0」，取「武斗虫」，与「吐酸武斗虫」「爆裂武斗虫」「大型武斗虫」等组合名一致，判断正确。
- **数字与定位标记**：`Hunter Base`→基础型、`Hunter Tier 1/2`→1级/2级；`Scavenger Tier 1 Captive`→1级（捕获）、`Warrior Tier 2 Guard`→2级（守卫）；`Agitator Elite Female`/`Radical Elite Rusher Female`→（雌性）；`Conscript Commander Jump`→（跳跃）；`Soldier MG Assassinate`→（刺杀）；`Turret Wm Cannon Head L/R`→头部（左）/（右）；`Corrupted V2/V3`→腐化型V2/V3；`Entry 0957/0673`→条目0957/条目0673（4 位编号及前导零保留）。全部 158 行未发现数字或定位标记丢失、错位。
- **基础名重复检查**：158 条完整译名无完全相同者，未出现两个对象同名；同基础名的变体（追猎虫、食腐虫、武斗虫、强袭虫等）均靠后缀区分。
- **内部标签保留**：行 3/4/6/20/21/134/136/137/143/144/150/157/158 共 13 行整段保留 Boomer、Strider、Bodyhorror、Meatglue、Exomech、Guy Staff 等英文内部标签，符合工单口径；未因保留英文产生同名或歧义。
- **无空译/异常**：158 行均有译文，无首尾空白、无双空格。
- **未发现**：明显错译、正式游戏名不一致（138 行候选范围内 0 处）、变体定位错位、数字丢失。

## 九、总体意见

- 本批 158 行整体可用：官方正式名 138/138 一致，数字与定位标记完整，无重复译名及空译。
- 建议返工 3 处一致性小项：A1（行 103 Walker 译法）、A2（行 25 Burrower 未译）、A3（行 33 Gloom 未译），均在后缀/内部标签层面，不影响基础名。
- 无候选 20 行（B1）与 Walker、Conscript 跨批口径（B2、B3）列待裁定/记录，建议二审或总验收时一并确认。
- 本报告只提交一审意见；除本文件外未修改任何文件，未联网、未新增委派、未操作源安装、未提交 Git。

## 十、完整覆盖记录

| 批次 | 阵营 | TSV 行范围 | 行数 | 有候选/一致 | 无候选 | 建议返工 | 结论 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | terminids | 2–45 | 44 | 43/43 | 1 | 2（A2、A3） | 逐行核对 |
| 2 | automatons 上 | 46–90 | 45 | 38/38 | 7 | 0 | 逐行核对 |
| 3 | automatons 下 | 91–132 | 42 | 36/36 | 6 | 1（A1） | 逐行核对 |
| 4 | illuminate | 133–159 | 27 | 21/21 | 6 | 0 | 逐行核对 |
| **合计** | — | 2–159 | **158** | **138/138** | **20** | **3** | **158/158 行覆盖** |

- 输入文件 158 条数据行（第 2–159 行）全部逐行核对，无跳过、无合并批次遗漏。
- 输入 SHA-256 复核：`E5F09F28A4BCBBB9C33ACF27836EDA79C5A52B0B08D88343A6D137031793E72C`，与本报告开头一致。
- 4 批结果已按序追加至本文件第二节至第五节，完整覆盖记录见本节。
