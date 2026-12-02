# HellForge Editor 0.4.2 其他实体名称简中一审意见（第 1 批）

- 工单：`entity_other_1_first_review`（其他实体名称第 1 批独立一审）。
- 审校对象：`work/trial/catalog-entity-names-entities-1-draft.tsv` —— 110 个数据行（不含表头，文件共 111 行），SHA-256 `747D675A03B26A63DA44DAED518F46FF2FD84D276C8863CE2E40E7B592D7C102`，与工单一致。
- 对应源队列：`work/build/editor-0.4.2/catalog-entity-names-entities-1-queue.tsv`（110 组；组号＝该文件数据行序号，文件第 n+1 行）。
- 基线：Editor 0.4.2，游戏构建 `25480438`。证据以源队列 `game_text_candidates`（equipment/base/full/variant）和译稿注明字符串 ID 为主；对有分歧的定位另按 ID 补核 `game-text-index.json` 的指定条目（未加载全量索引做扫描）。
- 参考：`work/trial/catalog-equipment-names-draft.csv`、`work/trial/catalog-entity-fields-draft.csv`、`work/trial/catalog-entity-names-structures-1..4-draft.tsv`、`work/trial/catalog-entity-names-factions-draft.csv`。
- 方法：110 组逐行通读；先核对同对象官方候选是否逐字采用，再核对第二段内部对象名、变体、编号与左右/性别/状态标记，最后与已定术语和相邻批次交叉核对。
- 范围：只读输入；只写本报告；未修改译稿、队列和术语表；未提交 Git。

## 一、覆盖与完整性核对

| 项目 | 结果 |
| --- | --- |
| 数据行 | 110（源队列、译稿各 110 数据行；两文件均 111 行） |
| 逐行对应 | source 列与队列逐行一致，0 错位、0 缺行、0 多余行 |
| 重复 source | 0 |
| 空译/列数异常 | 0；全部为 source/translation/note 三列 |
| 有同版本候选 | 50 组；候选译名逐字采用，0 处偏离（组 18 的非本对象候选「装有化学武器的背包」按译稿判断排除） |
| 无候选 | 60 组；按内部对象名和项目既有术语核读 |
| 编号与变体 | 42 组含数字或型号标记；编号均保留（2/3/4、01、Mk2、M-102 等），0 处缺失或错位 |
| 输入校验 | 开工时核对 SHA-256，与工单一致；审读期间未改动输入 |

## 二、重点核对项结论（通过）

- **具名装备 24 组**：A/AC-8、A/ARC-3、A/FLAM-40、A/G-16、A/GM-17、A/LAS-98、A/M-12、A/M-23、A/MG-43、A/MLS-4X、E/AT-12、E/GL-21、E/MG-101、FX-12、G/40-K、G/SH-39、EXO-45/49/51/55、M-102 与 `catalog-equipment-names-draft.csv` 逐字一致，字符串 ID 相符；内部第二段按现有批次的炮塔/挂载口径补齐。
- **挂架类 3 组**：`Health Pack Rack`（组 96）作「生命包架」，与共用字段稿「生命包架」「生命包架（奖励变体）」口径一致；`Frv Supply Rack`（组 85）作「快速侦察载具补给架」，与同版本说明 0xd44d6baf「挂载式补给架」及第 2 批「武器架」的 rack＝架口径一致；`Ammo Rack`（组 15）另见 B1。
- **快速侦察载具与超级地球型**：组 85、110 采用委托方已定「快速侦察载具」；组 110 备注已登记第 2 批 `Frv Superearth`→「快速侦察载具（超级地球型）」，与装备表 `FRV (Super Earth variant)` 一致。
- **炮台/炮塔**：官方名保留「炮台」（加农炮台 0x1c80c492、反坦克炮台 0x52b8a256、防空炮台 0xb0400295），内部炮塔对象用「炮塔」，与三阵营批「炮塔机炮」「炮塔迫击炮」一致。
- **Gate（组 90）**：目录页为 Size & Geometry / Shield，是带护盾的实体门，与 `WARP GATEWAY`＝「传送门」0x04961292 的生成器对象不同，现译「大门」可保留。
- **其余直接采用官方串并核对一致**：虫穴 0x5c675569、含水层钻机 0x559ed17d、地面全地形采集钻机 0xb43d10db、强钻炸药 0x2ab17685、C4背包 0xa542131e、货车 0x22aaa59c、运输舰 0x17ea3b79、普通样本 0x2925099b、地狱火炸弹 0xef0d2866、绝地潜兵假人 0x38748b7f、“虫窝破裂者”钻机 0x250dac28、情报 0x1b8af4e8、闪电尖塔 0x1d722190、移动工厂 0x44c36f68、“飞鹰”风暴 0x74cdc664、“飞鹰”空袭 0x5846c517 等。
- **无候选项的通行处理**：虫族 TCS、无人机、战斗步行机甲、舱面事务官、飞鹰飞行员、火力支援员、舵手、后勤事务官等，均在译稿备注中给出同版本用语或同批体例依据；未发现明显错译。

## 三、明确问题（建议返工或统一）

| 组号 | example_id | 英文 | 旧译 | 建议 | 依据 |
| --- | --- | --- | --- | --- | --- |
| 61 | enemies/manned_turret | E/MG-101 HMG Emplacement - Manned Turret | E/MG-101 重机枪部署支架 - 有人炮塔 | E/MG-101 重机枪部署支架 - 载人炮塔 | 同版本 `MANNED` 作「载人」0x1352ca38；实体第 2 批同词条 `Manned Turret` 已作「载人炮塔」；同一术语在本批与第 2 批两译，须统一为「载人」 |
| 62 | enemies/manned_turret_discoverable | E/MG-101 HMG Emplacement - Manned Turret Discoverable | E/MG-101 重机枪部署支架 - 有人炮塔（可发现） | E/MG-101 重机枪部署支架 - 载人炮塔（可发现） | 同上 |
| 19–29 | enemies/cha_battlefront_seaf 等 11 条 | Battlefront SEAF / 2 / 3 / 4 / Leader / Leader 2 / Medic / Medic 2 / Medic 3 / Specialist / Specialist 2 | 前线武装部队（及队长/医疗兵/专家变体） | 前线超级地球武装部队（及相应变体） | SEAF 已定「超级地球武装部队」：游戏串 0xa9cc6b83「SEAF soldiers」→「超级地球武装部队士兵」；「战斗前线」0xe358dc88；现译只留「武装部队」丢失阵营全称，与已定术语不符。若负责人同意缩略，请登记为定稿口径并全系列统一 |
| 95 | enemies/unnamed_entity_0532 | Habs Barrel Fuel | 栖地燃料桶 | 本批保留「栖地燃料桶」；建筑批「居住区」统一改「栖地」 | 同版本 `HABITAT RED-2`＝「栖地红-2」0x49ca4fc6，「居住区」无同版本字符串支持；同一名称在建筑第 2 批 `Explosive Barrel - Habs Barrel Fuel`（enemies/habs_barrel_fuel）作「爆炸桶 - 居住区燃料桶」，两批 Habs 口径冲突，需在建筑批二审一并修正 |

## 四、待裁定项

| 组号 | example_id | 英文 | 旧译 | 候选/建议 | 待裁定点与依据 |
| --- | --- | --- | --- | --- | --- |
| 15 | enemies/ammo_rack | Ammo Rack | 弹药架 | 若即 SEAF 炮兵弹药架→「炮弹挂架」；否则保留「弹药架」 | 同版本 `SEAF Artillery Ammo Rack`＝「超级地球武装部队炮弹挂架」0x4abb470d；本批「生命包架」、第 2 批「武器架」、组 85「补给架」用「架」，需确认对象身份并统一 rack 口径 |
| 49 | enemies/directional_energy_shield | Directional Energy Shield | 定向能量护盾 | 保留全名，或按已定装备名简作「定向护盾」 | 同版本 `Directional Shield`（SH-51）＝「定向护盾」0xb5e2098b；本对象为内部全名，是否简称待定 |
| 78 | enemies/unnamed_entity_0237 | Encounter Ship Landed Shield | 遭遇战飞船降落护盾 | 「着陆护盾」 | 无同对象字符串；`Landed` 与同版「已降落运输舰」用「降落」、此处作护盾状态词，需定「降落/着陆」口径 |
| 87 | enemies/mine_shark | G/40-K Melta Mine - Mine Shark | G/40-K 热熔地雷 - Mine Shark | 保留英文 或 译「雷鲨」 | 无同版本中文串；本批其余变体均译，是否按内部代号整段保留待裁定 |
| 69 | enemies/eagle_airstrike_smoke | Eagle Storm - Eagle Airstrike Smoke | “飞鹰”风暴 - “飞鹰”烟雾攻击 | 保留，或改「“飞鹰”烟雾空袭」 | 现译借用另一战备官方名 `Eagle Smoke Strike`＝「“飞鹰”烟雾攻击」0x7c6bd375；源名为 `Airstrike Smoke`，是否允许借用他战备官方名待定 |
| 101 | enemies/helldiver_dummy_rts | Helldiver Dummy Rts | 绝地潜兵假人（RTS） | 保留 RTS，或确认含义后译出 | `Rts` 无同版本中文串，含义未确认（RTS 视角/测试标记），保留内部标识是否可接受待裁定 |
| 34 | enemies/cargo_car | Cargo Truck - Cargo Car | 货车 - 货运车 | 若指车厢则「货运车厢」 | `Cargo Truck` 已有官方「货车」0x22aaa59c；`Cargo Car` 无同对象候选，需确认是整车还是车厢后定名 |

## 五、汇总

- 覆盖：110/110 组（源队列与译稿逐行一致），有候选 50 组、无候选 60 组。
- 明确问题：4 项，涉及 14 组（61、62、19–29、95）。
- 待裁定项：7 项，涉及 7 组（15、34、49、69、78、87、101）。
- 其余组通过：官方候选逐字采用，变体/编号/左右/性别标记保留，术语与装备表、共用字段稿及相邻批次一致。
- 本报告只记录覆盖范围、明确问题与待裁定项，未抄录全部条目。
