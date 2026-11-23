# HellForge Editor 简体中文交接

2026-11-24 更新。工作仓库位于 `E:\CN Translations\HellForge_ZH-CN\DS-HFeditorWorkspace`，分支为 `main`。启动新 Codex 会话后，在这个仓库读取 `AGENTS.md`、本交接和最新 Git 提交。

## 当前接续点

- 载具 11 项与任务装备「重新补给」已合入独立预览。1,037 条译文覆盖 6,452 处显示位置，另有两条不可替换投射物的顶部提示。EXO-55 原版左臂选项按目录界面称为「护盾臂」。TD-110 的槽位 3、4 共用原版选项值 33，沿用目录选项名，F8 总验收时确认游戏表现。90%、100%、150% 离线检查和 35 帧独立 D3D11 回归通过。翻译与一审使用独立新 DSH 会话。 [译表](work/trial/catalog-vehicle-fields-draft.csv) · [构建与回归](work/trial/catalog-vehicle-fields.json) · [重新补给截图](work/qa/editor-0.4.2-mission-resupply.png)
- 用户裁定将 `K-9` 显示为「电狗」。装备名和绝地喷射舱选项统一为「AX/ARC-3 电狗」。 [名称译表](work/trial/catalog-equipment-names-draft.csv)
- 支援武器和支援背包合并完成一批。支援武器 35 项、支援背包 13 项，共 1,029 条译文，覆盖 47,156 处显示位置。四个绝地喷射舱槽位共用选项译文，按组显示并支持中文筛选。按原版舱的槽位和资源键核对了「机炮背包」「飞矛背包」「W.A.S.P.发射器背包」的对应关系。飞矛和突击兵的投射物限制说明也已补入。90%、100%、150% 三档离线检查和 31 帧独立 D3D11 回归通过。游戏内 F8 总验收待续。 [译表](work/trial/catalog-support-fields-draft.csv) · [构建与回归](work/trial/catalog-support-fields.json) · [绝地喷射舱筛选截图](work/qa/editor-0.4.2-support-hellpod.png)
- 进攻与防御战略配备合并完成一批。进攻 20 项、防御 18 项，共 180 条译文，覆盖 1,872 处字段、说明、选项、分组和副标题。按游戏用语统一「呼叫时间」「冷却时间」「绝地喷射舱」「防护罩」和「重新武装“飞鹰”」。补充方式选择器以「任务独立冷却」「飞鹰重新武装」区分两种用法，次数变更的生效时机写为「下次任务」。`Targeting` 暂用「瞄准」，已登记总验收裁定。 [译表](work/trial/catalog-stratagem-fields-draft.csv) · [构建与回归](work/trial/catalog-stratagem-fields.json)
- 已合入主副武器目录剩余 226 条，覆盖 420 处伤害、热量、激光束、电弧、特殊武器和投射物字段或说明。P-33 的副功能分组按游戏「智能弹药」命名。P-2 的默认投射物说明沿用目录的 9x20mm 空尖弹，弹匣键中的 12x20mm 留待实机核对。 [余下字段译表](work/trial/catalog-weapon-remaining-draft.csv)
- 浏览页的生效时机、范围、快捷键和投射物替换提示已回填。引用选择器合入 575 条目录译文及 61 条动态文案。原值、引用编号和装备型号可继续用于检索，明确的选项警告按行显示完整文字。5 条无法替换投射物的说明在界面用简述呈现，完整译文随表。 [引用选择器译表](work/trial/catalog-reference-draft.csv)
- 已修复暂存替换后借用字段的英文残留。按组件与偏移核对了投射物、伤害、爆炸和状态持续时间共 26 项，并统一「智能弹药」及无法替换说明的用语。90%、100%、150% 三档离线检查通过，1600×900 独立 D3D11 回归通过 20 帧。实测 P-2 可用「仲裁者」筛选并暂存替换，随后显示「标准伤害」「护甲穿透：直击」等字段。P-34 的双警告和替换后借用的半径、伤害字段均已目视复验。预览 DLL SHA-256 为 `3160E635F39A85EC636727D430467DB7FC8F4D1AAF4F6717E00E4196867640F9`，两份源 DLL 哈希均与基线一致。游戏内 F8 总验收待续。 [替换后的 P-2 截图](work/qa/editor-0.4.2-borrowed-projectile.png)
- 主副武器的军械库、近战、下挂、枪口、准镜及余下操控和弹药标签已合入独立预览。579 条目录译文覆盖 81 个对象中的 17,051 处显示位置，包含军械库穿透档和特性槽、射击模式、消音及第三人称准星选项。军械库特性的目录数值直接对应游戏字符串 ID。前批五处「人机工效」一并校订，并统一「摆动倍率」「装弹时间」。选择器标题接入支持中文的字号，顶部说明、筛选和按键提示同步回填。 [本批译表](work/trial/catalog-weapon-details-draft.csv) · [构建与核对](work/trial/catalog-weapon-details.json)
- 三档离线字形与宽度检查和 1600×900 的 15 帧独立 D3D11 回归通过。P-2 选择「轻甲穿透」后，其「特性 1」在更改页显示为待处理。已核对两份源 DLL 与基线的 SHA-256。 [军械库选择器截图](work/qa/editor-0.4.2-weapon-details.png)
- 主副武器投射物／爆炸组已合入独立预览。译表 212 条覆盖 68 个目录对象的 2,501 处标签，包括字段、组标题、子组和折叠行前缀。有同义的游戏简中时沿用，例如「内半径」「外半径」「空尖弹」「飞镖弹」。一审确认穿甲的 `direct` 是命中角度档，现用「直击」。尚待实机确认的术语集中在待决表。 [投射物译表](work/trial/catalog-projectile-draft.csv) · [本批构建与核对](work/trial/catalog-projectile.json)
- 用户再次核查后发现，上一轮取得的游戏简中对照仍有大量条目未回填到预览。现已将原 179 项中的 110 处差异及新增 75 项投掷物、强化效果、护甲强化合入同一预览。254 项中 252 项按构建 `25480438` 的游戏字符串校订，2 项沿用用户裁定。名称源表和译表按对象 ID 复核，译表记录字符串 ID。 [名称译表](work/trial/catalog-equipment-names-draft.csv) · [本机全量对照](work/build/editor-0.4.2/catalog-game-name-audit.json)
- 委托方已裁定两个缺少独立游戏标题的载具名称。`FRV (Super Earth variant)` 用「快速侦察载具（超级地球型）」，以「型」标示变体，和炮手、炽灼型、补给型三条具名载具区分。`GATER Oil Rig` 用任务文本的「地面全地形采集钻机」。名称译表及独立预览采用这两项。 [载具裁定及名称译表](work/trial/catalog-equipment-names-draft.csv)
- 已把游戏原文核对扩大到 254 项。原 179 项中 67 项与试译一致，110 项有差异（含标点和型号排版），2 项无同名独立标题。上一轮 24 项待定名称之外，另有 93 项旧译要对齐。新增核对的 23 项投掷物、20 项强化效果和 32 项护甲强化均有简中标题；G-6 采用标题式字符串「破片弹」，表中保留「破片手雷」异文。 [本机全量对照](work/build/editor-0.4.2/catalog-game-name-audit.json)
- 已从基线构建 `25480438` 的本机资源中读取英文和简中字符串，以相同字符串 ID 建立名称对照。179 个目录名称中 177 个匹配到游戏内标题，`FRV (Super Earth variant)` 与 `GATER Oil Rig` 未匹配同名标题。任务文本称 GATER 为「地面全地形采集钻机」。对照同时保留上轮试译、原始简中名称、Editor 带型号写法、资源路径和字段定位。基线目录的 179 个对象共 14,672 条字段记录。已确认 `Ergonomics` 的游戏译名为「人体工学性能」，替换「人机工效」有直接依据。 [本机生成的对照表](work/build/editor-0.4.2/catalog-game-strings.json)
- 用户反馈 Ctrl+↓ 全展开后仍有成片英文，主副武器和战略配备的名称也未翻译。上一批只验了两件样本的选定分组，本轮将名称提前，并把真正的快捷键输入和展开结果纳入装备回归。焦点需在右侧字段区，快捷键展开当前对象页。AR-59 和 P-2 分别应展开 25、17 个分组和子组。
- 装备浏览列表及标题、搜索、模组、更改和选择器的对应名称共用译文。显示名补入 Editor 目录中已有的型号，目录键、图标查询和预设识别沿用原数据。此前 24 项待裁定装备名均已依据游戏文本结案。 [名称批构建及验收记录](work/trial/catalog-equipment-names.json)
- 装备目录首批已合入独立预览。取 AR-59 Suppressor 和 P-2 Peacemaker 的操控／射击与弹药分组，共 56 条，按目录键、原文字段和单位应用至主武器、副武器的同语境标签。浏览、模组、更改页共用字段译文，搜索结果沿用现有类别及装备类型译名。[装备首批译表](work/trial/catalog-equipment-draft.csv)
- 90%、100%、150% 三档离线字形与宽度检查，以及 1600×900 独立 D3D11 七页渲染回归均通过。已点验非空搜索及跳转、两件装备的浏览、模拟模组字段、预设导入暂存和更改列表。原安装的两份 Editor DLL 哈希均与基线一致，本机最新预览 DLL 哈希与构建记录一致。[装备首批构建记录](work/trial/catalog-equipment.json) · [截图总览](work/qa/editor-0.4.2-equipment-01.png)
- 游戏内 F8 总验收及「射击时保持静止」的实际表现待用户确认。属性字段待定术语留到总验收集中裁定。[术语待决表](work/trial/terminology-pending.json)

## 打开独立预览

在 Windows 文件资源管理器中打开本仓库的 `work/build/editor-0.4.2/inspection-sweep/run-equipment`，双击 `open-inspection.bat`。停止 Codex 任务或关闭聊天后，也可用同一脚本打开最近一次成功构建。若窗口已打开但面板未显示，按 F8。在「搜索」页输入 `AR-59` 或 `和平制造者`，选中结果后按 Enter 跳到浏览页，再按 → 把焦点移到右侧字段区，按 Ctrl+↓ 全展开。按 PgDn 向下检查，按 Alt+F4 关闭窗口。[独立预览脚本](work/build/editor-0.4.2/inspection-sweep/run-equipment/open-inspection.bat)

## 目标与基线

- 将 HellForge 启动器内置 Editor 的主要游戏内界面译成简中。用户做总验收。提验前逐页核查主流程，补齐成片英文，并集中提交待定译名。
- 当前基线是 HellForge `0.4.0-beta`、Editor `0.4.2`、游戏构建 `25480438`。原生源码基于 `d8a8b46ea830d0a3b8811199180563a803a79bbb`。源安装在 `E:\HD2Modified\HellForge`，详细位置及原始文件哈希见 [work/baseline.json](work/baseline.json)。Editor 有启动器内置和已部署两个目录，均已定位。

## 已生效的工作记录

| 事项 | 结果与依据 |
| --- | --- |
| 中文字体探针 | 中文标题已实机验证。用户反馈部分页面二级展开正常，90%～150% 缩放未见错位。结论和对应基线见 `f195ae2`、`work/editor-0.4.2-font-probe.json`。 |
| 浏览页首批 21 条 | 已按用户三条附注定稿。用户截图确认 AR-59 Suppressor 的标题、页签、列头、按钮和提示显示正常，二级分组可见。附注见 `11cb13f`，当次验收见 `6a7cd2c`。 |
| 浏览页明细 86 条 | 已整理左侧分类、中栏筛选、右侧投射物分组与 AR-59 样本字段。第二次用户附注见 `ea3d802`。常驻预览和对应截图见 `eac99bf`、`work/trial/browse-inspection.json`。二审将 `Demolition`、`Demolition Templates` 暂译为「拆毁强度」「拆毁模板」，`Explosive` 筛选用「爆炸」。审校见 `342a654`。 |
| 六个非浏览页 | 搜索、更改、模组、预设、日志、设置的 112 条原文和首版草稿已在 `14684ad`、`f56946b` 入库。原文表带源码行号和上下文。 |
| 目录盘点 | [catalog-visibility.json](work/trial/catalog-visibility.json) 统计了 26 份目录文件及 4,775 条唯一标签记录。[catalog-labels-source.csv](work/trial/catalog-labels-source.csv) 保留类型、范围和定位，装备高优先级类别已有标记，可据此分批。 |

Excel 批注保存在对应的 [浏览首批译表](work/trial/browse-draft.csv) 和 [浏览明细译表](work/trial/browse-detail-draft.csv)。[术语待决表](work/trial/terminology-pending.json) 记录暂译、语境、来源和裁定状态。

## 上一轮六页预览记录

- 独立 DSH 一审已检查六页 112 条，提出两处修改。Codex 主助手完成二审，修正房主说明的拼接，并按启动器主表的实际证据把 `STATS` 描述为「属性页面」。字体检查发现 Lua 空组提示超宽，缩短后复测通过。审校和定稿见 [一审报告](work/trial/views-review.json)、[六页译表](work/trial/views-draft.csv)。
- 已将六页文字和最新 86 条浏览明细合入同一份独立预览 DLL。90%、100%、150% 三档离线字形和受限宽度检查通过。D3D11 在 1600×900 分别渲染七页并逐页目视检查，模组、预设、日志包含模拟数据。[构建和验证记录](work/trial/browse-views.json) · [七页截图](work/qa/editor-0.4.2-seven-tabs.png)
- 上一轮预览保存在 `work/build/editor-0.4.2/inspection-sweep/run-views`，其隔离目录数据继续供装备批次验证使用。

## 关键用户对话与执行约束

- 「Editor 是启动器内置的模组」「我来验收」。这里的 Editor 界面是游戏内按 F8 打开的覆盖层。「面板」指覆盖层中的页签或页面区块。
- 「我怕硬盘有点遭不住这种瞬发高强度读写」。沿用现有工作区。用小规模只读来源、局部备份和独立测试数据，整套游戏复制或大规模读写前另行确认。
- 游戏副本启动异常。用户已排除代理造成许可证检查失败的可能，并报告打开会话日志时启动器崩溃。用户要求恢复先前的拖放安装方式，在原启动器自行验证。安装流程按逐文件备份、拖放安装、可回滚设计，参考 `work/manual-package/install.bat` 和同目录的备份、卸载脚本。
- 用户报告 CSV 双击出现乱码。交给用户在 Windows Excel 打开的译表用 UTF-8 BOM、CRLF，提交前查记录数和格式。
- 用户希望项目负责人做好拆单、二审、需求沟通和返工决策，翻译、一审、嵌字可交给组员。后续明确「你不要在 Codex 使用子代理了」。Codex 主助手直接执行。DSH 保持用户单独授权的范围，翻译和一审使用不同会话。一审确有需要才可用一名独立 DSH 审校员。简中互联网术语检索仅开放给一审和二审，用于核实有分歧的社区译法。
- DSH 返回 `DeepSeek Messages transport failed` 时，在原会话重发同一工单并等待结果。此要求已写入 `AGENTS.md`，见 `cb2f251`。
- 用户希望先独立运行，测试窗口可常驻以便看错译漏译。独立窗口使用 Editor 自身的 D3D11 渲染和模拟宿主，适合静态文案、字形、布局及页签检查。游戏实机和正式验收由用户完成。
- 「创建 Git，记录包括本轮与之后的所有工作历史」。实质进展、用户裁定及验收结果都进 Git。用户要求本轮收尾写交接，并在新的 Codex 会话继续。

## 从这里继续

1. 新会话先确认最近提交和本交接的回归记录。优先用本机对照核订名称及已有游戏术语。对照由 `work/trial/read-game-text.py <游戏 data> <字符串索引 JSON>` 与 `work/trial/prepare-game-name-concordance.py <字符串索引 JSON> <隔离目录 catalog> <对照 JSON>` 生成。读取基线约 15 MiB，与全索引试读的两种语言结果一致。预览、编译工具、二进制和原始截图在本机忽略目录，译表、构建入口和验证记录入库。
2. 下一批在 Ctrl+↓ 全展开状态核对投掷物、强化效果和护甲强化的字段。复用同语境的武器、战略配备和选择器译文。`catalog-labels-source.csv` 提供原文定位。翻译与一审各开全新 DSH 会话，较大的工单先按语境整理重复文案，提供同版本游戏文本和字符串 ID。
3. 整合时从现有 21 条 `trial-source` 起跑 `work/trial/Prepare-BrowseViews.ps1`，用 `work/trial/Build-BrowseDetail.ps1 -Views` 重建 DLL 和跑三档字形检查。用 `work/trial/Build-EditorInspection.ps1 -Sweep` 重建截图程序，再运行 `work/trial/Inspect-Equipment.ps1` 点验装备批次。
4. 目录翻译推到主要路径无成片英文后，再准备关键版本的拖放测试包和总验收清单，集中向用户确认待定词、实机操作和缩放。用户的上线验收结论单独写进 Git。
