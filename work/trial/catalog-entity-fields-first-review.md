# HellForge Editor 0.4.2 实体页共用字段简中一审意见（板块 2）

- 工单：`entity_fields_first_review`（板块 2 共用字段独立一审）。
- 审校对象：Editor 0.4.2 实体页（终结族、机器人、光能者、建筑与其他实体）显示的共用字段，共 **1861 条**（不含表头），覆盖 **55380 处**（`occurrences` 合计）。其中新译 **1080 条**（12740 处）、复用既有译文 **781 条**（42640 处）。
- 原表（只读）：`work/trial/catalog-entity-fields-source.csv` —— 1862 行文件（1861 条数据行），SHA-256 `27A07D34D3DB079AD11AE1DC3B7DA36381DEEAC99E2A30D9BDE92E32039DA867`。
- 译稿（只读）：`work/trial/catalog-entity-fields-draft.csv` —— 1862 行文件（1861 条数据行），SHA-256 `B5326795BC1142CE675D18037FF67C4779B8F33618FAA0CEE319170DB747E1E9`，与工单给定值一致；审读前后各校验一次，均未变化。
- 同 ID 对照：原表与译稿 1861 个 `id` 集合相同、顺序相同、无重复；`work/build/editor-0.4.2/catalog-entity-fields-merged.csv` 与本译稿 1861 行译文逐行相同。
- 基线：Editor 0.4.2，游戏构建 `25480438`；输入基准 `de19899`。工单禁止提交 Git，本次未执行任何 Git 写操作，也未修改任何输入文件。
- 队列与分组（只读，用于缩小上下文与核对新/复用）：
  - `work/build/editor-0.4.2/catalog-entity-fields-queue-map.json` —— 1080 条新译行（含每行 base `source` 与 `suffix`）。
  - `work/build/editor-0.4.2/catalog-entity-fields-labels-queue.tsv` / `catalog-entity-fields-labels-translated.tsv` —— 146 个新译字段/说明组（L1–L146）。
  - `work/build/editor-0.4.2/catalog-entity-fields-parts-queue.tsv` / `catalog-entity-fields-parts-translated.tsv` —— 314 个新译部位/攻击子组（P1–P314），经 suffix 展开为 487 条 `subgroup_title` 行。
  - `work/build/editor-0.4.2/catalog-entity-fields-reused.csv` —— 781 条复用行（R1–R173 个译组）。
  - `work/build/editor-0.4.2/catalog-entity-fields-work-order.json` —— 633 个来源行组（新译 1080 行按 base+suffix 展开）。
  - 参考：`work/build/editor-0.4.2/game-text-index.json`（Build 25480438 官方简中/英文文本索引）、`work/trial/terminology-pending.json`（待决术语）。

## 一、审校范围与输入校验

### 1.1 范围

- 实体页面：`editor-catalog-terminids.json`、`editor-catalog-automatons.json`、`editor-catalog-illuminate.json`、`editor-catalog-entities.json`、`editor-catalog-structures.json` 中的共用字段（部位与攻击子组、生命值与护甲、伤害与穿透、状态与条件、选项、生成器/运输参数、行说明、组标题与前缀等）。
- 新译组（本次独立一审重点）：部位/攻击组 P1–P314、字段/说明组 L1–L146，共 460 个译组，展开为 1080 条行；按译组逐条审读，再核对 1080 行展开结果。
- 复用抽查：`catalog-entity-fields-reused.csv` 全部 781 条（173 个译组），逐组核对在不同实体、同名不同语境下是否仍适用（全量覆盖，非抽样）。
- 不在范围：未审校 Editor 其他板块（武器、装备、战略配备、载具、绝地潜兵页专有字段）本身；仅在跨批一致性比对时引用其既有译稿。

### 1.2 输入校验结果

| 校验项 | 结果 |
| --- | --- |
| 行数 | 原表 1861 行 / 译稿 1861 行 / 合并稿 1861 行 |
| ID 对照 | 原表与译稿 ID 集合、顺序完全一致；无重复 ID（0） |
| 空译/空白异常 | 空译 0；首尾空白 0；双空格 0 |
| 合并稿一致性 | `merged.csv` 与 `draft.csv` 译文逐行相同（1861/1861） |
| occurrences 合计 | 55380，与原表逐行求和一致 |
| SHA-256（审读前后） | 原表 `27A0…DA867` 未变；译稿 `B532…E1E9` 未变 |

> 说明：工单给出的 SHA-256 `B5326795…E1E9` 对应译稿 `catalog-entity-fields-draft.csv`；原表 `catalog-entity-fields-source.csv` 的同算法值为 `27A07D34…DA867`，两者不是同一文件，已分别核对。

## 二、审校方法与口径

1. **按新译组审查**：先以 `labels-translated.tsv`（146 组）与 `parts-translated.tsv`（314 组）为单位逐组核读原文、译文与备注，再核对 `queue-map.json` 的展开结果（译文 = 译组译文 + `suffix`），避免逐行重复判断同一条译法；展开结果 1080/1080 与译稿逐字一致。
2. **部位与攻击子组重点**：部位名（Arm/Arms/Left arm/Legs/Torso/Head/Spine/Zone 等）按实体语境（`example_object`、`locator` 所属 catalog）核对；攻击子组按 `Mapped N · Damage/Explosion/Projectile`、`Slot N …`、`AP direct/extreme/large/slight` 与同页其他字段的对应关系核对。
3. **数值与格式**：对全部 1861 行比对原文/译文的数字串、括号、百分号、`{…}`/`%s` 类占位、制表符与换行；全半角标点、空格、`·`/`：`用法；数字与编号（Zone、Spine、C hex、Slot、Mapped、Batch size 档位）保留情况。
4. **复用抽查**：按 173 个复用译组核对 781 行在不同实体/同名不同语境下的适用性；逐条验证复用备注中的出处（「沿用 X draft 的 catalog_xxx」）与游戏字符串引用；与本次新译组、`terminology-pending.json` 及装备/战略配备名称表比对。
5. **游戏文本优先**：Build 25480438 有对应简中时以 `game-text-index.json` 为准（`sc` 键为 8 位十六进制字符串 ID）；无对应文本的 Editor 内部字段按项目既有译法与直译口径处理。
6. **口径**：
   - AP 角度档按委托方要求：`AP direct` →「直击」；其余沿用既有 `extreme/large/slight` →「极限角度／大角度／小角度」。
   - `Ergonomics` 统一「人体工学性能」（本批未出现该字段，仅作跨批口径记录）。
   - 「同语境沿用既有译文」：复用行原则上不返工，但若同一原文在不同语境被赋予不同译法、或复用译文与官方名/本批新译冲突，则列为问题或待裁定。
   - 内部标识（型号、资源键、`zone_` 数据标识、`HD2R` 等）按项目惯例保留英文；是否保留以是否会与中文正文混淆为准，逐项在文中说明。
   - 只报明确错译、语义错误、数字/占位丢失、同批或跨批明显不一致、会误导模组作者的问题；纯风格偏好不计，证据不足的列为待裁定。

## 三、实际覆盖与对账

### 3.1 覆盖统计（按页面 catalog）

| catalog | 新译行 | 新译 occurrences | 复用行 | 复用 occurrences | 合计行 | 合计 occurrences |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| terminids（终结族） | 311 | 5506 | 502 | 41277 | 813 | 46783 |
| automatons（机器人） | 183 | 2408 | 29 | 209 | 212 | 2617 |
| illuminate（光能者） | 166 | 582 | 31 | 192 | 197 | 774 |
| entities（其他实体） | 415 | 4234 | 219 | 962 | 634 | 5196 |
| structures（建筑） | 5 | 10 | 0 | 0 | 5 | 10 |
| **合计** | **1080** | **12740** | **781** | **42640** | **1861** | **55380** |

### 3.2 覆盖统计（按 kind）

| kind | 新译行 | 复用行 | 合计行 | occurrences |
| --- | ---: | ---: | ---: | ---: |
| field_label | 460 | 517 | 977 | 34267 |
| subgroup_title | 487 | 0 | 487 | 2985 |
| row_note | 122 | 123 | 245 | 14518 |
| choice_label | 1 | 73 | 74 | 284 |
| choice_note | 0 | 58 | 58 | 284 |
| group_title | 6 | 4 | 10 | 2357 |
| choice_group | 0 | 6 | 6 | 272 |
| row_prefix | 3 | 0 | 3 | 26 |
| object_subtitle | 1 | 0 | 1 | 387 |
| **合计** | **1080** | **781** | **1861** | **55380** |

### 3.3 队列对账

| 队列 | 数量 | 对应关系 | 核对结果 |
| --- | ---: | --- | --- |
| labels 译组 | 146 | 新译 `field_label` 130、`group_title` 6、`row_note` 5、`row_prefix` 3、`choice_label` 1、`object_subtitle` 1 | 146/146 与新译行逐组对应（覆盖 593 行） |
| parts 译组 | 314 | 新译 `subgroup_title`（按 base 去 suffix） | 314/314 对应；展开 487 行（406 行带后缀：292 行 `(zone_N)` + 114 行 `#N (zone_N)`；81 行无后缀：62 行 Mapped + 19 行 Slot） |
| queue-map | 1080 | 新译行总数 | 1080/1080，ID 均属原表且不在复用集 |
| reused | 781 | 复用行总数 | 781/781，ID 均属原表且不在新译集 |
| work-order 组 | 633 | 新译行按 base+suffix 组合 | 组内行数合计 1080，无遗漏 |

### 3.4 完整性核对（机检）

| 项目 | 结果 |
| --- | --- |
| 新译展开一致性 | 1080/1080 行「译组译文 + suffix」与译稿逐字一致（0 处不符） |
| 数字/编号保留 | 含数字的 650 行中 647 行数字序列一致；3 处为既定/合理转换（`K-9` 按用户裁定→「电狗」、`3D`→「三维」、`slots 1 to 1`→「仅槽位 1」，后者句式见 U6） |
| 括号/编号 | 仅 3 行属设计性差异（`Body default` 2 行沿用 zone 后缀、`Ballistic Shield Backpack Small` 1 行按官方名加全角括号），无异常 |
| 占位/标记 | `{}` 占位 0、`%s/%d` 0、HTML 标签 0、制表符/换行异常 0 |
| 全半角与空白 | 中文正文（不含 `(zone_N)` 等技术后缀）行内半角 `, . : (` 0；首尾空白/双空格 0；全角括号 66 行成对；`·` 131 行、全角 `：` 149 行用法稳定 |
| 复用出处引用 | 1026 条「沿用 X draft 的 catalog_xxx」逐条核对，1026/1026 与出处译文一致（0 处不符） |
| 游戏字符串引用 | 新译组备注 12 处引用：10 处与简中索引一致、1 处不符（D1）、1 处不完整（Q7）；复用行 100 行说明出现 0x 串（101 处），全部存在于 `sc`，带引中文 55/56 精确一致（唯一例外为备注明确标注「不按字面译」的「地狱幽灵」） |
| 同源异译 | 同一 `(kind, source)` 无多译文（0 组） |
| 同译异源 | 12 组同译不同源，均为同义/别名（左腿、右腿、左臂、右臂、背包、身体前/后/左/右侧、左/右翼、躯干护甲等）或组标题/前缀同名，非错译 |
| 空译文/空来源 | 0 / 0 |
| 备注缺失 | 446 条子组行无备注（均为无内部代号说明的部位组行，同译组表本身无备注），不影响交付 |

## 四、明确问题（建议修改）

### D1. L129 `Shockwave radius`（22 行）：备注引用的游戏字符串与文本不符

- 编号/定位：L129；代表 ID `catalog_helldiver_731b70250544dfb5`（键 `attack:mapped_10:explosion.shockwave_radius` 等；共 22 行）。
- 原文/原译：`Shockwave radius` →「冲击波半径」。
- 问题：译名正确，但备注「沿用既有「冲击波半径」；游戏 0xD9E51455「冲击波」」不实。Build 25480438 中 `0xD9E51455` 的简中为「飞至距离爆炸冲击波至少25米远的位置。」（英文 `Fly at least 25 meters from the shockwave of an explosion.`），索引中没有独立词条「冲击波」。
- 建议：译名保留；备注改为「0xD9E51455 句中含「冲击波」」或删去该引用。
- 依据：`work/build/editor-0.4.2/game-text-index.json` 的 `sc/us` 键 `d9e51455`；`catalog-projectile-draft.csv`（`catalog_projectile_4cb5bf0804cc87f7`）、`catalog-vehicle-fields-draft.csv`（`catalog_vehicle_37913b899c4c3ea4`）既有「冲击波半径」译法。

### D2. L143 喷射舱载荷说明（4 行）：与既有三批同源句产生术语分叉

- 编号/定位：L143；ID `catalog_helldiver_fcb6245a89d1417c`、`catalog_helldiver_4987049beccd975e`、`catalog_helldiver_a36637796cc0bc81`、`catalog_helldiver_9a72db1bac8315e1`（`editor-catalog-entities.json#/objects/75/page/2/subs/0/rows/0–3/note`）。
- 原文/原译：`What the pod opens with in this slot (HD2R Editor's pod payload): pods called in after it carry it. The rack is shared: Health Pack Rack, Health Pack Rack (reward variant) change with it.` →「绝地喷射舱在此槽位打开时放出的内容（HD2R 编辑器的吊舱载荷）：之后召唤的喷射舱都会携带它。该货架为共享对象：生命包架、生命包架（奖励变体）会随之改变。」
- 问题：同源句在 helldiver / support / vehicle 三份既有译稿中已有核对译法「此槽位决定之后呼叫的绝地喷射舱打开时可领取的物品（HD2R Editor 的舱内载荷）。挂架共享：…会随之改变。」本批改写造成 4 组术语分叉：`pod payload` 吊舱载荷／舱内载荷；`rack` 货架／挂架；`HD2R Editor` 编辑器／Editor；召唤／呼叫。且同页组标题 R168 `Hellpod Payload` 作「绝地喷射舱载荷」（ID `catalog_helldiver_eb2e3dc4c07376ef`），与本行「吊舱载荷」并存，同页不一致。
- 建议：按既有句式改写为「此槽位决定之后呼叫的绝地喷射舱打开时可领取的物品（HD2R Editor 的舱内载荷）。挂架共享：生命包架、生命包架（奖励变体）会随之改变。」；`rack` 统一「挂架」（既有 `Rack · Health & Armor` →「挂架 · 生命值与护甲」），`pod payload` 统一「舱内载荷」。`Health Pack Rack` 名称仍待实体名批次核定，暂用「生命包架」并在待裁定登记。
- 依据：`catalog-helldiver-fields-draft.csv`、`catalog-support-fields-draft.csv`、`catalog-vehicle-fields-draft.csv` 同源句；`catalog-support-fields-draft.csv` 的 `Rack · Health & Armor`；本批组标题 `catalog_helldiver_eb2e3dc4c07376ef`「绝地喷射舱载荷」。

### D3. `Slot N impact…` 攻击子组（8 行）：`impact` 译「命中」与项目既有「撞击」口径冲突

- 编号/定位：
  - P225 `catalog_helldiver_1a5aa38506be28cc`、P230 `catalog_helldiver_3f0ff36f2f496236`、P234 `catalog_helldiver_ecb82c6c4ae2765d`、P238 `catalog_helldiver_1a0a3d4a8833e665`：`Slot N impact explosion · Explosion settings impact` →「槽位 N 命中爆炸 · 爆炸设置命中」。
  - P226 `catalog_helldiver_b78f30074bb41e15`、P231 `catalog_helldiver_91a46cc3c97d24de`、P235 `catalog_helldiver_e6bce84b3935fabe`、P239 `catalog_helldiver_6f91d23e227dd21c`：`Slot N impact · Explosion impact` →「槽位 N 命中 · 爆炸命中」。
- 问题：`impact` 在本项目指「撞击时引爆」，与「到期（expiry）」相对。support / vehicles / primary 各批的 `Explosion · Impact` 均统一作「爆炸 · 撞击」（如 `catalog_projectile_7133cec636073592`、`catalog_support_f19f29f7e101021e`、`catalog_vehicle_1bf0d02a25cf029b`），本批 8 行改用「命中」，同页会出现「撞击／命中」两套词；「命中」更易被读作攻击命中判定而非撞击触发。另 `Slot N expiry`（P223/P224 等）既作「到期」，同组三类触发词应成体系。
- 建议：改为「槽位 N 撞击 · 爆炸设置撞击」「槽位 N 撞击 · 爆炸撞击」。若二审主张「命中」指攻击命中，则需回改既有各批并登记待裁定，不宜只在本批改。
- 依据：`catalog-projectile-draft.csv`、`catalog-support-fields-draft.csv`、`catalog-vehicle-fields-draft.csv` 的 `Explosion · Impact`→「爆炸 · 撞击」；`terminology-pending.json` 以「撞击／到期／起爆」区分触发方式。

## 五、跨批一致性与页面统一项（建议二审／总验收统一，不必然本批返工）

### U1. `AP direct`：「直击」正确，但 browse 页仍作「正面」

- 本批 L3 34 行作「护甲穿透：直击」，与委托方口径一致；`catalog-projectile-draft.csv`、`catalog-stratagem-fields-draft.csv`、`catalog-support-fields-draft.csv`、`catalog-vehicle-fields-draft.csv`、`catalog-weapon-details-draft.csv` 亦作「直击」或「（直击）」。L3 备注「沿用既有…」依据成立。
- 冲突：`work/trial/browse-detail-draft.csv` 第 63 行 `field_damage.ap_direct` 仍作「护甲穿透：正面」（`browse-detail.patch`、`browse-views-detail.patch` 同）。属浏览页既有译稿，本批不应改；建议总验收统一时把 browse 页改为「直击」。
- 依据：委托方口径；上列各 draft 同键译文；`browse-detail-draft.csv`。

### U2. `Shield`：实体护盾「护盾」与既有可部署护盾「防护罩」分语境并存

- 本批 L134（组标题，`catalog_helldiver_1e207a2abfc6c858`）与部位 P220（`c|zones|Shield`）作「护盾」，语境为光能者三脚机甲/御门者护盾数据；`catalog-helldiver-fields-draft.csv`、`catalog-stratagem-fields-draft.csv`、`catalog-support-fields-draft.csv` 的 `Shield`（FX-12 可部署防护罩，游戏 0xFA3DC109）作「防护罩」。
- 建议：本批不改；在 `work/trial/terminology-pending.json` 增记分语境约定（可部署护盾发生器＝防护罩；单位/能量护盾＝护盾），供总验收统一，避免后续互改。

### U3. `Body` 系列：与 helldiver 页「躯干」存在跨页差异；机械实体用「身体」可读性较弱

- 本批 P15/P10/P18/P20/P21/P22/P71/P102/P207 共 18 行，`Body` 系列一律作「身体」（代表：`catalog_helldiver_ac959a67bd379810` Dropship `Body`→「身体」；`catalog_helldiver_e0ebdf675d68c0b1` attack_ship `Back body`→「身体后部」；`catalog_helldiver_50d9dcc0d01a17a1` spawner `Front body`→「身体前部」；`catalog_helldiver_831c53870c9e3b44` illuminate_dropship `Body left`→「身体左侧」）。
- 既有 `catalog-helldiver-fields-draft.csv` 的 `c|zones|Body` 作「躯干」（按游戏 0x234E4AE2 `TORSO`→「躯干」），与本批「身体」不一致；但本批内 `Body`（身体）与 `Torso`（躯干，P266 等）靠此区分，若把 `Body` 改「躯干」会与 `Torso` 撞名。
- 建议：**本批不改**（保留 Body/Torso 区分）；作为跨页记录项，若总验收要求统一，需同时处理：人形/平民（`helldiver_dummy`、`cha_seaf_city_civ`：`catalog_helldiver_4891ac564f75b7ce`、`catalog_helldiver_d4c75d11caf2a9a9`、`catalog_helldiver_c43afb3601c8d222`、`catalog_helldiver_26acefb729c16e94`）与机械实体（Dropship/攻击舰/工厂纵步者/三足）分开定译（机械可取「机身／机体」，与 P77 `Fuselage`→「机身」一致），否则维持现状。
- 依据：`game-text-index.json` `234e4ae2/722c0e3f/bacb6bb8` 的 `US TORSO`／`SC 躯干`；`catalog-helldiver-fields-draft.csv` 的 `Body`→「躯干」；本批 P77 `Fuselage`→「机身」。

### U4. `Cockpit rear`：本批「驾驶舱后部」与载具批「座舱后部」不一致

- 本批 P55 1 行 `catalog_helldiver_666d935f86d6d3a9`（`enemies/combat_walker`，`c|zones|Cockpit rear`）→「驾驶舱后部 (zone_2)」；`catalog-vehicle-fields-draft.csv` 同源 `Cockpit rear`→「座舱后部」（备注「外骨骼装甲部位名」）。
- 建议：统一为一种（推荐沿用既有已核对译法「座舱后部」；若确认战斗步行机界面中称「驾驶舱」，则反向统一载具批），需二审定；本批暂不单独返工。

### U5. L141/L142 同源说明在构建目录另有旧译

- 本批 L141、L142、R173（合计 117 行）作「共用该类型的预设数据。已有独立副本的对象继续使用其副本。」（与 `work/trial` 的 helldiver/support draft 一致）；但 `work/build/editor-0.4.2/support-fields-translated.csv` 同源句（如 `catalog_support_ff61ef8e46f8e68a`）作「共享的作者设定；已有私有副本的实例保留其副本。」。
- 风险：若该构建中间文件仍进入嵌入，support 页与实体页同一说明会出现两种中文。建议构建前核对合并源，统一为 work/trial 译法；否则登记为总验收统一项。
- 依据：`work/trial/catalog-{helldiver,support}-fields-draft.csv`、本批 merged；`work/build/editor-0.4.2/support-fields-translated.csv`。

### U6. `slots 1 to 1 spawn` 句式与相邻选项不一致（低优先）

- 复用行 `catalog_helldiver_dbc72125ffd90022`「仅槽位 1 生成」；相邻 `slots 1 to 2/3 spawn` 作「槽位 1 至 2/3 生成」（`catalog_helldiver_e14ab075876eb92e`、`catalog_helldiver_ef1eb4d33624a188`）。语义一致、无错译，仅句式不齐。
- 建议：统一体例（例如 1 项保留「仅槽位 1 生成」，2/3 项改「槽位 1–2 生成」），或在备注注明源文 `1 to 1` 的简化处理。属二审可选项，不影响交付。

## 六、待裁定与记录项

1. **zone 后缀显示（406 行）**：现由 `queue-map.json` 的 `suffix` 原样拼接英文小写标识，如「臂 (zone_0)」「臂部弱点 #1 (zone_11)」；另 2 行（`catalog_helldiver_edccc44f3f11fd38`、`catalog_helldiver_9795a62b1de6b2cd`）出现中文全角括号与英文半角括号相邻（「身体（默认区域） (zone_0)」）。**建议保留英文小写 `(zone_N)` 不改**：①`zone_N` 是数据键（对应 `c|zones`、`damage_zone:zone_N`），模组作者靠 zone 号定位；②若改「（区域 N）」，35 条「Zone N」会成「区域 N（区域 N）」、加 `Body default` 2 行与 `Stomach zone` 1 行，共 38 行出现「区域」重复；③406 行须重跑展开，风险大于收益。若委托方要求全中文，则须同时处理上述 38 行，不可只改 suffix。另建议 `Body default` 2 行改「身体（默认）／身体默认区」，避免中英文双括注叠加。
2. **L27 `Explosive damage percentage` →「爆炸伤害百分比」（39 行）**：字段 `zone.explosive_damage_percentage` 为 f32，目录中数值范围 0–10、无 `%` 单位，译「百分比」可能被按 0–100 填值。建议确认语义，必要时改「爆炸伤害比例」。代表 ID `catalog_helldiver_39154d594ff62e93`。
3. **L113 `Serialized release delay` →「串行释放延迟」**：`serialized` 指串行还是序列化无游戏简中/目录说明可证；备注已标「用词待一审复核」，且备注写「串行释放间隔」与译文「延迟」不一致。代表 ID `catalog_helldiver_99940845c33527f0`。
4. **L131 `Whole body gib damage` →「全身碎裂伤害」**：`gib` 暂译「碎裂」，建议与 Gore/破坏相关既有译名核对后定。ID `catalog_helldiver_3cfb3a973e96b2f1`。
5. **L133 `Director Multipliers` →「导演倍率」**：`Director` 指 AI 导演（出怪调度），游戏简中无「导演」字样；可考虑「AI 导演倍率」。ID `catalog_helldiver_1f3a4df32273d996`。
6. **生成器档位词序（约 100 行）**：`Batch size players 1` 等作「批次规模 玩家 1／进度 1／次级进度 1」，按英文语序；「玩家 1」易读作「1 号玩家」。建议评估「批次规模（玩家 1）」「批次规模 玩家数 1」等写法；进度/次级进度可保留。L10–L23、L38–L51、L57–L60、L63–L76、L82–L95、L98–L111、L115–L128。
7. **L144 `Bug Breach` →「虫族入侵」**：行前缀用于 `entity::breach.emission_radius`（`catalog_helldiver_04b27f0c339b1898`）；官方 0x55A7D617 `Bug Breach Detected`→「侦测发现虫族入侵」支持该词，但组件义为虫巢裂口/突破。建议确认是否取「虫族裂口／虫族突破」；另备注引 `0x4C9E91E2「虫族隧道洞口」` 不完整（实际文本含 `{0.00->1.40}` 时间轴前缀，且是 `Bug tunnel breach`）。
8. **P24 `Boss`／P25 `Boss back`（3 行）**：`c|zones|Boss`→「首领」、`Boss back`→「首领背部」（`catalog_helldiver_57bf2228a50f9503`、`catalog_helldiver_fb1d1ed417e02a23`、`catalog_helldiver_d90363c836df3559`）。Berserker 本体并非首领实体，部位列表中的「首领」易被误读为实体身份；建议「Boss（主体）」「首领部位」或保留英文 `Boss`。
9. **P63 `Defeat arrowhead`（1 行）**：`catalog_helldiver_7bef918cf3250bab`→「击败箭头 (zone_12)」；内部形状名，易读成武器/投射物，建议「击败提示箭头」或保留英文。
10. **P76 `Frontal Tarsal Plate Armor`（4 行）**：→「前跗节护甲 #N」；`Tarsal`→「跗节」正确，`Plate`（板）未单独体现，若求逐词对应可作「前跗节板护甲」，否则保留。ID `catalog_helldiver_593007ba149a1e2e`、`catalog_helldiver_87467b5b66e5adac`、`catalog_helldiver_bb2958f8f900aa10`、`catalog_helldiver_278ebfb60b1f62dc`。
11. **P30–P47 `C hex 01–19` →「C 六边形 01–19」（18 行）**：编号与源缺 11 均正确保留，`C` 保留正确；若确认 C 为网格列号，可改「C 列六边形 NN」消歧。
12. **P277 `Vent sarcophagus`→「石棺通风口」（1 行，`catalog_helldiver_f1656d37f6be4a06`）**：可辨；若求准确可「石棺状通风口」。另 P276「后部通风栅」与 P278「底部通风口」同族措辞略异（属记录项，不要求改）。
13. **`Constitution`／`Constitution rate` →「结构值／结构值变化率」（40 行）**：`terminology-pending.json` 已登记（原语境 MS-11 单人发射井），本批用于敌人伤害区域，生物实体上易读作建筑耐久；待总验收二选一（维持或按语境拆「体质值」）。代表 ID `catalog_helldiver_91a815d8efaf813f`、`catalog_helldiver_9038bac345a2198a`。
14. **`Downs on death` →「死亡倒地次数」（38 行）**：SDK 注释为 `Downs on death (unverified) [respawn?]`，语义未定；建议确认后改「死亡时倒地次数」或保留登记。代表 ID `catalog_helldiver_6744e028e71a6ce9`。
15. **`(world)` →「（世界）」（4 行）**：载具批一审已列备选「（场景）／（地面）」，本批 `catalog_helldiver_5fdfee2b9c1199ee`、`catalog_helldiver_f6bca2190f926a2a`、`catalog_helldiver_90f238e5d40c6472`、`catalog_helldiver_38cc89e7ed566279` 沿用同译，建议随总验收统一。
16. **`Armor` →「护甲」（40 行）**：与游戏 `ARMOR` 0x048E2760「盔甲」为装备语境差异，备注已说明；helldiver 批一审已列「护甲/盔甲」待裁定，本批与「身体护甲／躯干护甲」一致，保留现译，待总验收统一口径。
17. **`Damage Zones`→「伤害区域」、`Stagger`→「硬直」、`Zone bleedout change rate`→「区域失血速度变化率」**：与各批既有译法一致、无官方串冲突，作为记录项保留；若总验收另定统一词（如「受损部位」「失衡」）再整批同步。
18. **创建时缩放说明（1 行，`catalog_helldiver_b461c779b365ea77`）**：备注标「物理与命中几何需实机测试」，属 F8 实机验证项，建议列入总验收。
19. **`Health Pack Rack` 名称**：本批 L143 暂译「生命包架」；该实体在 `catalog-entity-names-entities-1-queue.tsv` 尚未翻译，建议在实体名批次核定后统一（挂架/生命包架）。
20. **`Stomach zone` →「胃部区域」（1 行，`catalog_helldiver_b8065077c72fd1a8`）**：与 zone 段叠加轻度重复，可不动（记录）。

## 七、部位与攻击子组专项结论（P1–P314）

- 覆盖：314/314 译组全部核读；487/487 展开行全部核对（406 行带 suffix、81 行无 suffix）；覆盖 5 个 catalog、79 个 `example_object`、487 个 `locator`；这些源名均为 Editor 内部部位/攻击组名，Build 25480438 索引中即便出现少数同形通用词（`Wings`、`Claws`、`Shield`、`Eye`、`Backpack`、`Torso` 等），也不是对应部位字段的官方标题，不能作为字段译名依据，故按项目部位体例处理，不存在「官方文案优先」覆盖项。
- 通过：左右/前后/上下/内外方向、`L/R/l/r/Lb/Rb/Lf/Rf` 缩写、`Spine0–5`、`Mapped 1–32`（按源缺号）、`Zone 0–34`、`C hex 01–19`（源缺 11）全部无错置、无丢失；同族部位未发现同页互串：臂/手臂/左臂/右臂、腿部/左腿/右腿/左后腿/右前腿、翼部/左翼/左后翼/右前翼/上翼/下翼、躯干/躯干护甲/躯干内部/躯干底部、头部/头部护甲/头部本体/头冠/头盔、髋部/骨盆/臀部/臀部护甲、爪/左爪/右爪、甲壳/脊板/前跗节（Tarsal→跗节正确）等均区分清楚。
- 机械/载具部位通过：机身、底盘、座舱盖、驾驶舱、炮塔、履带、推进器、引擎、炮盾、护盾/护盾发生器、后舱门、后视镜等与实体一致（frv 页源名 `Bonnet`/`Left/Right mirror`/`Back hatch` 与译文对应）。
- 明确问题：仅 D3（8 行 impact→「撞击」）。
- 待裁定：Q1（zone 后缀）、Q8（Boss）、Q9（Defeat arrowhead）、Q10（Tarsal Plate）、Q11（C hex）、Q12（Vent）、Q20（Stomach zone）等见第六节。

## 八、字段与说明组专项结论（L1–L146）

- 覆盖：146/146 译组、593/593 展开行核对；`merged.csv` 与本批译稿 593 行译文、备注均一致。
- 通过：生命值/护甲（`Health`→生命值、`Armor`→护甲）与既有译法一致；AP 四档统一「护甲穿透：」前缀并与 `terminology-pending.json` 的「护甲穿透」一致；充能/护盾（受击后充能冷却、破碎后充能冷却、每秒充能、内/外半径）与既有「充能延迟/充能速率/每秒充能」一致；`Drag`/`Gravity` 单位 ×、`Mass` 单位 g 不写入标签（editor 另有单位列），无单位错漏；数字除 `3D`→「三维」外全部保留；`L140` 重复句照录、`L143` 并列变体照录；无空译、无残留英文（仅 `HD2R` 产品名保留）。
- 139 个「无游戏简中」声明经 `us`/`sc` 全量及子串检索成立；`Armor`、`Shield`、`Velocity` 等有游戏串的字段备注已说明取舍并核对相符。
- 明确问题：D1（L129 备注）、D2（L143 术语分叉）；待裁定：Q2–Q7、Q13 等。

## 九、复用译文专项结论（R1–R173）

- 覆盖：781/781 行、173/173 译组全量核读；覆盖 42,640 处显示位置、781 个唯一 `locator`、29 个对象；组内译法唯一（0 处同源异译）。
- 出处：1,026 处「沿用 X 表 Y ID」逐条回查四份 trial draft（helldiver 282 / support 406 / stratagem 195 / vehicle 143），0 差异、0 错引；`merged` 与 `draft` 一致，无改译漂移。
- 官方名核对通过：`Faf Missile Launcher Helghast Backpack`→「W.A.S.P.发射器背包」（编辑器源码 resource 0xB8FEB0CC191C1EF3 对应 W.A.S.P. 背包，游戏 0x0FC1B452「W.A.S.P.发射器背包」；同前缀 `Faf Missile Launcher Backpack`→「飞矛背包」亦正确，两条并列属源数据标签混用，建议验收说明注明）；`AX/ARC-3 K-9`→「电狗」（用户裁定）；`AX/LAS-5 Rover`→「漫游车」（0xAD05810B）；`AX/TX-13 Dog Breath`→「腐息」；`M-105 Stalwart`→「盟友」（0x0D74C3E3）；`GL-52 De-Escalator`→「缓和使者」、`CQC-9 Defoliation Tool`→「除叶工具」、`CQC-1 One True Flag`→「唯一真旗」等与游戏简中/名称表一致。
- 与新译组交叉：`Armor` 护甲、`Health` 生命值、`Radius` 半径、共用预设说明等 4 组与新译 1080 行完全一致，无同批冲突。
- 明确问题：0 项；待裁定：Q13（Constitution）、Q14（Downs on death）、Q15（world）、Q16（Armor）、Q18（实机验证）等。

## 十、总体意见

- 本批 1861 行（55380 处）整体可用：展开一致、出处引用真实、数字/占位/标点完整；未发现基础部位名或字段名的硬性错译、语义反转。
- 建议返工 **3 项**：D1（L129 备注引用修正，不涉及译文）、D2（L143 4 行按既有句式统一术语）、D3（8 行 `impact`→「撞击」）。
- 建议统一/待裁定：U1–U6 与 Q1–Q20，均为跨批口径、内部代号、语义确认或显示体例项；其中 zone 后缀建议保留英文（Q1），Body/Torso 与 Shield 建议维持现有区分并登记。
- 复用 781 条可进入二审/嵌入流程；新译 1080 条在完成 D2、D3 后亦可进入二审。总验收前建议落实：browse 页「正面→直击」、support 构建源说明统一（U5）、`Health Pack Rack` 实体名（Q19）、`Constitution` 术语（Q13）。
- 本报告只提交一审意见；除本文件外未修改任何文件，未联网，未操作源安装，未提交 Git。

## 十一、完整覆盖记录

| 审查轨 | 范围 | 数量 | 问题 | 待裁定 | 结论 |
| --- | --- | ---: | ---: | ---: | --- |
| A 部位/攻击子组（P） | P1–P314 译组 + 展开 `subgroup_title` | 314 组 / 487 行 | 1 项（D3，8 行） | Q1、Q8–Q12、Q20 | 逐组核对，方向/编号全通过 |
| B 字段/说明组（L） | L1–L146 译组 + 展开字段/说明 | 146 组 / 593 行 | 2 项（D1、D2） | Q2–Q7、Q13 | 逐组核对，字段语义/单位通过 |
| C 复用抽查（R） | `reused.csv` 全部行 | 173 组 / 781 行 | 0 项 | Q13–Q19 | 全量回查，无返工项 |
| D 机检/对账（QA） | 新译展开、全批数字/格式/引用/统计 | 1861 行 / 1080 展开 | 见 D1/D2/D3 及 Q 项 | — | 除已列项外全部通过 |
| **合计** | — | **1861 行 / 55380 处** | **3 项** | **20 项** | **1861/1861 行覆盖** |

- 覆盖声明：新译 1080 行按 460 个译组逐组审读并核对展开；复用 781 行全量核读（非抽样）；机检覆盖全部 1861 行；三路一审结果均与本报告表格逐项对账。
- 输入复核：原表 SHA-256 `27A07D34…DA867`、译稿 SHA-256 `B5326795…E1E9`，审读前后一致；`merged.csv` 与译稿逐行一致。
- 分组落盘：本报告按「输入与覆盖（一–三）→ 明确问题（四）→ 统一项（五）→ 待裁定（六）→ 三路专项结论（七–九）→ 总体意见与覆盖记录（十–十一）」顺序落盘，完整覆盖记录见本节。
