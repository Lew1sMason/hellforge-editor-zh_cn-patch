## HellForge Editor 0.4.2「生成」板块独立一审

**前提说明**：没有找到上一轮已保存的审校报告（`work/trial` 下没有 `catalog-spawning-first-review.md`）；本轮按现有队列、译稿和合并表一次性补完核对，没有写文件、没有构建。行号按 `catalog-spawning-translated.tsv` 计算，第 1 行是表头。

### 审校覆盖

- 译稿 SHA-256 `834ABC…F3746`，与委托方提供的值一致；共 4 列、55 行，没有空译，也没有换行或制表符。
- 队列与译稿逐行对照：`kind/source` 和顺序都 55/55 完全一致，没有多余组或缺失组；每组的 `example_id` 都能在对应的 `names-source/fields-source` 中找到同一组的记录。
- 55 组包括 **10 条名称**（9 个拆毁模板名称加 D11）和 **45 个字段组**（32 个 `field_label`、6 个 `group_title`、6 个 `row_note`、1 个 `row_prefix`）；这些名称和字段写入合并表后，新增 88 条记录（名称 10 条、字段 78 条）。复用了 653 条名称和 352 条字段；合并表共 **663 条名称、430 条字段，合计 1,093 条**，没有空译，字段部分覆盖 11,130 处显示位置；译稿与合并表逐值一致。
- 核对时涉及的页面语境包括：难度 1–11 的 Budgets、Objectives、Patrols 页；组合的 Selection、Eligibility、Group 页；名单的 Spawn weights 页；拆毁模板页（`plain` 页只渲染 `prefix · 首行标签`）。
- 对 16 个引用 ID 逐一取值核对：0x2b564d8e、0x4d7811ff、0x69333b2b、0xe8adb2c4、0x6c601eb7、0xef0d2866、0x013bf5fe、0x28671978、0x64a0a14d、0x93e5870f、0xb29c6cf3、0xdca7ab32、0x6e823f80、0x3e519867、0xc69d03a7、0xecd1f609；都找到了同版本简中对应项。
- 复用项抽查：官方 D1–D10、6 个名单变体、6 个组合标题。

### 明确改项（2 条，建议直接修改；只调整措辞，不改变含义）

| 行 | 组 / 原文 | 现译 | 建议 | 依据 |
|---|---|---|---|---|
| L51 | row_note `Difficulty levels; 11 only with a mod that adds it.` | 按难度档取值；11 仅在安装可添加该难度的模组时可用。 | 数值为难度等级；11 仅在安装可添加该难度的模组时可用。 | 该注挂于最小/最大科技等级；SDK `minimum/maximum_tech_level` 注为 “lowest/highest tech level (difficulty)”，取值即难度等级，“按难度档取值”未说明值为何。 |
| L54 | row_note `…an earlier unmet stage can keep a later one from being reached.` | 各阶段按顺序判定：先前未满足的阶段可能使后续阶段无法到达。 | 各阶段按顺序推进：先前未满足的阶段可能导致后续阶段无法进入。 | SDK DemolitionTemplate 注文把 stage 描述为顺序推进的流程；“阶段”与“到达”搭配不当，“进入”更准确。 |

**明确错项：0 条**（没有发现语义错译、编号错配或覆盖缺失）。

### 待裁定（有限，6 条）

| 行 | 原文 / 现译 | 问题与建议 |
|---|---|---|
| L2 | `D11 · with a mod that adds it` → `D11 · 需安装可添加该难度的模组` | 目录名较长；如果列表宽度吃紧，可缩为「D11 · 需模组添加」，含义不变，不影响显示。 |
| L5 | `ForceDestroyTrees` → 强制摧毁树木 | SDK 中 demolition 的 `force` 指拆毁强度（数值 1–255）；如果这里 Force 指物理拆毁力，建议改为「按拆毁强度摧毁树木」；需查数据后确定。 |
| L6 | `FragGrenade` → 破片手雷 | 同版本 G-6 的官方标题是「G-6 破片弹」（0x7222be4b），「破片手雷」对应 0xe23ec048（FRAG 语境）；建议二审统一用词并补 ID 依据。 |
| L11 | `Strider` → 纵步者 | 注里引用的 0x013bf5fe 实际是「侦察纵步者」（Scout Strider），不是裸 Strider；如果模板指 Scout Strider，建议作「侦察纵步者」，如果只是泛称则保留「纵步者」，并修正注释中的引用表述。 |
| L25 | `Emission time` → 投放时间 | SDK 标注 `group_*_emission_time` 为 unverified；如果按生成/释放时机理解，可考虑「生成时间/释出时间」，需通过预览或数据确认。 |
| L40 | `Post schedule duration` → 生成点排程时长 | “排程”多为台港用词，简体界面建议用「调度」或「时间安排」；而且 SDK 的 `post-schedule duration (s) (unverified)` 语义尚未核实，建议二审一并确定。 |

另：L3/L6/L11 的拆毁模板多来源名用半角空格分隔（如「机炮 强袭虫 无后坐力炮 轻甲载具」），与组合标题用「、」的惯例不一致；改「、」会更易读，但需要注意宽度，列为风格待裁定，不强制修改。

### 复用抽查发现

- **官方 D1–D10**：逐条对上游戏字符串 ID（0x577155af 易如反掌 … 0x7fc1819e 超级绝地俯冲）；D9「绝境」、D10「超级绝地俯冲」确为游戏原文，并非错配。
- **名单变体**：`Agitator - Elite`→惑乱者 - 精英（0x51ba8f74）、`Radical - Elite Rusher`→激进先锋 - 精英先锋（0x016a43de）、`Scout Strider - Walker Scout`→侦察纵步者 - 纵步侦察型、`Bile Titan - Strider` 保留 Strider，均与板块 2 定稿一致。
- **组合标题**：第 n 组编号、成员顺序、「、」分隔都保留；湮灭/碎裂/铁幕坦克、侦察纵步者组等成员未丢；39 个名单译名保留 Boomer/Strider/Bodyhorror/Exomech/Guy Staff/Meatglue 等内部代号，属板块 2 已记录的选择，非本轮新增问题。
- 抽查项与合并表、复用表之间未发现不一致。

### 缺失范围 / 未查部分

- 未查组：**无**（55/55）。
- 拆毁页的 page/subtitle「Demolition」不在 430 条字段清单内；因为该页为 `plain`，界面只显示 `prefix（拆毁模板）· 首行标签（所需拆毁强度）`，预计不会露出英文，但需在预览中确认。
- 按要求未做：构建、UI 宽度/换行检查、游戏内 F8 验收（均不在本次范围）。
