# HellForge Editor 0.4.2 其他实体名称简中一审意见（第 1 批）

- 背景：本批一审原会话两次未返回，报告未落盘。本报告按第 1 批 110 组重做一审，**不改动原译稿**，只读译稿与队列；原稿如无二审裁定，仍以 `work/trial/catalog-entity-names-entities-1-draft.tsv` 为准。
- 审校对象：
  - 译稿：`work/trial/catalog-entity-names-entities-1-draft.tsv`，110 条数据行（文件 111 行含表头），SHA-256 `747D675A03B26A63DA44DAED518F46FF2FD84D276C8863CE2E40E7B592D7C102`；与构建用 `work/build/editor-0.4.2/catalog-entity-names-entities-1-translated.tsv` 逐行相同、SHA-256 相同。
  - 队列：`work/build/editor-0.4.2/catalog-entity-names-entities-1-queue.tsv`，110 条数据行，SHA-256 `F72F26ED6DD407AA6721CDCDCD19BF60742FE28389959702AF8CFB982974187A`。
- 基线：Editor 0.4.2、游戏构建 `25480438`。证据取自队列候选（`装备译表`/`base`/`variant`/`full`，均含 0x 字符串 ID）、译稿 note 引用，以及 `work/build/editor-0.4.2/game-text-index.json`（us/sc）的关键词定点检索。
- 参考：`catalog-equipment-names-draft.csv`（型号与装备前缀）、`catalog-entity-names-factions-draft.csv`、建筑名称第 1–4 批译稿及两份一审报告（跨批口径）、`terminology-pending.json`、第 2 批实体名称译稿。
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
| 数字与编号 | 42 组含数字或型号标记；2/3/4、01（多处）、Mk2、Entry 编号全部保留，无丢号改号 |
| 型号与装备前缀 | 24 组含型号/系列前缀（A/…、E/…、EXO-…、FX-12、G/…、M-102），逐字比对 `catalog-equipment-names-draft.csv` 全部一致 |
| 两段式名称 | 34 组源名含 ` - ` 第二段；33 组保留分隔并译出，第 59 组两段同义按「Military Uplink Terminal」先例合并，处理可接受 |
| 阵营 | 队列 94 super_earth、4 terminids、1 automatons、2 illuminate、9 空；译名只在源文含阵营词时加「虫族」（组 31），其余未擅自补阵营词 |
| 部件/第二段术语 | 机炮 0x2b564d8e、高射炮 0x3a956c28、火焰喷射器 0x73bfaa70、榴弹发射器 0x1acc8d1a、反坦克炮 0x6d9d6876、战斗步行机甲 0xc2ce84c2、爆破者 0xec24375a、强袭虫 0x4d7811ff、静电场 0x3688bcf3、载人 0x1352ca38 等均与同版本/既有表核对 |

## 二、明确错项（A1–A2）

| 编号 | 组号 | 原文 | 现译 | 建议 | 依据 |
| --- | --- | --- | --- | --- | --- |
| A1 | 17 | `Avatar Helldiver` | 绝地潜兵化身 | 改为「绝地潜兵游戏形象」；如嫌长可作「绝地潜兵形象」，但应保留「形象」词根 | 同版本 `AVATAR` 官方简中为「游戏形象」（0x6d482e75）；`Helldiver` 同版本作「绝地潜兵」（0x38748b7f）。译稿 note「无同版本名称候选」与索引不符，按项目「已有游戏简中直接采用」规则应修订 |
| A2 | 61、62 | `E/MG-101 HMG Emplacement - Manned Turret` / `… Manned Turret Discoverable` | E/MG-101 重机枪部署支架 - 有人炮塔 / …有人炮塔（可发现） | 改为「载人炮塔」/「载人炮塔（可发现）」 | 同版本 `MANNED` 作「载人」（0x1352ca38）；第 2 批实体名称同词条 `Manned Turret` 已作「载人炮塔」；同词条在本批与第 2 批两译，须统一为「载人」 |

说明：除 A1、A2 外，110 组未发现整段错译、漏译、错用旧译、型号/编号丢失或第二段与第一段指代错位。B/备查项均为用词口径或待核事项，不影响「可以按现稿继续制作」。

## 三、逐段核对结果

| 段 | 组号 | 通过 | 明确错项 | 待裁定 | 备查 |
| --- | --- | --- | --- | --- | --- |
| 1 | 1–30 | 14 | 1（A1 组 17） | 15（B1–B5：组 5、8、13、15、19–29） | 0 |
| 2 | 31–60 | 27 | 0 | 1（B6 组 49） | 2（组 34、52） |
| 3 | 61–90 | 21 | 2（A2 组 61、62） | 4（B7–B10：组 69、78、86、90） | 3（组 64、72、87） |
| 4 | 91–110 | 18 | 0 | 1（B9 组 97） | 1（组 101） |
| 合计 | 110 | 80 | 3 组 / 2 项 | 21 组 / 10 项 | 6 组 |

- 第 1 段：型号与装备译表逐字一致；`Admiral`（0xf811fabe）、`Deck Officer`（0x4ebdc5b7）、`Medic`（0x54538873）、`Specialist`（0x230c1d72）均有同版本串；`AA Turret` 官方串见 B3；Battlefront SEAF 11 组结构正确、编号保留（缩略口径见 B5）。
- 第 2 段：`Bug Hole`（0x5c675569）、`Cannon Turret`（0x1c80c492）、`Common Sample`（0x2925099b）、`Drilling Charge`（0x2ab17685）、`Dropship`（0x17ea3b79）、E/GL-21（0xd8134b68）、E/MG-101（0x055e41b8）等候选均直接采用；战斗步行机甲 8 个部件与无人机 7 型按官方说明串回证（0xfa5ffa6e、0x462b340b、0x11afef76 等）；E/AT-12 合并可接受。
- 第 3 段：EXO-45/49/51/55 前半与装备译表一致，后半 `Combat Walker` 用 0xc2ce84c2；Eagle 系 0x74cdc664、0x5846c517、0x7c6bd375、0x3f0bd05a、0x4c390788、0x28671978、0x17568c81 均按官方串；`Factory Strider` 0x44c36f68、`Mine Shark` 前半 0xe8675710、`Shield` 0xd893d644 均正确。
- 第 4 段：`Gatling Sentry` 0x23ca4df2、`GATER` 0xb43d10db、`Oil Rig` 0xf1f08f2f（任务文本）、`HABITAT` 0x49ca4fc6、`Health Pack` 0xd48e8ebd/0x10f3dffd、`Hellbomb` 0xef0d2866、`Helldiver Dummy` 0x38748b7f、`Hive Breaker Drill` 0x250dac28、`Intel` 0x1b8af4e8、`LAV` 0xe8adb2c4、`Lightning Spire` 0x1d722190、`M-102 Gunner FRV` 0x0bba93e8 均核对无误。

## 四、待裁定（B1–B10，需二审或总验收定口径）

| 编号 | 组号 | 原文 | 现译 | 建议 | 依据 |
| --- | --- | --- | --- | --- | --- |
| B1 | 5 | `A/G-16 Gatling Sentry - Power Generated Gatling Turret` | A/G-16 加特林哨戒炮 - 电力驱动加特林炮塔 | 与建筑批统一「Power Generated」：或本组简作「电力加特林炮塔」，或建筑批改「电力驱动大门」；二选一后全项目同步 | 建筑名称第 3 批 `Power Generated Gate` → 「电力大门」（本批译稿已引）；译稿 note 自标待二审 |
| B2 | 8 | `A/LAS-98 Laser Sentry - Laser Cannon Turret` | A/LAS-98 激光哨戒炮 - 激光炮塔 | 采用官方 `Laser Cannon`=「激光大炮」（0x7c9181ba）作「激光大炮炮塔」；若确认简作「激光炮塔」，在 note 写明省略理由 | 0x7c9181ba；译稿 note 自标「待二审」 |
| B3 | 13 | `AA Turret` | 防空炮台 | 与建筑批第 1 批 `Anti-air Emplacement - AA Emplacement`→「防空炮台」（0xb0400295）显示名完全相同（不同对象、不同阵营）。建议本组改「防空炮塔」区分；若维持官方任务文本用语，则在总验收登记同名异物 | 0xb0400295、0xbe90060b；建筑批第 1 批译稿 |
| B4 | 15 | `Ammo Rack` | 弹药架 | 确认 `Rack` 用「架」还是「挂架」：同版本 `SEAF Artillery Ammo Rack` 作「超级地球武装部队炮弹挂架」（0x4abb470d），共用字段说明用「挂架共享」「生命包架」 | 0x4abb470d；`catalog-helldiver-fields-draft.csv` 挂架说明；译稿 note 自标待核 |
| B5 | 19–29 | `Battlefront SEAF` 及 Leader/Medic/Specialist 变体（11 条） | 前线武装部队（及队长/医疗兵/专家变体） | 缩略口径待定：游戏对白大量以「武装部队」指 SEAF（0x04d95904 等），现译可保留并登记为缩略定稿；若要求全称，则 11 组统一改「前线超级地球武装部队」 | 0xa9cc6b83「超级地球武装部队士兵」；0x04d95904 等「武装部队」；0xe358dc88「战斗前线」 |
| B6 | 49 | `Directional Energy Shield` | 定向能量护盾 | 保留全名，或按已定装备名简作「定向护盾」（0xb5e2098b）；同时与同版本「能量护盾」（0xd9414762）用语协调 | 0xb5e2098b、0xd9414762；译稿 note 自标待二审 |
| B7 | 69 | `Eagle Storm - Eagle Airstrike Smoke` | “飞鹰”风暴 - “飞鹰”烟雾攻击 | 保留，或改「“飞鹰”烟雾空袭」；需确认是否允许借用另一战备官方名 `Eagle Smoke Strike`＝「“飞鹰”烟雾攻击」（0x7c6bd375）作内部载荷名 | 0x7c6bd375；译稿 note 自标待二审 |
| B8 | 78 | `Encounter Ship Landed Shield` | 遭遇战飞船降落护盾 | 与建筑批第 2 批 `Encounter Ship Landed Door Shield`→「遭遇飞船降落舱门护盾」统一前缀与 `Landed` 语序：如「遭遇飞船（已降落）护盾」（与 1–2 批一审 B23 一并处理）；并定 Ship 用「飞船」还是「舰船」 | 建筑批第 2 批译稿；1–2 批一审 B23；`Landed` 同族作「已降落」（`Automaton Dropship - Landed Dropship`→「机器人运输舰 - 已降落运输舰」）；0x1c4c784f「遭遇战」、0x03be9af2「舰船」 |
| B9 | 86、97 | `Fusion Repeater` / `Heavy Fusion Repeater` | 聚变连发器 / 重型聚变连发器 | `Fusion` 有官方「聚变」0x10b89e2c；`Repeater` 全项目无简中依据，现译「连发器」可作暂译，但建议与「中继器/连发枪」等候选一并交总验收 | 0x31e7b18c、0x5a516f01、0x5e0e09b3、0xd815db5e 四串均无简中；0x10b89e2c |
| B10 | 90 | `Gate` | 大门 | 倾向保留「大门」：目录页仅 Size & Geometry/Shield，是带护盾实体，与 `WARP GATEWAY`＝「传送门」0x04961292 的生成器对象不同。若二审对照定位确认即光能者传送门，则改「传送门」；同时可参考「鱿鱼传送门」0x409ae4ff、建筑批第 4 批 `Warp Gateway`→「传送门」 | 0x04961292、0x409ae4ff、建筑批第 4 批译稿；本对象目录页仅 Size & Geometry/Shield |

## 五、备查（低风险暂译，保留现译，不阻塞制作）

| 组号 | 原文 | 现译 | 说明 |
| --- | --- | --- | --- |
| 34 | `Cargo Truck - Cargo Car` | 货车 - 货运车 | 前半官方 0x22aaa59c；若对象指车厢可作「货运车厢」，现译可保留 |
| 52 | `Drone Base` | 无人机基础型 | 阵营批变体用「基础型」（`Cannon Turret - Turret Base`）、独立对象用「基座」（`Tank Turret Base`），本对象带攻击/伤害区组件，倾向变体，现译可保留 |
| 64 | `EXO-49 Emancipator Exosuit - Combat Walker Obsidian` | EXO-49 “解放者”外骨骼装甲 - 黑曜石战斗步行机甲 | 「黑曜石」为内部代号暂译，同版本无对应名称串 |
| 72 | `Eagle Storm - Eagle Gunpods` | “飞鹰”风暴 - “飞鹰”机炮吊舱 | 官方 `pod` 在 0x28671978 作「巢」；载荷名「吊舱」可保留，术语与载具批导弹挂载一并看 |
| 87 | `G/40-K Melta Mine - Mine Shark` | G/40-K 热熔地雷 - Mine Shark | 全批唯一整段英文名；保留或译「地雷鲨」，在总验收保留英文项清单列明 |
| 101 | `Helldiver Dummy Rts` | 绝地潜兵假人（RTS） | 内部标记含义未确认，保留 RTS |

## 六、跨批一致性与回填建议

| 项目 | 本批 | 其他批 | 建议 | 依据 |
| --- | --- | --- | --- | --- |
| Habs | 组 95「栖地燃料桶」 | 建筑批第 2 批 Habs Forklift/Lamp Wall/Barrel Fuel 均作「居住区」 | 以本批「栖地」为准，建筑批回改「栖地」 | 同版本 `HABITAT`→「栖地」（0x49ca4fc6）；3–4 批一审 B27 曾记「居住区」待定 |
| Encounter Ship | 组 78「遭遇战飞船」 | 建筑批第 2 批「遭遇飞船」 | 统一前缀（B8） | 1–2 批一审 B23 |
| Power Generated | 组 5「电力驱动」 | 建筑批第 3 批「电力」 | 统一（B1） | 建筑批第 3 批译稿 |
| 防空炮台 | 组 13 | 建筑批第 1 批 `AA Emplacement` 同译 | 处理同名异物（B3） | 0xb0400295 |
| Manned | 组 61/62「有人」 | 第 2 批同词条「载人」 | 统一「载人」（A2） | 0x1352ca38 |
| Ship | 组 78 note 引「舰船」但取「飞船」 | 建筑批第 2 批「飞船」 | 与 B8 一并定「飞船/舰船」 | 0x03be9af2「舰船」；两词同版本并存 |
| pod | 组 72「吊舱」 | 官方「火箭巢」0x28671978 | 与载具批导弹挂载术语一并看（备查） | 0x28671978；`terminology-pending.json` |
| Turret | 本批内部部件用「炮塔」，正式名用「炮台」（AA/Cannon） | 建筑批「Gazer - Turret 01」→「炮塔」；官方「Bunker Turret」→「碉堡炮台」（0x0415b38e） | 维持「正式名从官方、内部部件用炮塔」现状，总验收登记该双口径 | 0x0415b38e、0x1c80c492、建筑批第 2 批 |

## 七、保留英文项（供总验收清单引用）

- 型号/系列前缀：`A/AC-8`、`A/ARC-3`、`A/FLAM-40`、`A/G-16`、`A/GM-17`、`A/LAS-98`、`A/M-12`、`A/M-23`、`A/MG-43`、`A/MLS-4X`、`E/AT-12`、`E/GL-21`、`E/MG-101`、`EXO-45/49/51/55`、`FX-12`、`G/40-K`、`G/SH-39`、`M-102`（与装备译表一致）。
- `Mk2`（组 18）、`TCS`（组 31，官方保留缩写）、`GPMG`（组 11，载具表「士兵机枪（FLM）」同体例）、`RTS`（组 101，内部标记含义未确认）、`Mine Shark`（组 87，备查）。
- merge 脚本追加的 ` - 条目NNNN`（58 个无名对象），属对象编号，不译。

## 八、总体意见

- 110 组全部逐组核对；**通过 80 组，明确错项 2 项（3 组：A1 组 17，A2 组 61、62）**，待裁定 10 项覆盖 21 组（B1–B10），备查 6 组。另有 8 项跨批统一建议。未发现整段漏译、旧译错用、型号丢失或第二段指代错位；队列候选采用率 100%（除 note 已说明的他物候选取舍）。
- 优先级建议：先处理 A2（`MANNED`→「载人」，同时影响第 2 批同词条）与 A1（同版本官方词已有）；B3（同名异物）、B5（SEAF 缩略）、B8（跨批前缀）影响编辑器列表辨识，建议二审优先；B1/B2/B6/B9 属术语统一，可随建筑批、载具批一并裁定；备查项按现稿继续制作，留到总验收。
- 本报告只提交一审意见：原译稿、队列及构建产物均未改动（SHA-256 见文首）；本文件为本轮唯一新增文件。
