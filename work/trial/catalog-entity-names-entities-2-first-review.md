# HellForge Editor 0.4.2「其他实体」显示名简中一审意见（第 2 批）

- 工单：实体显示名第 2 批独立一审（Editor 0.4.2 浏览、搜索、引用页）。
- 审校对象：`work/trial/catalog-entity-names-entities-2-draft.tsv`，110 条数据行（文件 111 行），SHA-256 `F62AD3B833D08FF5AF47C9EA2AAA89AE0CD9364CE78E36AC97A03AA2DDEC1E32`。
- 队列：`work/build/editor-0.4.2/catalog-entity-names-entities-2-queue.tsv`，110 行（文件 111 行），SHA-256 `3FB7C141D7489B9B6D3931B03752A63088C56C651005830C7B0962EAB81BEAD9`。
- 基线：Editor 0.4.2，游戏构建 25480438。同版本证据以 `game-text-index.json`（构建 25480438）逐条核对；参照装备、建筑、阵营名称表、批 1/3 译稿、`terminology-pending.json` 与 `editor-catalog-entities.json` 对象语境。
- 方法：110 组逐行对照 source / translation / note；先核队列候选采用与 ID，再核同版本正式简中、同名异物、编号/尺寸/变体、跨批口径；无依据项登记待裁定，不据此判错。
- 范围：只读输入；只评估本批；无运行界面截图、无联网检索。

## 一、已核覆盖与缺失范围

**覆盖（已核）**

- 110/110 组逐行核对，队列与译稿 source 列 0 错位、0 缺行、0 重行；文件均 110 条数据行。
- 格式：每行 3 列（source / translation / note）；无空译、无空注；批内无重复译名。
- 编号：源名称中的数字与型号（01/02/03/04、01 01、01 02、01 03、6m、Mk XVI、C4、HMG、MD-/MS-/TD-/SH-/TM-/M-/Mec/Per 等）在译文中全部保留，未发现丢号或改号。
- 队列候选：18 行有同版本/装备表候选、共 18 个候选串，全部出现在对应译文，且字符串 ID 均已写入 note；候选采用率 100%。
- 引证：note 中引用的全部 `0x` 字符串 ID（60 余个）均能在构建 25480438 索引中命中，0 个不存在；逐条比对 note 引文与实际简中，发现 1 处指向错误（组 28），另有 3 组引证口径不属于游戏串（组 4、组 50–52/54、组 96，见 B）。
- 逐组语义已核，重点覆盖：FRV/装备名、SEAF/绝地潜兵/生化人/虫族、Shuttle 变体、护盾与背包、样本、角色模型（Mec/Per/Science/Service）、Poi Text 内部名、Weapon Rack 全系列、Unidentified 兜底名。

**缺失/未能核实的范围（不据此判错）**

- 110 组中有 92 组队列无游戏名称候选，只能按内部名、部件词和对象页核对；其中 28 组 Poi Text、20 组 unnamed_entity 及若干内部变体，语义依赖内部标识，已按 note 保留待核。
- 本批 28 个 Poi Text 均为内部文本条目，无同版本名称串；除已引的部件词（探索点、机器人遗骸、栖地、雕像、监视者、SEAF、退化地貌标签等）外，无法确认每条文本的实际展示内容。
- 未做游戏内 UI/三点对象实机比对；未联网查社区/官方资料；对 `Super Syringe`、`Tutorial Bot Store`、`Target Turret` 等内部对象的用途只能按现有本地资料判断。
- 因本轮写入限制，报告未落盘（见文首）。

## 二、明确改项（A 类：3 项 / 10 行）

| 编号 | 组号 | 英文 | 现译 | 建议 | 证据 |
| --- | --- | --- | --- | --- | --- |
| A1 | 56 | `Power Station Horde` | 发电站虫潮 | 发电站群袭（或「发电站虫族群袭」） | 同版本 `BUG HORDE`→「虫族群袭」0x5d1faae6；「机器人群袭」0xb082311e；建筑表已统一「保卫群袭发射井/终端」（0x15b0bd84「保卫」、0x5d1faae6「群袭」）；建筑 3/4 批一审 A1 已定「群袭」。note 中「同批建筑暂用虫潮」已过时。 |
| A2 | 44、45、46 | `Poi Text Moor Crashed Ship 01` / `01 02` / `01 03` | 探索点文本 Moor 坠毁飞船 01 / 01 02 / 01 03 | 探索点文本 荒地坠毁飞船 01 / 01 02 / 01 03 | 同版本地貌标签 `MOOR`→「荒地」0x9544c8b6；同一地貌标签资源 `b35722607089772c` 内 `ARCTIC`→「雪地」0x1e575039、`FOREST`→「森林」0x5dbe8648、`SWAMP`→「沼泽」0xccaf2847、`DESERT`→「沙漠」0x39ca0d38，可证 Moor 是可译地貌名，非不可译内部代号；note「Moor 未能确认」与现有资料不符。 |
| A3 | 50–55 | `Poi Text Tablet Advertandpropaganda/Family/Mail/Overseer/Permit/SEAF Retreat 01` | 平板广告与宣传 / 平板家庭 / 平板邮件 / 平板监视者 / 平板许可证 / 平板超级地球武装部队撤退 | 平板 - 广告与宣传 / 平板 - 家庭 / 平板 - 邮件 / 平板 - 监视者 / 平板 - 许可证 / 平板 - 超级地球武装部队撤退（或统一改用括号） | `tablet` 同版本作「平板」0x565f3994（“留有血迹的平板上……”）；「监视者」0x713ebc8a 已用。Tablet 是载体，第二段是承载内容，现译无分隔，易被读成「平板家庭」「平板广告与宣传」等复合词；组 55「平板超级地球武装部队撤退」尤难读。至少组 55 必改，建议 50–55 统一分隔体例。 |

## 三、待裁定与待核项（B 类：22 项，均在下面逐条给出组号、英文、现译、证据）

| 编号 | 组号 | 英文 | 现译 | 问题 / 待定 | 证据 |
| --- | --- | --- | --- | --- | --- |
| B1 | 4 | `MD-17 Anti-tank Mines` | MD-17 反坦克地雷 | note 称「同版本爆炸引用名「MD-17 反坦克地雷（地雷）」」有误：该串来自编辑器引用标签的项目译表（`catalog-reference-draft.csv`，`editor-catalog.json#/references/explosion/106/label`），不是游戏简中；译名本身可保留，建议改 note 口径。 | 游戏串 0x6824719c 仅「反坦克地雷」；型号前缀为独立串 0x8679d27c「MD-17」。 |
| B2 | 8 | `Manned Turret` | 载人炮塔 | 本批正确（0x1352ca38 `MANNED`→「载人」）；但批 1 `E/MG-101 … - Manned Turret` 两条作「有人炮塔」，建议批 1 回改「载人炮塔」。另 note 称该对象「使用 LAS-98 激光武器」，对象页仅见 Mapped 1·Damage，无直接依据，待核。 | 0x1352ca38；批 1 译稿两条；0x055e41b8 `E/MG-101 重机枪部署支架`。 |
| B3 | 9 | `Marker Enemy Target` | 敌人目标标记 | 无候选；为标记/目标类内部实体，词序与用途待核。 | 队列无候选；对象类型 `enemies/marker_enemy_target`。 |
| B4 | 23 | `Particle Unit` | 粒子单元 | `Particle` 同版本作「粒子」，但 `Unit` 取「单元/单位」未定。 | 0x69d05842 `Particle Quality`→「粒子质量」。 |
| B5 | 28 | `Poi Text Battlefield Medium 01` | 探索点文本 战场中型 01 | ①note 引「探索点」0x8b951f6d 实为「穿戴者移动时产生的噪音减少…」，指向错误；同版本「探索点」应为 0xc489df7f（“探索点识别范围扩大…”）。②「战场中型」词序待定，建议「中型战场」。译名前半不受影响。 | 0x8b951f6d 实际简中；0xc489df7f 实际简中。 |
| B6 | 34 | `Poi Text Cy Explosive Battery 01` | 生化人爆炸电池 | `Battery` 同版本常用「电池」；若该 POI 实为炮兵阵地/炮组，需改「爆炸炮台/炮组」，待核。 | 0x15b0bd84「保卫电池舱01」、0x10b89e2c「聚变电池」。 |
| B7 | 43 | `Poi Text Mine 01` | 矿场 | 同版本 `MINE` 作「矿井」；可能是矿井、矿场或地雷，note 自述未确认，待核（倾向「矿井」）。 | 0x2e761669 “…开采铂金的矿井”。 |
| B8 | 57 | `Raise Building 02 Shield` | 抬升建筑 02 护盾 | 编号与变体标记位置与批 1/建筑批体例（编号在前、变体括号在后）不一致；可作「抬升建筑 02（护盾）」，待裁定。 | 建筑 3/4 批一审 A6（TCS 编号/变体位置）；批 1「（女）」「（可发现）」括号体例。 |
| B9 | 65 | `Science Officer Female` | 科学官（女） | 译名正确；note 现引 `Lead Scientist` 0xacb92621「首席科学家」属间接引证，建议补直接证据。 | 0xe29bd9d1 “…移交给当地的科学官…”；0xacb92621 `Lead Scientist`→「首席科学家」。 |
| B10 | 69 | `Shuttle Dropship` | 运输船 - 投放型 | `Dropship` 同版本正式名「运输舰」（0x17ea3b79；批 1 `Dropship`、阵营表 `Warp Ship - Dropship` 均用「运输舰」）；现译改取「投放型」，是否保留需与「运输舰」口径统一，待裁定。 | 0x17ea3b79 `DROPSHIP`→「运输舰」；批 1 译稿 `Dropship`→「运输舰」。 |
| B11 | 70 | `Shuttle Gunship Turret HMG` | 运输船 - 炮舰重机枪炮塔 | 无候选；`Gunship`→「炮舰」0x28e5eb3d、`HMG`→「重机枪」0x055e41b8 均成立，但三段直连易读作「炮舰重机枪」为一武器；可作「运输船 - 炮舰炮塔（重机枪）」，待裁定。 | 0x28e5eb3d；0x055e41b8。 |
| B12 | 71 | `Shuttle Transport` | 运输船 - 运输型 | `Shuttle`→「运输船」0xc1dacae6 正确；「运输船 - 运输型」同义重复，可改「运输船（运输型）」，待裁定。 | 0xc1dacae6 `Shuttle`→「运输船」。 |
| B13 | 74 | `Super Syringe` | 超级注射器 | 无同版本串；对象阵营 terminids、仅生命值无伤害区，note 以 Health Pack「生命包」类比对，依据弱；语义/用途待核。 | 队列无候选；`editor-catalog-entities.json` 对象页。 |
| B14 | 78 | `Target Turret` | 靶标炮塔 | 无候选；`Target` 指训练靶标还是目标指示/目标炮塔未确认，待核。 | 队列无候选；对象页仅有攻击/尺寸字段。 |
| B15 | 81 | `Tutorial Bot Store` | 教程机械兵商店 | `Bot` 依据 `HELLBOT`→「绝地机械兵」0xb4f1b892 推断，但 Bot 是否即 Hellbot、Store 是商店角色还是商店设施未确认，待核。 | 0xb4f1b892「与绝地机械兵对话」。 |
| B16 | 82 | `Unidentified Breach` | 未识别虫族隧道洞口 | `Breach` 有「虫族隧道洞口」0x4c9e91e2/0x38390e2a 依据，但源队列 faction 为空，译名中的「虫族」属推断；可作「未识别隧道洞口」，待裁定。 | 0x4c9e91e2、0x38390e2a。 |
| B17 | 86 | `Unidentified Hive Director` | 未识别虫窝主管 | `Hive`→「虫窝」0x37000a01 成立；`Director` 指虫群生成调度，取「主管/导演/调度」未定，待核。 | 0x37000a01 `Hive`→「虫窝」。 |
| B18 | 90 | `Weapon Rack Ammo Backpack` | 武器架（弹药背包） | 无 `AMMO BACKPACK` 同版本串；相关只有「机炮背包」0x5f36f36d、「补给背包」，本条为通用弹药背包，无直接依据，待核。 | 0x5f36f36d `AUTOCANNON BACKPACK`→「机炮背包」；队列无候选。 |
| B19 | 92 | `Weapon Rack Automatic Cannon` | 武器架（机炮） | `Autocannon`→「机炮」0x2b564d8e 成立，但源写 `Automatic Cannon`，是否同指同一武器待核。 | 0x2b564d8e。 |
| B20 | 98 | `Weapon Rack Chem Gun` | 武器架（化学枪） | 无 `Chem Gun` 同版本串；只有「装有化学武器的背包」0xb6122be8，`化学枪/化学喷射器`取舍待核。 | 0xb6122be8。 |
| B21 | 103 | `Weapon Rack Displacement Backpack` | 武器架（传送背包） | 引 `Warp Pack`→「传送背包」0xa52cd6cf；`Displacement` 与 `Warp` 是否同物未确认（另有 0x58c98a66 描述 “between displacements”），待核。 | 0xa52cd6cf；0x58c98a66。 |
| B22 | 50、51、52、54、96 | Tablet / C4 引证口径 | — | 组 50–52、54 的「同版本 `Computer Tablet`→「平板电脑」」实为建筑批项目译名（结构表该条注明「无同版本名称候选」），不是游戏串；组 96「B/MD C4背包」中 0xa542131e 实际简中为「C4背包」，`B/MD` 来自装备型号前缀。译名不受影响，note 引证口径需改。 | `catalog-entity-names-structures-draft.csv` `Computer Tablet` 条；0xa542131e `C4 Pack`→「C4背包」。 |

## 四、跨批一致性与回填建议

| 项目 | 本批（第 2 批） | 其他批次/表 | 建议 |
| --- | --- | --- | --- |
| Manned | 组 8「载人炮塔」（0x1352ca38） | 批 1 `E/MG-101 … - Manned Turret` 两条「有人炮塔」 | 以同版本「载人」为准，批 1 回改。 |
| Horde | 组 56「虫潮」 | 建筑批已统一「群袭」（0x5d1faae6）；批 3/4 一审 A1 | 见 A1，本批改「群袭」，与建筑批一致。 |
| Dropship | 组 69「投放型」 | 批 1 `Dropship`→「运输舰」（0x17ea3b79）；阵营表「穿梭舰 - 运输舰」 | 见 B10，统一「运输舰」口径或明确「投放型」为内部变体。 |
| SEAF | 组 58/59「超级地球武装部队」全文 | 批 1「前线武装部队」为简称 | 建议文内保持全称，批 1 的简称在 note 注明规则。 |
| Weapon Rack | 组 88–110「武器架（架上对象）」 | 批 3 组 2–38 同体例 | 一致，无需回改；后续批继续沿用。 |
| FRV | 组 1–3 与装备表「M-102/103/104 …快速侦察载具」一致 | 装备表 0x0bba93e8/0xe2eb2f93/0xf3dc6df1；批 1 组 111 | 一致。 |
| 模块护盾/油罐/样本 | 组 17、21、64 | 建筑表「小型模块护盾」「油罐」、样本系列 | 一致。 |
| 炮塔/炮台 | 组 80「炮塔」 | 批 1 `AA Turret`「防空炮台」 | 对象不同，可保留；同类对象再统一。 |

## 五、覆盖与判定统计

| 段 | 组号 | 组数 | 通过 | 明确改项 | 待裁定/待核 |
| --- | --- | --- | --- | --- | --- |
| 1 | 1–27 | 27 | 23 | 0 | 4（B1–B4） |
| 2 | 28–55 | 28 | 16 | 9 行（A2 3 行、A3 6 行） | 3（B5–B7；另 B22 涉及 4 行与 A3 重叠） |
| 3 | 56–87 | 32 | 21 | 1（A1） | 10（B8–B17） |
| 4 | 88–110 | 23 | 18 | 0 | 5（B18–B21、B22 组 96） |
| **合计** | **110** | **110** | **78** | **10 行 / 3 项（A1–A3）** | **22 行 / 22 项（B1–B22）** |

- 判定合计：通过 78 行；建议修订 10 行（A1–A3）；待裁定/待核 22 行（B1–B21 各 1 行 + B22 的组 96；B22 另涉及 4 行 A3 的引证口径）。
- A 类优先：A1（同版本正式名「群袭」）、A2（同版本已有「荒地」却保留英文 Moor）属「已有简中未采用」，建议二审直接改；A3 为 Poi Text 体例问题，至少先改组 55。
- B 类集中在：无候选内部名的语义（Marker、Particle、Super Syringe、Target Turret、Bot Store、Hive Director）、Battery/Mine/Dropship 等多义词、Weapon Rack 载荷名（Ammo/Chem/Displacement/Automatic Cannon）、变体格式与同义重复；建议总验收时与委托方一次性裁定。

## 六、总体意见

- 第 2 批 110 组完整、格式规范，队列候选采用率 100%，编号与型号未丢，未发现整段漏用同版本正式名的情况（相对 1-2 批 Exospire 类问题）。
- 明确需改 3 项 10 行：A1 群袭、A2 荒地、A3 Tablet 分隔；A1/A2 均有同版本字符串直证。
- 另有 3 处 note 引证需修正而不影响译名：组 28（探索点 ID 错）、组 4（引用标签误称同版本）、组 50–52/54（Computer Tablet 非游戏串），以及组 96（B/MD 前缀）——归入 B。
- 未落盘说明：本轮桥接报错，磁盘无报告；以上文本可直接保存为 `work/trial/catalog-entity-names-entities-2-first-review.md`。输入文件未改动，未提交 Git。
