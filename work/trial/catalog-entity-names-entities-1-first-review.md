# HellForge Editor 0.4.2 其他实体名称简中一审意见（第 1 批）

- 背景：本批一审原会话两次未返回、报告未落盘。本报告按第 1 批 110 组重做一审，**不改动原译稿**，只读译稿与队列；原稿如无二审裁定，仍以 `work/trial/catalog-entity-names-entities-1-draft.tsv` 为准。
- 审校对象：
  - 译稿：`work/trial/catalog-entity-names-entities-1-draft.tsv`，110 条数据行（文件 111 行含表头），SHA-256 `747D675A03B26A63DA44DAED518F46FF2FD84D276C8863CE2E40E7B592D7C102`；与构建用 `work/build/editor-0.4.2/catalog-entity-names-entities-1-translated.tsv` 逐行相同、SHA-256 相同。
  - 队列：`work/build/editor-0.4.2/catalog-entity-names-entities-1-queue.tsv`，110 条数据行，SHA-256 `F72F26ED6DD407AA6721CDCDCD19BF60742FE28389959702AF8CFB982974187A`。
- 基线：Editor 0.4.2、游戏构建 `25480438`。证据取自队列候选（`装备译表`/`base`/`variant`/`full`，格式均含 0x 字符串 ID）、译稿 note 引用，以及 `work/build/editor-0.4.2/game-text-index.json`（us/sc）的关键词定点检索。
- 参考：`catalog-equipment-names-draft.csv`（型号与装备前缀）、`catalog-entity-names-factions-draft.csv`、建筑名称第 1–4 批译稿及两份一审报告（跨批口径）、`terminology-pending.json`。
- 方法：先做程序化完整性核对（行序、候选采用、型号/编号、字符串 ID 可解析性、引文比对、跨批同名），再按对象族逐组对照；对可疑术语只在 25480438 索引里按关键词检索命中项，不整包读入大 JSON。合理暂译不逐条复述。
- 范围：只读上述两个输入；只写本报告；未修改译稿、队列或构建产物，未联网，未操作源安装。

## 一、覆盖与完整性核对

| 项目 | 结果 |
| --- | --- |
| 数据行 | 110 / 110 组逐组核对（组号即队列与译稿数据行序号） |
| 行序 | 译稿 source 列与队列逐行一致，0 错位、0 缺行、0 多余行 |
| 列与空值 | 每行 3 列（source / translation / note），无空译、无空注 |
| 重复 | 110 条完整译名互不相同；source 无重复 |
| 展开对象 | 110 个基础名经 merge 脚本展开为 **145 个目录对象**，其中 58 个为 `- Entry NNNN` 无名对象，脚本按 ` - 条目NNNN` 追加，未丢编号 |
| 队列候选 | 50 组带候选（23 组装备译表、27 组 base/variant/full），共 71 个候选串/ID；49 组候选全部落译，第 18 组多出的「装有化学武器的背包」（0x8a008870）经 note 判为他物未采用，属正确取舍 |
| note 游戏串 | note 共引用 108 个唯一字符串 ID，全部可在 25480438 索引解析；脚本比对引号内用语与所引串，不一致处均为型号前缀（来自装备译表）、跨批引用或未注 ID 的术语，未发现把所引串内容写错的情况 |
| note 粒度 | 8 组「“飞鹰”风暴」系只注 0x74cdc664，队列另给同文 0x19573ab4、0xc63ec26b；同文重复，不影响判定（建议二审核对时知悉） |
| 编号保留 | 2/3/4、01（多处）、Mk2、Entry 编号全部保留，无丢号改号 |
| 型号与装备前缀 | 24 组含型号/系列前缀（A/…、E/…、EXO-…、FX-12、G/…、M-102），逐字比对 `catalog-equipment-names-draft.csv` 全部一致 |
| 两段式名称 | 34 组源名含 ` - ` 第二段；33 组保留分隔并译出，第 59 组两段同义按「Military Uplink Terminal」先例合并，处理可接受 |
| 阵营 | 队列 94 super_earth、4 terminids、1 automatons、2 illuminate、9 空；译名只在源文含阵营词时加「虫族」（组 31），其余未擅自补阵营词 |
| 部件/第二段术语 | 机炮 0x2b564d8e、高射炮 0x3a956c28、火焰喷射器 0x73bfaa70、榴弹发射器 0x1acc8d1a、反坦克炮 0x6d9d6876、战斗步行机甲 0xc2ce84c2、爆破者 0xec24375a、强袭虫 0x4d7811ff、静电场 0x3688bcf3 等均与同版本/既有表一致 |

## 二、明确错项（A1）

| 编号 | 组号 | 原文 | 现译 | 建议 | 依据 |
| --- | --- | --- | --- | --- | --- |
| A1 | 17 | `Avatar Helldiver` | 绝地潜兵化身 | 改为「绝地潜兵游戏形象」；如嫌长可作「绝地潜兵形象」，但应保留「形象」词根 | 同版本 `AVATAR` 官方简中为「游戏形象」（0x6d482e75）；`Helldiver` 同版本作「绝地潜兵」（0x38748b7f）。译稿 note「无同版本名称候选」与索引不符，按项目「已有游戏简中直接采用」规则应修订 |

说明：除 A1 外，110 组未发现整段错译、漏译、错用旧译、型号/编号丢失或第二段与第一段指代错位。以下 B 项均为用词口径或待核事项，不影响「可以按现稿继续制作」。

## 三、逐段核对结果

| 段 | 组号 | 通过 | 明确错项 | 待裁定/待核 | 本段要点 |
| --- | --- | --- | --- | --- | --- |
| 1 | 1–30 | 25 | 1（A1 组 17） | 4（组 5、8、13、15） | 哨戒炮系列前缀全对；AA/角色/背包术语与官方串一致；Battlefront SEAF 11 组结构正确、编号保留 |
| 2 | 31–60 | 29 | 0 | 1（组 52） | 虫族 TCS、C4、加农炮台、货车、战斗步行机甲 8 个部件、无人机 7 型均按官方词根；E/AT-12 合并可接受 |
| 3 | 61–90 | 24 | 0 | 6（组 64、72、78、86、87、90） | EXO 四型、E/MG-101、Eagle 风暴 9 组、FX-12 均正确；第二段内部名按批内体例处理 |
| 4 | 91–110 | 19 | 0 | 1（组 97，与组 86 同一术语） | 加特林、GATER、石油钻机、栖地、生命包、地狱火炸弹、假人、M-102 等均有官方串或既有表支持 |

- 第 1 段：型号与装备译表逐字一致；`Admiral`（0xf811fabe）、`Deck Officer`（0x4ebdc5b7）、`Medic`（0x54538873）、`Specialist`（0x230c1d72）均有同版本串；`AA Turret` 的官方串（0xb0400295、0xbe90060b）见 B3。
- 第 2 段其余 29 组：`Bug Hole`（0x5c675569）、`Cannon Turret`（0x1c80c492）、`Common Sample`（0x2925099b）、`Drilling Charge`（0x2ab17685）、`Dropship`（0x17ea3b79）、E/GL-21（0xd8134b68）、E/MG-101（0x055e41b8）等候选均直接采用；无人机各型以同版本说明串回证（0xfa5ffa6e、0x462b340b、0x11afef76 等）。
- 第 3 段其余 24 组：EXO-45/49/51/55 前半与装备译表一致，后半 `Combat Walker` 用 0xc2ce84c2；Eagle 系 0x74cdc664、0x5846c517、0x7c6bd375、0x3f0bd05a、0x4c390788、0x28671978、0x17568c81 均按官方串；`Factory Strider` 0x44c36f68、`Mine Shark` 前半 0xe8675710、`Shield` 0xd893d644 均正确。
- 第 4 段其余 19 组：`Gatling Sentry` 0x23ca4df2、`GATER` 0xb43d10db、`Oil Rig` 0xf1f08f2f（任务文本）、`HABITAT` 0x49ca4fc6、`Health Pack` 0xd48e8ebd/0x10f3dffd、`Hellbomb` 0xef0d2866、`Helldiver Dummy` 0x38748b7f、`Hive Breaker Drill` 0x250dac28、`Intel` 0x1b8af4e8、`LAV` 0xe8adb2c4、`Lightning Spire` 0x1d722190、`M-102 Gunner FRV` 0x0bba93e8 均核对无误。

## 四、待裁定与待核（B1–B11）

| 编号 | 组号 | 原文 | 现译 | 建议 | 依据 |
| --- | --- | --- | --- | --- | --- |
| B1 | 5 | `A/G-16 Gatling Sentry - Power Generated Gatling Turret` | A/G-16 加特林哨戒炮 - 电力驱动加特林炮塔 | 与建筑批统一「Power Generated」：或本组简作「电力加特林炮塔」，或建筑批改「电力驱动大门」；二选一后全项目同步 | 建筑名称第 3 批 `Power Generated Gate` → 「电力大门」（本批译稿已引）；译稿 note 自标待二审 |
| B2 | 8 | `A/LAS-98 Laser Sentry - Laser Cannon Turret` | A/LAS-98 激光哨戒炮 - 激光炮塔 | 采用官方 `Laser Cannon`=「激光大炮」（0x7c9181ba）作「激光大炮炮塔」；若确认简作「激光炮塔」，在 note 写明省略理由 | 0x7c9181ba；译稿 note 自标「待二审」 |
| B3 | 13 | `AA Turret` | 防空炮台 | 与建筑批第 1 批 `Anti-air Emplacement - AA Emplacement`→「防空炮台」（0xb0400295）显示名完全相同（不同对象、不同阵营）。建议本组改「防空炮塔」区分；若维持官方任务文本用语，则在总验收登记同名异物 | 0xb0400295、0xbe90060b；建筑批第 1 批译稿 |
| B4 | 15 | `Ammo Rack` | 弹药架 | 确认 `Rack` 用「架」还是「挂架」：同版本 `SEAF Artillery Ammo Rack` 作「超级地球武装部队炮弹挂架」（0x4abb470d），共用字段说明用「挂架共享」「生命包架」 | 0x4abb470d；`catalog-helldiver-fields-draft.csv` 挂架说明；译稿 note 自标待核 |
| B5 | 52 | `Drone Base` | 无人机基础型 | 确认 `Base` 是变体「基础型」还是独立「基座」：阵营批 `Cannon Turret - Turret Base`→「加农炮台 - 基础型」用变体，`Tank Turret Base`→「坦克炮塔基座」用基座；本对象带攻击/伤害区组件，倾向变体，建议二审确认 | `catalog-entity-names-factions-draft.csv`；本对象目录页含 Damage Zones/Attacks |
| B6 | 64 | `EXO-49 Emancipator Exosuit - Combat Walker Obsidian` | EXO-49 “解放者”外骨骼装甲 - 黑曜石战斗步行机甲 | 「黑曜石」为内部代号暂译；同版本无 `Obsidian` 名称串，建议保留并登记，或在总验收确认代号译名 | 0x0af4407c（前半）；`Obsidian` 仅见无关剧情文本 |
| B7 | 72 | `Eagle Storm - Eagle Gunpods` | “飞鹰”风暴 - “飞鹰”机炮吊舱 | 确认 pod 口径：同版本 `Eagle 110mm Rocket Pods` 作「“飞鹰”110mm火箭巢」（0x28671978），`pod` 在官方串作「巢」；`Gunpods` 用「吊舱」还是「炮巢」需与载具批 `vehicle_missile_pods`（导弹舱/吊舱）一并定 | 0x28671978；`terminology-pending.json` 载具导弹挂载项 |
| B8 | 78 | `Encounter Ship Landed Shield` | 遭遇战飞船降落护盾 | 与建筑批第 2 批 `Encounter Ship Landed Door Shield`→「遭遇飞船降落舱门护盾」统一前缀与 `Landed` 语序，建议「遭遇飞船（已降落）护盾」（与 1–2 批一审 B23 一并处理） | 建筑批第 2 批译稿；1–2 批一审 B23；`Landed` 在建筑批同族作「已降落」（`Automaton Dropship - Landed Dropship`→「机器人运输舰 - 已降落运输舰」）；0x1c4c784f「遭遇战」、0x03be9af2「舰船」 |
| B9 | 86、97 | `Fusion Repeater` / `Heavy Fusion Repeater` | 聚变连发器 / 重型聚变连发器 | `Fusion` 有官方「聚变」0x10b89e2c；`Repeater` 全项目无简中依据，现译「连发器」可作暂译，但建议与「中继器/连发枪」等候选一并交总验收 | 0x31e7b18c、0x5a516f01、0x5e0e09b3、0xd815db5e 四串均无简中；0x10b89e2c |
| B10 | 87 | `G/40-K Melta Mine - Mine Shark` | G/40-K 热熔地雷 - Mine Shark | 全批唯一整段保留的英文名（GPMG、RTS 为缩写，不属同类）。建议译「地雷鲨」（暂译）或按「保留必要内部标识」在总验收清单列明；不宜默不作声地混排 | 0xe8675710（前半）；`Mine Shark` 无同版本简中 |
| B11 | 90 | `Gate` | 大门 | 对象阵营为光能者且仅有护盾组件。若为光能者传送门，应改「传送门」；若为着陆遭遇舰的舱门/大门，则保留「大门」。建议二审对照目录定位确认后定；同版本 `WARP GATEWAY`=传送门 0x04961292、`Squid warp gate`=鱿鱼传送门 0x409ae4ff、建筑批第 4 批 `Warp Gateway`→「传送门」 | 0x04961292、0x409ae4ff、建筑批第 4 批译稿；本对象目录页仅 Size & Geometry/Shield |

## 五、跨批一致性与回填建议

| 项目 | 本批 | 其他批 | 建议 | 依据 |
| --- | --- | --- | --- | --- |
| Habs | 组 95「栖地燃料桶」 | 建筑批第 2 批 Habs Forklift/Lamp Wall/Barrel Fuel 均作「居住区」 | 以本批「栖地」为准，建筑批回改「栖地」 | 同版本 `HABITAT`→「栖地」（0x49ca4fc6）；3–4 批一审 B27 曾记「居住区」待定 |
| Encounter Ship | 组 78「遭遇战飞船」 | 建筑批第 2 批「遭遇飞船」 | 统一前缀（B8） | 同上；1–2 批一审 B23 |
| Power Generated | 组 5「电力驱动」 | 建筑批第 3 批「电力」 | 统一（B1） | 建筑批第 3 批译稿 |
| 防空炮台 | 组 13 | 建筑批第 1 批 `AA Emplacement` 同译 | 处理同名异物（B3） | 0xb0400295 |
| Ship | 组 78 note 引「舰船」但取「飞船」 | 建筑批第 2 批「飞船」 | 与 B8 一并定「飞船/舰船」 | 0x03be9af2「舰船」；两词同版本并存 |
| pod | 组 72「吊舱」 | 官方「火箭巢」0x28671978 | 与 B7、载具批挂载术语一并定 | 0x28671978；`terminology-pending.json` |
| Turret | 本批内部部件用「炮塔」，正式名用「炮台」（AA/Cannon） | 建筑批「Gazer - Turret 01」→「炮塔」；官方「Bunker Turret」→「碉堡炮台」（0x0415b38e） | 维持「正式名从官方、内部部件用炮塔」现状，总验收登记该双口径 | 0x0415b38e、0x1c80c492、建筑批第 2 批 |

## 六、保留英文项（供总验收清单引用）

- 型号/系列前缀：`A/AC-8`、`A/ARC-3`、`A/FLAM-40`、`A/G-16`、`A/GM-17`、`A/LAS-98`、`A/M-12`、`A/M-23`、`A/MG-43`、`A/MLS-4X`、`E/AT-12`、`E/GL-21`、`E/MG-101`、`EXO-45/49/51/55`、`FX-12`、`G/40-K`、`G/SH-39`、`M-102`（与装备译表一致）。
- `Mk2`（组 18）、`TCS`（组 31，官方保留缩写）、`GPMG`（组 11，载具表「士兵机枪（FLM）」同体例）、`RTS`（组 101，内部标记含义未确认）、`Mine Shark`（组 87，见 B10）。
- merge 脚本追加的 ` - 条目NNNN`（58 个无名对象），属对象编号，不译。

## 七、总体意见

- 110 组全部逐组核对；**通过 97 组，明确错项 1 项（A1）**，待裁定/待核 11 项覆盖 12 组（B1–B11），另有 7 项跨批统一建议。未发现整段漏译、旧译错用、型号丢失或第二段指代错位；队列候选采用率 100%（除 note 已说明的他物候选取舍）。
- 优先级建议：先处理 A1（同版本官方词已有）；B3（同名异物）与 B8（跨批前缀）影响编辑器列表辨识，建议二审优先；B1/B2/B7 属术语统一，可随建筑批、载具批一并裁定；其余待核项可按现稿继续制作，留到总验收集中裁定。
- 本报告只提交一审意见：原译稿、队列及构建产物均未改动（SHA-256 见文首）；本文件为本轮唯一新增文件。
